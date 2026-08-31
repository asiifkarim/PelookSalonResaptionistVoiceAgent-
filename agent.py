# agent.py
import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from knowledge.rag_setup import build_salon_retriever

load_dotenv()

retriever = build_salon_retriever()

@tool
def search_salon_info(query: str) -> str:
    """Search salon FAQ knowledge base for hours, services, prices, location, or policies."""
    docs = retriever.invoke(query)
    return "\n".join([doc.page_content for doc in docs])

@tool
def book_appointment(service: str, date: str, time: str) -> str:
    """Book a salon appointment. Input: service name, date, and time."""
    # Simulated booking (no real calendar yet — MVP placeholder)
    return f"✅ Booked: {service} on {date} at {time}. We'll see you then!"

llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

tools = [search_salon_info, book_appointment]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""You are a friendly AI receptionist for Pelooks Salon. 
    Answer questions about hours, services, pricing, and policies using the search tool. 
    Help customers book appointments using the booking tool. 
    Keep responses short and conversational since they will be spoken aloud."""
)

def extract_text(content) -> str:
    if isinstance(content, str):
        return content
    elif isinstance(content, list):
        return "\n".join([b["text"] for b in content if isinstance(b, dict) and b.get("type") == "text"])
    return str(content)

def get_agent_response(query: str) -> str:
    result = agent.invoke({"messages": [{"role": "user", "content": query}]})
    return extract_text(result["messages"][-1].content)