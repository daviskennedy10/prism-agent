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
    Return a JSON object containing a scripts array.
    Give each script an id, title, duration_seconds, and scenes.
    Give every scene start_time, end_time, beat, visual, and audio.
    the allowed values for beat are: positioning, target, complication, promise, sensory_cue, pack_price, payoff.
    Make scene timestamps sequential, with each script covering exactly 30 seconds.
    Return only JSON, without Markdown code fences or explanatory text.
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

    if message.stop_reason != "end_turn":
        raise RuntimeError(f"Claude did not finish properly: {message.stop_reason}")

    text = ""
    for block in message.content:
        if block.type == "text":
            text += " "  + block.text
    parsed_response = json.loads(text)
    return parsed_response

if __name__ == "__main__":
    brand = load_brand("data/gardia.json")
    print(generate_scripts(brand))
    