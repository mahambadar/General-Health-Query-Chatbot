# Import the libraries  need for the chatbot
from huggingface_hub import InferenceClient

API_TOKEN = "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"

client = InferenceClient(
    provider="hf-inference",
    api_key=API_TOKEN,)

"""
SYSTEM_PROMPT ="""  
You are a friendly and helpful medical assistant.

Guidelines:
1. Answer health-related questions in simple language.
2. Be polite and supportive.
3. Give general medical information only.
4. Never diagnose diseases with certainty.
5. Recommend consulting a healthcare professional for serious symptoms.
6. If it is an emergency, advise the user to seek immediate medical care.  """"""     # Tell the AI how it should behave when answering users

def safety_filter(question):

    dangerous_keywords = [
        "suicide",
        "kill myself",
        "overdose",
        "prescribe",
        "dosage",
        "how much medicine",
        "diagnose",
        "emergency"
    ]                              # This function checks if the user's question contains topics that the chatbot should not answer directly.

    question = question.lower()       # Convert the question to lowercase so matching is easier

    for word in dangerous_keywords:   # If any risky keyword is found, return False
        if word in question:
            return False

    return True                       # Otherwise, the question is safe to answer


print("Program started")              # Let the user know the chatbot is ready

while True:                           # Keep chatting until the user decides to quit
    user_question = input("You: ")

    if user_question.lower() == "exit":     # Stop the program if the user types "exit"
        print("Chatbot: Stay healthy! Goodbye.")
        break

    print("Chatbot:", user_question)    
    # Send the user's question to the AI model
    response = client.chat_completion(
    model="Qwen/Qwen2.5-3B-Instruct",
    
    messages=[
        {"role": "user", "content": "Hello, explain AI simply"}
    ],
    
    max_tokens=300,
    temperature=0.5
)
answer = response.choices[0].message["content"]    # Get the model's reply
print(answer)           # Print the chatbot's response







