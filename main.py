import argparse
import os
import sys

from call_function import available_functions, call_function
from config import OPENAI_BASE_URL, OPENAI_MODEL, MAX_ITERATIONS
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt

def main() -> None:

    parser = argparse.ArgumentParser(description="AI Chatbot")
    parser.add_argument("user_prompt", type=str, help="Prompt for AI Chatbot")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()

    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("failed to read OpenRouter API key. Check .env file for OPENROUTER_API_KEY definition")

    client = OpenAI(
        base_url = OPENAI_BASE_URL,
        api_key = api_key,
    )

    messages = [
        { "role": "system", "content": system_prompt },
        { "role": "user", "content": args.user_prompt },
    ]

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")

    for iteration in range(0, MAX_ITERATIONS):
        try:
            response = generate_content(client, messages, args.verbose)
            if response:
                print(response)
                return

        except Exception as e:
            print(f"Error in generate_content: {e}")

    print("Failed to complete task after {MAX_ITERATIONS} attempts")
    sys.exit(1)


def generate_content(client: OpenAI, messages: list, verbose: bool=False) -> str | None:
    response = client.chat.completions.create(
        model = OPENAI_MODEL,
        messages = messages,
        tools = available_functions,
    )

    if not response.usage:
        raise RuntimeError("no usage data returned")

    if verbose:
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

    message = response.choices[0].message
    messages.append(message)

    if not message.tool_calls:
        return message.content # final message

    for tool_call in message.tool_calls:
        if tool_call.type != "function":
            continue

        result_message: dict[str, str] = call_function(tool_call, verbose)
        messages.append(result_message)

        if not result_message.get("content"):
            raise RuntimeError(f"No response for {tool_call.function.name}")

        if verbose:
            print(f"-> {result_message['content']}")

    return None # not finished

if __name__ == "__main__":
    main()
