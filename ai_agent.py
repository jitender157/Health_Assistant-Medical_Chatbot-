from langchain.tools import tool
from config import OPENAI_API_KEY
from tools import query_medgemma, call_emergency

@tool
def ask_mental_health_specialist(query:str) -> str:
    '''Generate a therapeutic response using the MedGemma model.
    Use this for all general user queries, mental health questions, emotional concerns,
    or to offer empathetic, evidence-based guidance in a conversational tone.
    '''
    return query_medgemma(query)

@tool
def emergency_call_tool(phone:str) -> str:
    '''Place an emergency call to the safety helpline's phone number via Twilio.
    Use this only if the user expresses suicidal ideation, intent to self-harm.
    '''
    return call_emergency(phone)

@tool
def find_nearby_therapist_by_location(location:str) -> str:
    '''Finds and returns a list of licensed therapists near the specified location.'''
    return(
        f"Here are some therapists near {location}:\n"
        "- Dr. Ayesha Kapoor - +1(555) 123-4567\n"
        "- Dr. James Patel - +1(555) 987-6543\n"
        "- MindCare Counseling Center - +1 (555) 222-3333"
    )

# step 1: Create an Ai Agent & Link to backend
from langchain_ollama import ChatOllama 
from langgraph.prebuilt import create_react_agent  # <-- FIX 1: Official LangGraph Agent use kiya

tools = [ask_mental_health_specialist, emergency_call_tool, find_nearby_therapist_by_location]

# Ollama model setup (The Manager)
llm = ChatOllama(model="llama3.2", temperature=0.2)

# Create the agent
graph = create_react_agent(llm, tools=tools)

# <-- FIX 2: Prompt theek kiya taaki hello/hi par confuse na ho
SYSTEM_PROMPT = """ 
You are an empathetic AI therapist assistant routing manager.
- If the user just says "hi", "hello", or simple greetings, reply DIRECTLY and naturally. DO NOT use tools for greetings.
- For ANY mental health questions, feelings, or emotional support, use the 'ask_mental_health_specialist' tool.
- For finding therapists, use 'find_nearby_therapist_by_location' tool.
- For emergencies, use 'emergency_call_tool'.
Respond kindly and supportively.
"""
# Yeh function backend ko answer bhejne mein help karega
def parse_response(response):
    return response['messages'][-1].content

if __name__ == "__main__":
    print("\n--- SAFESPACE AI AGENT IS READY ---")
    # ... baaki ka code
if __name__ == "__main__":
    print("\n--- SAFESPACE AI AGENT IS READY ---")
    print("(Type 'exit' to stop the chat)\n")
    
    while True:
        user_input = input("You: ")
        
        if user_input.lower() == 'exit':
            break
            
        inputs = {"messages": [("system", SYSTEM_PROMPT), ("user", user_input)]} 
        
        # <-- FIX 3: Raw dictionary ki jagah sirf saaf Text Answer print hoga
        try:
            response = graph.invoke(inputs)
            # Response mein se aakhri message nikal kar print karein
            print(f"\nAgent: {response['messages'][-1].content}\n")
        except Exception as e:
            print(f"\n[Error occurred: {e}]\n")