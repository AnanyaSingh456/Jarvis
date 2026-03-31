from googlesearch import search
from groq import Groq
from json import load, dump
import datetime
from dotenv import dotenv_values
import requests

# Load environment variables
env_vars = dotenv_values(".env")

Username = env_vars.get("Username")
Assistantname = env_vars.get("Assistantname")
GroqAPIKey = env_vars.get("GroqAPIKey")
SerpAPIKey = env_vars.get("SERPAPI_KEY")

# Initialize Groq client
client = Groq(api_key=GroqAPIKey)

# System instructions
System = f"""Hello, I am {Username}, You are a very accurate and advanced AI chatbot named {Assistantname} which has real-time up-to-date information from the internet.
*** Provide Answers In a Professional Way, make sure to add full stops, commas, question marks, and use proper grammar.***
*** Just answer the question from the provided data in a professional way. ***"""

# Load chat history or create new
try:
    with open(r"Data\ChatLog.json", "r") as f:
        messages = load(f)
except:
    with open(r"Data\ChatLog.json", "w") as f:
        dump([], f)
    messages = []

def GoogleSearch(query):
    """Perform Google search using SERPAPI"""
    url = "https://serpapi.com/search.json"

    params = {
        "q": query,
        "api_key": SerpAPIKey
    }

    response = requests.get(url, params=params)
    data = response.json()

    Answer = f"The search results for '{query}' are:\n[start]\n"

    if "organic_results" in data:
        for result in data["organic_results"][:5]:
            title = result.get("title", "")
            snippet = result.get("snippet", "")
            Answer += f"Title: {title}\nDescription: {snippet}\n\n"

    Answer += "[end]"
    return Answer

def AnswerModifier(Answer):
    """Clean response by removing empty lines"""
    lines = Answer.split("\n")
    non_empty_lines = [line for line in lines if line.strip()]
    return "\n".join(non_empty_lines)

# Initial system chat
SystemChatBot = [
    {"role": "system", "content": System},
    {"role": "user", "content": "Hi"},
    {"role": "assistant", "content": "Hello, how can I help you?"}
]

def Information():
    """Get current date and time information"""
    data = ""

    now = datetime.datetime.now()

    data += f"Day: {now.strftime('%A')}\n"
    data += f"Date: {now.strftime('%d')}\n"
    data += f"Month: {now.strftime('%B')}\n"
    data += f"Year: {now.strftime('%Y')}\n"
    data += f"Time: {now.strftime('%H')} hours, {now.strftime('%M')} minutes, {now.strftime('%S')} seconds.\n"

    return "Use this real-time information if needed:\n" + data

def RealtimeSearchEngine(prompt):
    """Main realtime search engine function"""
    global SystemChatBot, messages

    # Load chat log
    with open(r"Data\ChatLog.json", "r") as f:
        messages = load(f)

    messages.append({"role": "user", "content": f"{prompt}"})

    # Add search results
    SystemChatBot.append(
        {"role": "system", "content": GoogleSearch(prompt)}
    )

    # Generate response
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=SystemChatBot + [{"role": "system", "content": Information()}] + messages,
        temperature=0.7,
        max_tokens=2048,
        top_p=1,
        stream=True,
        stop=None
    )

    Answer = ""

    for chunk in completion:
        if chunk.choices[0].delta.content:
            Answer += chunk.choices[0].delta.content

    # Clean response
    Answer = Answer.strip().replace("</s>", "")

    messages.append({"role": "assistant", "content": Answer})

    # Save chat log
    with open(r"Data\ChatLog.json", "w") as f:
        dump(messages, f, indent=4)

    # Remove temporary system message
    SystemChatBot.pop()

    return AnswerModifier(Answer)

if __name__ == "__main__":
    while True:
        prompt = input("Enter your query: ")
        print(RealtimeSearchEngine(prompt))