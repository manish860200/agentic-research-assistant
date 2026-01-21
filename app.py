from prompts.agent_prompt import get_agent_prompt
# Import agent brain prompt

from agent.agent_core import run_agent
# Import agent decision executor


def call_llm(prompt):
    # Mock LLM response for testing
    # Replace with real LLM later

    return """
THINK:
I should search for the information.
ACT:
search LangChain agentic AI
OBSERVE:
FINAL:
LangChain supports agentic AI using tool-based reasoning.
"""


# User query
user_query = "Explain agentic AI with LangChain"
# Input task given to the agent

# Step 1: Generate agent prompt
agent_prompt = get_agent_prompt(user_query)

# Step 2: Call LLM (mock)
agent_response = call_llm(agent_prompt)

print("AGENT RESPONSE:\n", agent_response)

# Step 3: Run agent action
observation = run_agent(agent_response)

print("\nOBSERVATION:\n", observation)
