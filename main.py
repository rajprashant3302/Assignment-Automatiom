from agents.assignment_agent import run_assignment
from llama_index.llms.google_genai import GoogleGenAI
import asyncio

async def trigger_agent(agent_type, user_data):
    llm = GoogleGenAI(model="models/gemini-2.5-flash")
    
    if agent_type == "assignment":
        result = await run_assignment(user_data, llm)
        return result