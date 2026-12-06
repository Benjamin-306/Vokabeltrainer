import json

ENGLISH = "data/english"
FRENCH = "data/french"
SPANISH = "data/spanish"
LATIN = "data/latin"
MATHS = "data/maths"
PHYSICS = "data/physics"
CHEMISTRY = "data/chemistry"
GEOGRAPHY = "data/geography"

def change_language(new_language:str):
    language = new_language
    
    save_language(language)
    language = load_language()

    return language

def return_language():
    language = load_language()

    return language

def save_language(language):
    data = {
        "language" : language
    }

    with open("data/language.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def load_language():
    with open("data/language.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    language = data["language"]

    return language