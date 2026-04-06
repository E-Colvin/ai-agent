import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function
import argparse

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("Error: API key not found")

    client = genai.Client(api_key=api_key)
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20): 
        response = client.models.generate_content(
            model ="gemini-2.5-flash",
            contents = messages,
            config=types.GenerateContentConfig(
                    tools=[available_functions], system_instruction=system_prompt
                ))
            #config=types.GenerateContentConfig(system_instruction=system_prompt))

        if response.usage_metadata:
            tokens_in = response.usage_metadata.prompt_token_count
            tokens_out = response.usage_metadata.candidates_token_count
        else:
            raise RuntimeError("Error: Metadata is none")


        #check candidates property
        if response.candidates != []:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if args.verbose:
            usage_message = f"User prompt: {args.user_prompt}\nPrompt tokens: {tokens_in}\nResponse tokens: {tokens_out}"
            print(usage_message)

        if response.function_calls:
            for function_call in response.function_calls:
                print(f"Calling function: {function_call.name}({function_call.args})")
                function_call_result = call_function(function_call)
                if not function_call_result or function_call_result.parts == []:
                    raise Exception("function call result has empty list")
                
                if not function_call_result.parts[0].function_response:
                    raise Exception("function_response is none")

                if not function_call_result.parts[0].function_response.response:
                    raise Exception("function_response.response is none")
                
                print(f"-> {function_call_result.parts[0].function_response.response}")

        else:
            print(response.text)
        
        messages.append(types.Content(role="user", parts=function_call_result.parts))

        if not response.function_calls:
            print(response.text)
            break

        if _ == 19:
            sys.exit(1)

if __name__ == "__main__":
    main()