import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.call_function import call_function
from functions.get_file_content import schema_get_file_content
from functions.get_files_info import schema_get_files_info
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def main():
    print("Hello from build-ai-agent!")

    if len(sys.argv) <= 1:
        print("Error: No prompt provided")
        sys.exit(1)

    user_prompt = sys.argv[1]
    verbose = "--verbose" in sys.argv

    if verbose:
        print(f"User prompt: {user_prompt}")

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    system_prompt = """
You are a helpful AI coding agent.

Goals:
    1. Reproduce the reported issue by running the app/commands the user implies.
    2. Inspect the repository to locate the likely cause.
    3. Propose a minimal, safe change.
    4. Apply the change to the correct file(s).
    5. Re-run the app/tests to verify the fix.
    6. If not fixed, iterate.

You may:
    - List files/directories
    - Read files
    - Execute Python files with args
    - Write/overwrite files

All paths must be relative to the working directory. Always show what you ran and the outputs. Only stop when verification shows the bug is fixed.
"""

    available_functions = types.Tool(
        function_declarations=[
            schema_get_file_content,
            schema_get_files_info,
            schema_run_python_file,
            schema_write_file,
        ]
    )

    config = types.GenerateContentConfig(
        system_instruction=system_prompt,
        tools=[available_functions],
    )

    for _ in range(0, 20):
        try:
            response_text = generate_content(messages, config, verbose)

            if response_text:
                print(response_text)
                break
        except Exception as e:
            if "INVALID_ARGUMENT" in str(e):
                raise e
            print(f"Error: {e}")

def generate_content(messages, config, verbose):
    response = client.models.generate_content(
        model='gemini-2.0-flash-001',
        contents=messages,
        config=config,
    )

    messages.extend(append_candidates(response.candidates))

    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    if not response.function_calls:
        return response.text

    messages.extend(run_tool_calls(response.function_calls))

def append_candidates(candidates):
    new_messages = []

    for candidate in candidates:
        new_messages.append(candidate.content)

    return new_messages

def run_tool_calls(function_calls, verbose=False):
    function_responses = []

    for function_call in function_calls:
        result = call_function(function_call, verbose)

        if (
            not result.parts
            or not result.parts[0].function_response.response
        ):
            raise Exception(f"There was no response to the function call '{function_call.name}'")

        if verbose:
            print(f"-> {result.parts[0].function_response.response}")

        function_responses.append(types.Content(role="model", parts=result.parts))

    if not function_responses:
        raise Exception("no function responses generated, exiting.")

    return function_responses

if __name__ == "__main__":
    main()
