import json 
import os

def load_recipes():
    if os.path.exists("recipes.json"):
        with open("recipes.json", "r") as file:
            return json.load(file)
    return []

def save_recipes(recipes):
    with open("recipes.json", "w") as file:
        json.dump(recipes, file, indent=4)

def add_recipes():
    title = input("recipe name: ").strip()
    ingredients = input("ingredients (separate w/ comma): ").split(",")
    instructions = input("instructions: ").strip()

    recipes = load_recipes()
    recipes.append({
        "title": title,
        "ingredients": [i.strip() for i in ingredients],
        "instructions": instructions
    })
    save_recipes(recipes)
    print(f" '{title}' was added to your recipes!" )

def view_recipes():
    recipes = load_recipes()
    if not recipes:
        print("oops! you don't have recipes yet!")
        return 
    for i, recipe in enumerate(recipes, start=1):
        print(f"\n{i}. {recipe['title']}")
        print(f"  Ingredients: {', '.join(recipe['ingredients'])}")
        print(f"  Instructions: {recipe['instructions']}")
def search_recipe():
    key = input("search (recipe name): ").lower().strip()
    recipes = load_recipes()
    results = [r for r in recipes if key in r["title"].lower()]
    if not results:
        print("none found :()")
        return
    for i, r in enumerate(results, start=1):
        print(f"\n{i}. {r['title']}")
        print(f"  Ingredients: {', '.join(r['ingredients'])}")
        print(f"  Instructions: {r['instructions']}")

def delete_recipe():
    title = input("which recipe would you like to delete: ").strip()
    recipes = load_recipes()

    removed = [r for r in recipes if r["title"].lower() != title.lower()]
    if len(removed) == len(recipes):
        print("error. no recipes with that name.")
    else:
        save_recipes(removed)
        print(f" '{title}' was deleted from your recipes.")
def main():
    while True:
        print("\n --- Recipe Keeper ---")
        print("1. add a recipe!")
        print("2. view your recipes")
        print("3. search for a recipe")
        print("4. delete a recipe")
        print("5. exit")

        choice = input("choose an option (1-5): ").strip()

        if choice == "1":
            add_recipes()
        elif choice == "2":
            view_recipes()
        elif choice == "3":
            search_recipe()
        elif choice == "4":
            delete_recipe()
        elif choice == "5":
            break
        else:
            print("invalid! try again pls:)")
if __name__ == "__main__":
    main()
    
