#text to speech converter
#run this in terminal
#pip install playsound

from openai import OpenAI
import playsound

import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
response = "Hello"  #remove this

response = client.audio.speech.create(
  model="tts-1",
  voice="fable",
  input = response #change to response.content
)
response.stream_to_file("response.mp3")

player = playsound.playsound("response.mp3", True)
