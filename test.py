import asyncio
from dotenv import load_dotenv
from droidrun import DroidAgent, DroidrunConfig ,AgentConfig
from llama_index.llms.google_genai import GoogleGenAI

load_dotenv()
config = DroidrunConfig(AgentConfig(reasoning=True, max_steps=100))
llm = GoogleGenAI(model="models/gemini-2.5-flash", temperature=0.8)

async def main():
    config = DroidrunConfig()

    agent = DroidAgent(
        goal="Open Settings and check battery level",
        config=config,
    )

    result = await agent.run()

    print(f"Success: {result.success}")
    print(f"Reason: {result.reason}")
    print(f"Steps: {result.steps}")

if __name__ == "__main__":
    asyncio.run(main())