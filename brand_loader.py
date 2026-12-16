import json


def load_brand(filepath):
    with open(filepath, "r", encoding="utf-8") as file:
        return json.load(file)


def validate_brand(brand):
    if "brand_name" not in brand:
        raise ValueError("brand must contain brand name")
    if "product_description" not in brand:
        raise ValueError("brand must contain product description")
    if "approved_claims" not in brand:
        raise ValueError("brand must contain approved claims")
        
    if not isinstance(brand["brand_name"], str):
        raise TypeError("brand name must be a string")
    if brand["brand_name"].strip() == "":
        raise ValueError("brand must contain brand name")

    if not isinstance(brand["product_description"], str):
        raise TypeError("product description must be a string")
    if brand["product_description"].strip() == "":
        raise ValueError("brand must contain product description")

    if not isinstance(brand["approved_claims"], list):
        raise TypeError("approved claim must be a list")
    if len(brand["approved_claims"]) == 0:
        raise ValueError("brand must contain approved claims")
    for claim in brand["approved_claims"]:
        if not isinstance(claim,str):
            raise TypeError("all claims must be strings")
            
        if claim.strip() == "":
            raise ValueError("all claims must be non-empty")
        

    return True

if __name__ == "__main__":

    brand = load_brand("data/gardia.json")
    if validate_brand(brand):
        print(True)
    else:
        print(False)
    print(brand)
    print(brand["brand_name"])
