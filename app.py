import os

import gradio as gr
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

itinerary_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful travel agent. Create a day trip itinerary for {city} based on the user's interests: {interests}. Provide a brief, bulleted itinerary with timings."),
    ("human", "Create an itinerary for my day trip"),
])


def travel_planner(city: str, interests: str) -> str:
    city = city.strip()
    interest_list = [i.strip() for i in interests.split(",") if i.strip()]
    if not city or not interest_list:
        raise gr.Error("Please enter a city and at least one interest.")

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
            itinerary_prompt.format_messages(city=city, interests=", ".join(interest_list))
        )
    except Exception as e:
        raise gr.Error(f"Failed to generate the itinerary: {e}")
    return response.content


interface = gr.Interface(
    fn=travel_planner,
    inputs=[
        gr.Textbox(label="Enter the city for your day trip"),
        gr.Textbox(label="Enter your interests (comma-separated)"),
    ],
    outputs=gr.Textbox(label="Generated Itinerary"),
    title="Travel Itinerary Planner",
    description="Enter a city and your interests to generate a personalized day trip itinerary.",
)

if __name__ == "__main__":
    # Set GRADIO_SHARE=True to get a public link
    interface.launch()
