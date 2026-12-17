
def validate_scripts(data):
    if not isinstance(data, dict):
        raise TypeError("data is not a dictionary")

    if "scripts" not in data:
        raise ValueError("scripts not in the dictionary")

    if not isinstance(data["scripts"], list):
        raise TypeError("scripts is not a list")
    
    if len(data["scripts"]) != 3:
        raise ValueError("script does not have three elements.")
    
    seen_ids = set()
    for script in data["scripts"]:
        script_id = script["id"]
        if not isinstance(script, dict):
            raise TypeError(f"{script} is not a dictionary")
        if "id" not in script:
            raise ValueError(f"id not in {script}")
        if not isinstance(script_id, str):
            raise ValueError(f"{script_id} is not a string")
        if "title" not in script:
            raise ValueError(f"title not in {script}")
        if "duration_seconds" not in script:
            raise ValueError(f"duration_seconds not in {script}")
        if "scenes" not in script:
            raise ValueError(f"scenes not in {script}")
        
        if script["id"].strip() in seen_ids:
            raise ValueError(f"duplicate script id detected {script_id}")
        seen_ids.add(script["id"].strip())
       

    
    return True

test_data = {
    "scripts": [{},{},{}]
}

print(validate_scripts(test_data))


