import json
import os
SCORE_FILE ="save/highscore.json"

def load_highscore():
    if not os.path.exits(SCORE_FILE):
        return 0

    with open(SCORE_FILE,"r") as file:
        return json.laod(file).get("highscore",0)

def save_highscore(score):
    with open(SCORE_FILE,"w") as file:
        json.dump({"highscore":score},file,indent=4)