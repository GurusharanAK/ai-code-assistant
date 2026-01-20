import os
import argparse
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("API Key Not Found")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()
prompt = args.user_prompt

client = genai.Client(api_key = api_key)
response = client.models.generate_content(
    model='gemini-2.5-flash', contents=prompt
)

metadata = response.usage_metadata
if metadata:
    prompt_tokens = metadata.prompt_token_count
    response_tokens = metadata.candidates_token_count
else:
    raise RuntimeError("Failed API Request")


def main():
    print("User prompt:", prompt)
    print("Prompt tokens:", prompt_tokens)
    print("Response tokens:", response_tokens)
    print("Response:")
    print(response.text)

if __name__ == "__main__":
    main()
