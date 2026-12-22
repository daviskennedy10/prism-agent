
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
        
        if not isinstance(script, dict):
            raise TypeError(f"{script} is not a dictionary")
        if "id" not in script:
            raise ValueError(f"id not in {script}")
        script_id = script["id"]
        if not isinstance(script_id, str):
            raise TypeError(f"{script_id} is not a string")
        if script_id.strip() == "":
            raise ValueError(f"script_id is empty")
        
        if "title" not in script:
            raise ValueError(f"title not in {script}")
        if "duration_seconds" not in script:
            raise ValueError(f"duration_seconds not in {script}")
        if "scenes" not in script:
            raise ValueError(f"scenes not in {script}")
        
        if not isinstance(script["scenes"], list):
            raise TypeError(f"scene belonging to {script_id} is not a list")
        if len(script["scenes"]) == 0:
            raise ValueError(f"scene belongin to {script_id} is empty")
        for scene in script["scenes"]:
            validate_scene(scene)
        
        validate_scene_timing(script["scenes"], script["duration_seconds"])
        
        if script["id"].strip() in seen_ids:
            raise ValueError(f"duplicate script id detected {script_id}")
        seen_ids.add(script["id"].strip())
       

    
    return True

def validate_scene(scene):
    ALLOWED_BEATS = {
        "positioning",
        "target",
        "complication",
        "promise",
        "sensory_cue",
        "pack_price",
        "pay_off"
    }
    if not isinstance(scene, dict):
        raise TypeError("scene is not a dictionary")
    if "start_time" not in scene:
        raise ValueError(f"start time is not in {scene}")
    if "end_time" not in scene:
        raise ValueError(f"end_time is not in {scene}")
    if "beat" not in scene:
        raise ValueError(f"beat is not in scene{scene}")
    if "visual" not in scene:
        raise ValueError(f"visual is not in {scene}")
    if "audio" not in scene:
        raise ValueError(f"audio is not in {scene}")
    if not isinstance(scene["start_time"], (int,float)):
        raise TypeError("start time is not a number")
    if isinstance(scene["start_time"], bool):
        raise TypeError("start time is a boolean")
    if isinstance(scene["end_time"],bool):
        raise TypeError("end_time is a boolean")
    if not isinstance(scene["end_time"], (int,float)):
        raise TypeError("end time is not a number")
    if scene["start_time"] < 0:
        raise ValueError("start time is less than 0 seconds")
    if scene["end_time"] <= scene["start_time"]:
        raise ValueError("end_time happens before scene start time.")
    if not isinstance(scene["beat"], str):
        raise TypeError("beat is not a string")
    if scene["beat"] not in ALLOWED_BEATS:
        raise ValueError("beat is not one of the allowed values")
    if not isinstance(scene["visual"], str):
        raise AttributeError("visual is not a string")
    if scene["visual"].strip() == "":
        raise ValueError("visual cannot be empty")
    if not isinstance(scene["audio"], str):
        raise AttributeError("audio is not a string")
    if scene["audio"].strip() == "":
        raise ValueError("audio cannot be empty")
    return True

def validate_scene_timing(scenes, duration_seconds):
    prev = 0
    for element in scenes:
        if prev != element["start_time"]:
            raise ValueError("there is a gap in time")
        prev = element["end_time"]
    
    if prev != duration_seconds:
        raise ValueError("sscene is not up to required duration")
    return True

        



if __name__ == "__main__":
    test_data = {
        "scripts": [
            {
                "id": "script_001",
                "title": "Night Reader",
                "duration_seconds": 30,
                "scenes": [
                    {"start_time": 0, "end_time": 5, "beat": "positioning",
                    "visual": "A student studying at night",
                    "audio": "Mosquito buzzing"},
                    {"start_time": 7, "end_time": 12, "beat": "positioning",
                    "visual": "A student studying at night",
                    "audio": "Mosquito buzzing"},
                    {"start_time": 12, "end_time": 30, "beat": "positioning",
                    "visual": "A student studying at night",
                    "audio": "Mosquito buzzing"},
                    
                ]
            },
            {
                "id": "script_002",
                "title": "Market Till Night",
                "duration_seconds": 30,
                "scenes": [
                    {"start_time": 0, "end_time": 5, "beat": "positioning",
                    "visual": "A student studying at night",
                    "audio": "Mosquito buzzing"},
                    {"start_time": 7, "end_time": 12, "beat": "positioning",
                    "visual": "A student studying at night",
                    "audio": "Mosquito buzzing"},
                    {"start_time": 12, "end_time": 30, "beat": "positioning",
                    "visual": "A student studying at night",
                    "audio": "Mosquito buzzing"},
                    
                ]
            },
            {
                "id": "script_003",
                "title": "Family Night Shield",
                "duration_seconds": 30,
                "scenes": [
                    {"start_time": 0, "end_time": 5, "beat": "positioning",
                    "visual": "A student studying at night",
                    "audio": "Mosquito buzzing"},
                    {"start_time": 7, "end_time": 12, "beat": "positioning",
                    "visual": "A student studying at night",
                    "audio": "Mosquito buzzing"},
                    {"start_time": 12, "end_time": 30, "beat": "positioning",
                    "visual": "A student studying at night",
                    "audio": "Mosquito buzzing"},
                    
                ]
            }
        ]
    }

    print(validate_scripts(test_data))
    valid_scene = {
        "start_time": 0,
        "end_time": 4,
        "beat": "positioning",
        "visual": "A student studying at night",
        "audio": "Mosquito buzzing"
    }

    print(validate_scene(valid_scene))


