import json
from brand_loader import load_brand, validate_brand
from dotenv import load_dotenv
from anthropic import Anthropic
import os

def build_script_prompt(brand):
    brand_json = json.dumps(brand, indent=2)
    prompt = f"""You are a script writer.

    Here is the brand information:
    {brand_json}


    Generate exactly three distinct 30-second commercial script options.
    Follow the structure: positioning -> target -> complication -> promise -> sensory cue -> packaging/price -> payoff
    Use only approved product claims.
    Include the product's pack size and price.
    Give each option a title, scene descriptions, timing, and dialogue/voiceover.
    """

    return prompt

def generate_scripts(brand):
    validate_brand(brand)
    prompt = build_script_prompt(brand)

    load_dotenv()

    client = Anthropic(
        api_key = os.getenv("ANTHROPIC_API_KEY")
    )

    message = client.messages.create(
        max_tokens =5000,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        model="claude-opus-5-5",
    )

    print("Stop reason:", message.stop_reason)
    print("Output tokens:", message.usage.output_tokens)

    if message.stop_reason == "max_tokens":
        raise RunTimeError("max tokens reached and message truncated")

    text = ""
    for block in message.content:
        if block.type == "text":
            text += " "  + block.text
    return text

if __name__ == "__main__":
    brand = load_brand("data/gardia.json")
    print(generate_scripts(brand))
    