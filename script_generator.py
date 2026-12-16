import json
from brand_loader import load_brand, validate_brand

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

if __name__ == "__main__":
    brand = load_brand("data/gardia.json")
    validate_brand(brand)
    print(build_script_prompt(brand))