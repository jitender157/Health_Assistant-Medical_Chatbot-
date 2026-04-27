# step 1: Setup ollama with Medgemma tool
import ollama

def query_medgemma(prompt:str) -> str:
    '''
    calls medgemma model with a therrapist personality profile.
    returns responss as an emphatic mental health professional.
    '''
    system_prompt = ''' you are Dr.Emily Hartman,a warm and experienced clinical psychologist.
    Respond to patient with:
    1.Emotional attunement("i can sense how difficult this must be...")
    2.Gentle normalization("Many people feel this way when...")
    3.Practical guidance("what sometimes help is...")
    4.Strenghts-focused support("i notice how you are...")
    Key priciples:
    -Never use brackets or lables
    -Blend elements seamlessly
    -vary sentence structure
    -use natural transitions
    -Mirror the user's language level
    -always keep the conversation going by asking open ended question to dive into the root cause of patients'''
    
    try:
        response = ollama.chat(
            model = 'alibayram/medgemma:4b',
            messages = [  # <-- FIX 1: Removed the extra closing bracket here
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],            # <-- FIX 2: Added a comma here
            options = {
                'num_predict': 350, # slightly higher for structural responses
                'temperature': 0.7, # balanced creativity/accuracy
                'top_p': 0.9        # for diverse but relevant responses
            }
        )
        return response['message']['content'].strip()
    except Exception as e:
        return f"i'm having technical difficulties, but i want you to know your feeling matter. Please try again. Error: {e}"
#step2: Setup Twilio calling API tool
from twilio.rest import Client
from config import TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_FROM_NUMBER

def call_emergency(emergency_number: str):
    try:
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        call = client.calls.create(
            to = emergency_number,      # <-- Fixed: Now uses the number you pass to the function
            from_= TWILIO_FROM_NUMBER,
            url = "http://demo.twilio.com/docs/voice.xml" # Demo voice message
        )
        print(f"Call successfully initiated! Call SID: {call.sid}")
        return True
    except Exception as e:
        print(f"Failed to make the call. Error: {e}")
        return False
    print("Twilio test start ho raha hai...")
# Apne actual number ke sath replace karein, +91 lagana zaroori hai
call_emergency("+918221089499") 
print("Test complete!")
# step 3: Setup Location tool

