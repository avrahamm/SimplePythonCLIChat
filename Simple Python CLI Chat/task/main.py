# Implement the Python code using the `openai` library to create the assistant.
# Start with a system prompt for the chat completion API.
# Send a static message and receive a response from the API.
# Show the chat completion message.

import os, json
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

# This flag variable is changed by end_conversation function call
# invoked by a model in tool_calls
is_terminated = False


def calculate_cost(input_tokens, output_tokens):
    """Calculate USD cost for gpt-5-mini."""
    input_cost = (input_tokens / 1_000_000) * 0.250 # $0.250 per 1M input tokens
    output_cost = (output_tokens / 1_000_000) * 2.000 # $2.000 per 1M output tokens
    return input_cost + output_cost


def end_conversation():
    global is_terminated
    is_terminated = True

if __name__ == '__main__':
    my_tools = [
         {
            "type": "function",
            "name": "end_conversation",
            "description": "End conversation",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
            },
            "strict": False
        }
    ]
    conversation = client.conversations.create()

    try:
        while not is_terminated:
            user_prompt = input("Enter a message: ")
            response = client.responses.create(
                model=model,
                input=user_prompt,
                tools=my_tools,
                conversation=conversation.id
            )

            for item in response.output:
                if item.type == "function_call" and item.name == "end_conversation":
                    print(item.call_id)
                    end_conversation()

            total_cost = calculate_cost(response.usage.input_tokens, response.usage.output_tokens)
            print("You: " + user_prompt)
            print("Assistant: " + response.output_text)
            print("Cost: $" + f"{total_cost:.8f}")

    except openai.BadRequestError as e:
        print(f"Request failed: {e.message}")