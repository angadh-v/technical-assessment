# Task: Deep Dictionary Navigation
# Instructions: Extract 'year'. If any key is missing, return "Unknown".

def get_vehicle_year(data):
    # TODO: Write your logic here safely
    print(data.keys())

    if 'specs' not in data.keys():
        return "Unknown"
    if 'model_info' not in data['specs'].keys():
        return "Unknown"
    if 'year' not in data['specs']['model_info'].keys():
        return "Unknown"
    return data['specs']['model_info']['year']
    

# Test Case
vehicle = {'specs': {'model_info': {'year': 2024}}}
# Expected: 2024
print(get_vehicle_year(vehicle))

# Test Case
vehicle = {'spec': {'model_info': {'year': 2024}}}
# Expected: 2024
print(get_vehicle_year(vehicle))