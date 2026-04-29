"""
from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model

model = init_chat_model("mistral-small-2603")

response = model.invoke("Write a poem on AI")

print(response.content)
"""

# Also we can do this


from dotenv import load_dotenv

load_dotenv()

from langchain_mistralai import ChatMistralAI

model = ChatMistralAI(
    model="mistral-small-2506", temperature=0.7, max_tokens=20
)  # temperature is used for more creativity

response = model.invoke("Write a poem on AI")

print(response.content)
