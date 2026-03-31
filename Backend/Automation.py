# Import required libraries
from AppOpener import close, open as appopen
from webbrowser import open as webopen
from pywhatkit import search, playonyt
from dotenv import dotenv_values
from bs4 import BeautifulSoup
from rich import print
from groq import Groq
import webbrowser
import subprocess
import requests
import keyboard
import asyncio
import os

# Load environment variables
env_vars = dotenv_values(".env")
GroqAPIKey = env_vars.get("GroqAPIKey")

# CSS classes for HTML parsing
classes = [
    "zCubwf", "hgKElc", "LTKOO sY7ric", "Z0LcW",
    "gsrt vk_bk FzvWSb YwPhnf", "pclqee",
    "tw-Data-text tw-text-small tw-ta",
    "IZ6rdc", "O5uR6d LTKOO", "vlzY6d",
    "webanswers-webanswers_table__webanswers-table",
    "dDoNo ikb4Bb gsrt", "sXLaOe",
    "LWkfKe", "VQF4g", "qv3Wpe",
    "kno-rdesc", "SPZz6b"
]

# User agent for web requests
useragent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.75 Safari/537.36"

# Initialize Groq client
client = Groq(api_key=GroqAPIKey)

# Professional responses for user interactions
professional_responses = [
    "Your satisfaction is my top priority; feel free to reach out if there's anything else I can help you with.",
    "I'm at your service for any additional questions or support you may need—don't hesitate to ask."
]

# Chat messages list
messages = []

# System message for content writing
SystemChatBot = [{
    "role": "system",
    "content": f"Hello, I am {os.environ['Username']}, You're a content writer. You have to write content like letters, codes, applications, essays, notes, songs, poems etc."
}]

def GoogleSearch(Topic):
    """Perform Google search using pywhatkit"""
    search(Topic)
    return True

def Content(Topic):
    """Generate content using AI and save to file"""

    def OpenNotepad(File):
        """Open file in Notepad"""
        default_text_editor = "notepad.exe"
        subprocess.Popen([default_text_editor, File])

    def ContentWriterAI(prompt):
        """Generate content using AI"""
        messages.append({"role": "user", "content": f"{prompt}"})

        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=SystemChatBot + messages,
            max_tokens=2048,
            temperature=0.7,
            top_p=1,
            stream=True,
            stop=None
        )

        Answer = ""

        for chunk in completion:
            if chunk.choices[0].delta.content:
                Answer += chunk.choices[0].delta.content

        Answer = Answer.replace("</s>", "")
        messages.append({"role": "assistant", "content": Answer})
        return Answer

    Topic = Topic.replace("Content ", "")
    ContentByAI = ContentWriterAI(Topic)

    with open(rf"Data\{Topic.lower().replace(' ','')}.txt", "w", encoding="utf-8") as file:
        file.write(ContentByAI)

    OpenNotepad(rf"Data\{Topic.lower().replace(' ','')}.txt")
    return True

def YouTubeSearch(Topic):
    """Search for topic on YouTube"""
    Url4Search = f"https://www.youtube.com/results?search_query={Topic}"
    webbrowser.open(Url4Search)
    return True

def PlayYoutube(query):
    """Play video on YouTube"""
    playonyt(query)
    return True

def OpenApp(app, sess=requests.session()):
    """Open application or relevant webpage"""
    try:
        appopen(app, match_closest=True, output=True, throw_error=True)
        return True
    except:

        def extract_links(html):
            """Extract links from HTML"""
            if html is None:
                return []
            soup = BeautifulSoup(html, "html.parser")
            links = soup.find_all("a", {"jsname": "UWckNb"})
            return [link.get("href") for link in links]

        def search_google(query):
            """Perform Google search"""
            url = f"https://www.google.com/search?q={query}"
            headers = {"User-Agent": useragent}
            response = sess.get(url, headers=headers)

            if response.status_code == 200:
                return response.text
            else:
                print("Failed to retrieve search results.")
            return None

        html = search_google(app)

        if html:
            link = extract_links(html)[0]
            webopen(link)

        return True

def CloseApp(app):
    """Close application"""
    if "chrome" in app:
        pass
    else:
        try:
            close(app, match_closest=True, output=True, throw_error=True)
            return True
        except:
            return False

def System(command):
    """Execute system-level commands"""

    def mute():
        """Mute system volume"""
        keyboard.press_and_release("volume mute")

    def unmute():
        """Unmute system volume"""
        keyboard.press_and_release("volume mute")

    def volume_up():
        """Increase volume"""
        keyboard.press_and_release("volume up")

    def volume_down():
        """Decrease volume"""
        keyboard.press_and_release("volume down")

    if command == "mute":
        mute()
    elif command == "unmute":
        unmute()
    elif command == "volume up":
        volume_up()
    elif command == "volume down":
        volume_down()

    return True

async def TranslateAndExecute(commands: list[str]):
    """Translate and execute user commands asynchronously"""

    funcs = []

    for command in commands:

        if command.startswith("open "):

            if "open it" in command:
                pass
            elif "open file" == command:
                pass
            else:
                funcs.append(asyncio.to_thread(OpenApp, command.removeprefix("open ")))

        elif command.startswith("general "):
            pass

        elif command.startswith("realtime "):
            pass

        elif command.startswith("close "):
            funcs.append(asyncio.to_thread(CloseApp, command.removeprefix("close ")))

        elif command.startswith("play "):
            funcs.append(asyncio.to_thread(PlayYoutube, command.removeprefix("play ")))

        elif command.startswith("content "):
            funcs.append(asyncio.to_thread(Content, command.removeprefix("content ")))

        elif command.startswith("google search "):
            funcs.append(asyncio.to_thread(GoogleSearch, command.removeprefix("google search ")))

        elif command.startswith("youtube search "):
            funcs.append(asyncio.to_thread(YouTubeSearch, command.removeprefix("youtube search ")))

        elif command.startswith("system "):
            funcs.append(asyncio.to_thread(System, command.removeprefix("system ")))

        else:
            print(f"No Function Found. For {command}")

    results = await asyncio.gather(*funcs)

    for result in results:
        yield result

async def Automation(commands: list[str]):
    """Main automation function"""
    async for _ in TranslateAndExecute(commands):
        pass
    return True

if __name__ == "__main__":
    # Example usage
    commands = [
        "open notepad",
        "content Write a letter to my friend inviting him to my birthday party next week.",
        "google search Python programming",
        "youtube search Python programming tutorials",
        "play Python programming tutorial by Corey Schafer",
        "system mute"
    ]

    asyncio.run(Automation(commands))