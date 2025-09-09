import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)
if len(sys.argv) > 1:
    user_prompt = sys.argv[1]
    is_verbose = True if sys.argv[2] == "--verbose" else False 
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)])
    ]
    response = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages)
    if is_verbose: 
        print(f"User prompt: {user_prompt}")
        print("Prompt tokens:",response.usage_metadata.prompt_token_count) 
        print("Response tokens:",response.usage_metadata.candidates_token_count)
else:
    print("Please provide a prompt as a command line argument.")
    sys.exit(1)
