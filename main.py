import os
from dotenv import load_dotenv
from google import genai

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("API key not found")

    client = genai.Client(api_key=api_key)
        

    query = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    response = client.models.generate_content(
        model ="gemini-2.5-flash",contents = query)
        
    if response.usage_metadata:
        tokens_in = response.usage_metadata.prompt_token_count
        tokens_out = response.usage_metadata.candidates_token_count
    else:
        raise RuntimeError("Metadata is none")

    usage_message = f"Prompt tokens: {tokens_in}\nResponse tokens: {tokens_out}"
    print(usage_message)
    print(response.text)

if __name__ == "__main__":
    main()
