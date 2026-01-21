# Simple calculator tool
# Evaluates basic math expressions
def calculator_tool(expression):
    try:
        result=eval(expression) # eval is used here only for demo purposes
        return f"results for claculation:{result}"
    
    except Exception:
        return "Invailid calculation"
    
    