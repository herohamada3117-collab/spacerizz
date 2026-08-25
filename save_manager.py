import json
import os
SAVE_FILE = "save/save.json"
def load_save():
    if not os.path.exists(SAVE_FILE):
        return{}

with open(SAVE_FILE,"r") as file:
    return json.load(file)

def save_game(data):
    with open(SAVE_FILE,"w") as file:
        json.dump(data,file,indent=4)