import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from call_function import call_function, available_functions 


def main():

    parser = argparse.ArgumentParser(description="AI Agent")

    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("prompt", nargs="+")

    args = parser.parse_args()

    user_prompt = " ".join(args.prompt)

    load_dotenv()
    api_key = os.getenv("GeminiAPIKey")

    client = genai.Client(api_key=api_key)

    system_prompt = """
You are a helpful AI coding agent.

You can:
- List files and directories
- Read file contents
- Execute Python files
- Write files

All paths are relative to working directory.
"""

    # 🔥 IMPORTANT: seed conversation
    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=user_prompt)]
        )
    ]

    for _ in range(20):

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
            ),
        )

        # 🧠 store model response in memory
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        # 🔧 handle tool calls
        if response.function_calls:
            function_responses = []

            for function_call in response.function_calls:
                result = call_function(function_call, verbose=args.verbose)
                function_responses.append(result.parts[0])

                if args.verbose:
                    print(f"-> {result.parts[0].function_response.response}")

            messages.append(
                types.Content(
                    role="user",
                    parts=function_responses
                )
            )

        else:
            # 🎯 FINAL ANSWER
            print("Final response:")
            print(response.text)
            return

    print("Max iterations reached without final response.")
    exit(1)


if __name__ == "__main__":
    main()
