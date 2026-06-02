import os
import tempfile

import gradio as gr
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

from trip import GROUPS, budget_table, calendar, countdown, describe_dates, describe_group, packing_list, read_interests, read_start, safe_name

itinerary_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful travel agent. Create a {days}-day itinerary for {city} based on the user's interests: {interests}. "
               "The travellers are {travellers}. {dates} "
               "The budget is {budget} and the pace is {pace}. Give each day its own heading and a bulleted list with timings. "
               "Keep places that are near each other on the same day, and add a short list of practical tips. "
               "Opening hours and prices change, so remind the traveller to check them. Answer in Markdown."),
    ("human", "Create an itinerary for my trip"),
])


def travel_planner(city: str, interests: str, days: int = 1, budget: str = "Medium", pace: str = "Balanced",
                   group: str = "Alone", needs: str = "", first_day: str = "", total: float | None = None):
    city = city.strip()
    interest_list = read_interests(interests)
    if not city or not interest_list:
        raise gr.Error("Please enter a city and at least one interest.")

    try:
        start = read_start(first_day)
    except ValueError as problem:
        raise gr.Error(str(problem))

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise gr.Error("Set the GROQ_API_KEY environment variable and restart the app.")

    llm = ChatGroq(
        temperature=0,
        api_key=api_key,
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
    )
    try:
        response = llm.invoke(
            itinerary_prompt.format_messages(
                city=city, interests=", ".join(interest_list), days=int(days), budget=budget.lower(), pace=pace.lower(),
                travellers=describe_group(group, needs), dates=describe_dates(start, int(days)),
            )
        )
    except Exception as e:
        raise gr.Error(f"Failed to generate the itinerary: {e}")

    parts = [response.content, budget_table(total, int(days)), packing_list(group, int(days))]
    plan = "\n\n".join(part for part in parts if part)

    with tempfile.NamedTemporaryFile("w", suffix=".md", prefix=f"{safe_name(city)}-", delete=False, encoding="utf-8") as file:
        file.write(f"# {city}, {int(days)} day(s)\n\n{plan}\n")
    files = [file.name]
    if start:
        with tempfile.NamedTemporaryFile("w", suffix=".ics", prefix=f"{safe_name(city)}-", delete=False, encoding="utf-8", newline="") as file:
            file.write(calendar(city, start, int(days), response.content))
        files.append(file.name)
    return "\n\n".join(part for part in (countdown(start), plan) if part), files


interface = gr.Interface(
    fn=travel_planner,
    inputs=[
        gr.Textbox(label="Enter the city for your trip"),
        gr.Textbox(label="Enter your interests (comma-separated)", placeholder="food, history, museums"),
        gr.Slider(1, 7, value=1, step=1, label="Number of days"),
        gr.Radio(["Low", "Medium", "High"], value="Medium", label="Budget"),
        gr.Radio(["Relaxed", "Balanced", "Packed"], value="Balanced", label="Pace"),
        gr.Dropdown(list(GROUPS), value="Alone", label="Who is travelling"),
        gr.Textbox(label="Special needs (optional)", placeholder="vegetarian food, wheelchair access", max_length=200),
        gr.Textbox(label="First day (optional)", placeholder="2026-03-25", max_length=10),
        gr.Number(label="Money for the whole trip (optional, any currency)", minimum=0, precision=0, value=None),
    ],
    outputs=[gr.Markdown(label="Itinerary"), gr.File(label="Download the itinerary", file_count="multiple")],
    flagging_mode="never",
    title="Travel Itinerary Planner",
    description="Enter a city and your interests to generate a personalized itinerary.",
)

if __name__ == "__main__":
    # Set GRADIO_SHARE=True to get a public link
    interface.launch()
