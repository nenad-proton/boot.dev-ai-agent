import os, argparse 
from dotenv import load_dotenv
from google import genai

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key == None:
        raise RuntimeError("No API key provided")
    else:
        client = genai.Client(api_key=api_key)

        parser = argparse.ArgumentParser(description="Chatbot")
        parser.add_argument("user_prompt", type=str, help="User prompt")
        args = parser.parse_args()

        response = client.models.generate_content(
        model='gemini-2.5-flash', contents=f"{args}"
        )

        if response.usage_metadata == None:
            raise RuntimeError("Failed API request")
        else:
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(response.text)
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    main()
