import os
from crewai import LLM
from dotenv import load_dotenv


load_dotenv()

llm = LLM(
    model="gemini/gemini-3.1-flash-lite",
    api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.1,
    max_tokens=2000,        # limit output per call

)