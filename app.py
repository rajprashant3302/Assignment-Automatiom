import streamlit as st
import subprocess
import asyncio
import time
from droidrun import DroidAgent, DroidrunConfig, AgentConfig
from llama_index.llms.google_genai import GoogleGenAI

class PromptLibrary:
    ASSIGNMENT_TEMPLATE = """
    ROLE: Autonomous AI Student Assistant (Realme 12X 5G)
    GOAL: Solve and submit the {course} assignment for {name}.
    IDENTITY: Roll {roll_no}, Email {email}, PIN {pin}
    1. ACCESS: Unlock via PIN {pin}. 
    2. RETRIEVAL: Open WhatsApp group "{whatsapp_grp}". Download latest PDF.
    3. SOLVING: Upload to ChatGPT. Solve as PDF with Name/Roll header.
    4. SUBMISSION: Auto-fill Google Form and submit Drive link.
    """
    @staticmethod
    def get_prompt(data):
        return PromptLibrary.ASSIGNMENT_TEMPLATE.format(**data)

def get_adb_devices():
    try:
        return subprocess.check_output(["adb", "devices"]).decode("utf-8")
    except: return "ADB Error"

async def run_real_agent(prompt, log_placeholder):
    config = DroidrunConfig(AgentConfig(reasoning=True, max_steps=50))
    llm = GoogleGenAI(model="models/gemini-2.0-flash")
    agent = DroidAgent(goal=prompt, config=config, llms=llm)

    logs = ["🚀 Initializing Droidrun Agent..."]
    log_placeholder.code("\n".join(logs))

    try:
        result = await agent.run()
        logs.append(f"✅ Execution Finished: {result.reason}")
        log_placeholder.code("\n".join(logs))
        return result
    except Exception as e:
        logs.append(f"❌ Error: {str(e)}")
        log_placeholder.code("\n".join(logs))
        return None

st.set_page_config(page_title="Assignment Agent", page_icon="🤖", layout="wide")

with st.sidebar:
    st.header("🔌 Device Control")
    if st.button("🔄 Refresh ADB"):
        st.code(get_adb_devices())

st.title("🚀 Assignment Submission Portal")
with st.form("main_form"):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Name")
        roll = st.text_input("Roll Number")
        email = st.text_input("Email")
    with col2:
        pin = st.text_input("Device PIN", type="password")
        course = st.text_input("Course Name")
        group = st.text_input("WhatsApp Group")
    
    submitted = st.form_submit_button("Launch Agent 🚀")

if submitted:
    data = {"name": name, "roll_no": roll, "email": email, "pin": pin, "course": course, "whatsapp_grp": group}
    prompt = PromptLibrary.get_prompt(data)
    
    st.subheader("🤖 Live Execution Console")
    console = st.empty() 
    

    result = asyncio.run(run_real_agent(prompt, console))
    
    if result and result.success:
        st.success(f"Assignment submitted successfully!")
    else:
        st.error("Agent failed to complete the task.")