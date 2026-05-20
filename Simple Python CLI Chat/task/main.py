# Implement the Python code using the `openai` library to create the assistant.
# Start with a system prompt for the chat completion API.
# Send a static message and receive a response from the API.
# Show the chat completion message.

import os
from dotenv import load_dotenv
import openai

load_dotenv()

api_key=os.environ.get("OPENAI_API_KEY", None)
# print(api_key) # will print 'openai_token'

# base_url = os.environ.get("BASE_URL", "https://litellm.aks-hs-prod.int.hyperskill.org")
model = os.environ.get("MODEL", "gpt-5.1")
role = os.environ.get("ROLE", "user")

client = openai.OpenAI(
    api_key=api_key,
    # base_url=base_url,
)

if __name__ == '__main__':
    user_prompt = "What are you?"

    try:
        response = client.responses.create(
            model=model,
            input=user_prompt
        )

        print(response.output_text)
    except openai.BadRequestError as e:
        print(f"Request failed: {e.message}")