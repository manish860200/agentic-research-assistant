# Import search tool
from tools.search_tool import search_tool

# Import calculator tool
from tools.calculator_tool import calculator_tool

# This function executes the agent's ACT step
def run_agent(agent_response):
    if "ACT:" not in agent_response:# If no action is specified, return response directly
        return agent_response
    # Extract the action line from agent output
    action_line = agent_response.split("ACT:")[1].strip()
    
    if action_line.startswith("search"):
        # If agent chose search tool
        query = action_line.replace("search", "").strip()
        return search_tool(query)

    elif action_line.startswith("calculator"):
        # If agent chose calculator tool
        expression = action_line.replace("calculator", "").strip()
        return calculator_tool(expression)

    else:
        # If tool is unknown
        return "Unknown tool selected"
    


