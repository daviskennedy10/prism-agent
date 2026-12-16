import json


def load_brand(filepath):
    with open(filepath, "r", encoding="utf-8") as file:
        return json.load(file)
    return json.loads(content)



brand = load_brand("data/gardia.json")
print(brand)
print(brand["brand_name"])
