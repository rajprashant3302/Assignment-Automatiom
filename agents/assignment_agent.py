from droidrun import DroidAgent, DroidrunConfig, AgentConfig

def get_goal(data):
    return f"""
    ROLE: AI Student Assistant for {data['name']}
    GOAL: Submit {data['course']} assignment.
    STEPS: Unlock PIN {data['pin']}, get PDF from WhatsApp "{data['whatsapp_grp']}", 
    solve via ChatGPT, and submit Google Form.
    """

async def run_assignment(data, llm):
    config = DroidrunConfig(AgentConfig(reasoning=True, max_steps=100))
    agent = DroidAgent(
        goal=get_goal(data),
        config=config,
        llms=llm
    )
    return await agent.run()