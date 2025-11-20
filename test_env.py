# test_env.py
import os
from dotenv import load_dotenv
load_dotenv()

print("OPENROUTER_API_KEY:", bool(os.getenv("OPENROUTER_API_KEY")))
print("OPENAI_API_KEY:", bool(os.getenv("OPENAI_API_KEY")))
print("PYTHON PATH:", os.getcwd())
