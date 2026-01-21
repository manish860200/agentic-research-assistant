# This prompt teaches the LLM how to think like an agent (ReAct loop)
def get_agent_prompt(user_query):
    prompt=f'''
    you are an intelligent research agent.
    You must have to solve the user's task using this tool:
    Think - Act - observe (repeate if needed)
    
    Rules:
    - THINK: Reason about what to do next.
    - ACT: Choose ONE tool and provide its input.
    - OBSERVE: Read the tool output.
    - Stop when you can give the final answer.
    
    Available Tools:
    Search: use to look up information
    Calculator: use to perform calculations
    
    User Task:
    {user_query}
    
    Response in this formate only:
    THINK:
    ACT:
    OBSERVE:
    FINAL:
    ''' 
    
    return prompt # Returned prompt controls agent reasoning and tool usage
