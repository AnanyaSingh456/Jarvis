# Import required libraries
import asyncio
from random import randint
from urllib import response
from PIL import Image
import requests
from dotenv import get_key
import os
from time import sleep

def open_images(prompt: str, Count: int = 4):
    """Open and display generated images"""
    folder_path = r"Data"
    prompt_clean = prompt.replace(" ", "_")

    for i in range(1, Count + 1):
        image_path = os.path.join(folder_path, f"{prompt_clean}{i}.jpg")

        try:
            img = Image.open(image_path)
            print(f"Opening image: {image_path}")
            img.show()
            sleep(1)

        except IOError:
            print(f"Unable to open {image_path}")


# Hugging Face API configuration
API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"
headers = {"Authorization": f"Bearer {get_key('.env', 'HuggingFaceAPIKey')}"}

async def query(payload):
    """Send query to Hugging Face API asynchronously"""
    response = await asyncio.to_thread(requests.post, API_URL, headers=headers, json=payload)
    return response.content


async def generate_images(prompt: str, Count: int = 4):
    """Generate images using Hugging Face Stable Diffusion API"""
    tasks = []

    for _ in range(Count):
        payload = {
            "inputs": f"{prompt}, quality=4K, sharpness=maximum, Ultra High details, high resolution, seed = {randint(0, 1000000)}",
        }
        task = asyncio.create_task(query(payload))
        tasks.append(task)

    image_bytes_list = await asyncio.gather(*tasks)

    for i, image_bytes in enumerate(image_bytes_list):
        with open(f"Data/{prompt.replace(' ', '_')}{i + 1}.jpg", "wb") as f:
            f.write(image_bytes)


def GenerateImages(prompt: str, Count: int = 4):
    """Generate and open images"""
    asyncio.run(generate_images(prompt, Count))
    open_images(prompt, Count)


# Main loop to monitor for image generation requests
while True:

    try:
        with open(r"Frontend\Files\ImageGeneration.data", "r") as f:
            Data: str = f.read()

        Prompt, Status, Count = Data.split("|")
        Count = int(Count)

        if Status == "True":
            print("Generating Images...")
            ImageStatus = GenerateImages(prompt=Prompt, Count=Count)

            with open(r"Frontend\Files\ImageGeneration.data", "w") as f:
                f.write("False|False|0")
            break

        else:
            sleep(1)

    except Exception as e:
        print(f"Error: {e}")
        sleep(1)