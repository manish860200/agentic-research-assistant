# Simulated search tool (mock)
# In real systems, this would call an API or database
def search_tool(query):
    
    results= f'search result for: {query}'
    
    # Returning text that the agent can OBSERVE
    return results