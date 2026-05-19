import os, argparse, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key == None:
        raise RuntimeError("No API key provided")
    else:
        client = genai.Client(api_key=api_key)

        parser = argparse.ArgumentParser(description="Chatbot")
        parser.add_argument("user_prompt", type=str, help="User prompt")
        parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
        args = parser.parse_args()

        messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

        for _ in range(20):
            response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages,
            config=types.GenerateContentConfig(system_instruction=system_prompt,
            tools=[available_functions]),
            )

            if response.candidates:
                for candidate in response.candidates:
                    messages.append(candidate.content)
            if response.usage_metadata == None:
                raise RuntimeError("Failed API request")
            if response.function_calls != None and len(response.function_calls) != 0:
                function_responses = []
     
                for i in response.function_calls:
                    result = call_function(i, args.verbose)
                    if (
                        not result.parts
                        or not result.parts[0].function_response
                        or not result.parts[0].function_response.response
                    ):
                        raise RuntimeError(f"Empty function response for {i.name}")
                    if args.verbose:
                        print(f"-> {result.parts[0].function_response.response}")
                    function_responses.append(result.parts[0])
                messages.append(types.Content(role="user", parts=function_responses))

            
            else:
                if args.verbose == True:
                    print(f"User prompt: {args.user_prompt}")
                    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
                    
                else:
                    print(response.text)
                
                break
        else:
            print("Max iterations reached without a final answer")
            sys.exit(1)


if __name__ == "__main__":
    main()
