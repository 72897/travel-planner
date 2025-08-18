import gradio as gr
from typing import TypedDict, Annotated, List
from langgraph.graph import StateGraph, END
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables.graph import MermaidDrawMethod
from IPython.display import display, Image
import os


class PlannerState(TypedDict) :
  messages : Annotated[List[HumanMessage | AIMessage], "the message in conversation"]
  city : str
  interests : List[str]
  itinerary : str


from langchain_groq import ChatGroq

llm = ChatGroq(
    temperature=0,
    groq_api_key = "GROQ_API_KEY",
    model_name = "llama-3.3-70b-versatile"
)

result = llm.invoke("What is an Multi AI agent")
result.content


itinerary_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful travel agent, Create a day trip itinerary for {city} based on the user intrests : {interests}. Provide a brief, bulleted itinerary"),
    ("human", "Create an itinerary trip for my day trip"),
])


def input_city(state: PlannerState) -> PlannerState:
    print("Please enter the city you want to visit for your day trip:")
    user_message = input("Your Input: ").strip()
    return {
        **state,
        "city": user_message,
        "messages": state["messages"] + [HumanMessage(content=user_message)]
    }

def input_interest(state: PlannerState) -> PlannerState:
    print(f"Please enter your interests for the trip to {state['city']} (comma-separated):")
    user_message = input("Your Input: ").strip()
    interests = [interest.strip() for interest in user_message.split(",") if interest.strip()]
    return {
        **state,
        "interests": interests,
        "messages": state["messages"] + [HumanMessage(content=user_message)]
    }

def create_itinerary(state: PlannerState) -> PlannerState:
    print(f"Creating an itinerary for {state['city']} based on interests: {', '.join(state['interests'])}")
    try:
        response = llm.invoke(
            itinerary_prompt.format_messages(
                city=state['city'],
                interests=', '.join(state['interests'])  # ✅ fixed spelling
            )
        )
        print("\nFinal Itinerary:\n")
        print(response.content)
        return {
            **state,
            "messages": state["messages"] + [AIMessage(content=response.content)],
            "itinerary": response.content,
        }
    except Exception as e:
        print("⚠️ Failed to generate itinerary:", e)
        return state



workflow = StateGraph(PlannerState)

workflow.add_node("input_city", input_city),
workflow.add_node("input_interest", input_interest),
workflow.add_node("create_itinerary", create_itinerary),

workflow.set_entry_point("input_city")

workflow.add_edge("input_city", "input_interest"),
workflow.add_edge("input_interest", "create_itinerary"),
workflow.add_edge("create_itinerary", END)

app = workflow.compile()



display(
    Image(
        app.get_graph().draw_mermaid_png(
            draw_method = MermaidDrawMethod.API
        )
    )
)



def travel_planner(city: str, interests: str):
    print(f"City: {city}, Interests: {interests}\n")
    state = {
        "messages": [HumanMessage(content=f"City: {city}, Interests: {interests}")],
        "city": city,
        "interests": [i.strip() for i in interests.split(",") if i.strip()],
        "itinerary": "",
    }

    state = create_itinerary(state)
    return state["itinerary"]


interface = gr.Interface(
    fn=travel_planner,
    theme="Yntec/HaleyCH_Theme_Orange_Green",
    inputs=[
        gr.Textbox(label="Enter the city for your day trip"),
        gr.Textbox(label="Enter your interests (comma-separated)"),
    ],
    outputs=gr.Textbox(label="Generated Itinerary"),
    title="Travel Itinerary Planner",
    description="Enter a city and your interests to generate a personalized day trip itinerary."
)

interface.launch(share=True)


