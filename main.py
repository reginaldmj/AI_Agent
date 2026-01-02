import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
# from google.genai import Client

def main():

    load_dotenv()
    api_key = os.environ.get('GEMINI_API_KEY')
    if api_key is None:
        raise RuntimeError('GEMINI_API_KEY environment variable not set')

    client = genai.Client(api_key=api_key)
    
    parser = argparse.ArgumentParser(description="AI_Agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    # Now we can access `args.user_prompt`

    #model
    response = client.models.generate_content(

    model='gemini-2.5-flash', 
    contents=messages 
    )
    if response.usage_metadata is None:
        raise RuntimeError('usage_metadata none')
    
    if args.verbose:
        print(f'User Prompt: {args.user_prompt}')
        prompt_tokens = response.usage_metadata.prompt_token_count
        response_tokens = response.usage_metadata.candidates_token_count
        print(f'Prompt tokens: {prompt_tokens}')
        print(f'Response tokens: {response_tokens}')
    
    
    print('Response: ')
    print(response.text)

     


if __name__=="__main__":
    main()