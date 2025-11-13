#recipe dictionary
recipes = {}

#Fix delete and prevent next from being added to list
#menu
def main_menu():
    while True:
        print("Welcome to your Digital Recipe Book!\n What would you like to do?")
        print("1. View Recipes")
        print("2. Add New Recipe")
        print("3. Search for Recipe")
        print("4. Delete Recipe")
        print("5. Exit")
        user_choice()


def user_choice():
    choice = input("Please select 1-5: ")
    if choice == "1":
        view_recipes()
    elif choice == "2":
        add_recipe()
    elif choice == "3":
        search_recipes()
    elif choice == "4":
        delete_recipe()
    elif choice == "5":
        exit
    else:
        print("\nError: Please select 1-5\n")


#view recipes
def view_recipes():
    if not recipes:
        print("\nYou currently have no recipes.\n")
    else: 
        print("\n---All Recipes---\n")
        for name, description in recipes.items():
            print(f"\nName: {name}")
            print(f"    Descrption: {description["description"]}\n")

#add recipes
def add_recipe():
    total_ingredients = []
    total_instructions = []
    name = valid_input (
        prompt = "What is this a recipe for: ",
        error = "\n---Please enter name for recipe---\n"
    )
    description = valid_input (
        prompt = "Add a description for the recipe: ",
        error =  "\n---Please enter name for recipe---\n"
    )
    #loop for ingredients
    while True:
        ingredient = input("\nWhat ingredients are needed? When done please type 'next':  ")
        total_ingredients.append(ingredient)
        if ingredient == "next":
            break
    #loop for instructions
    while True:
        instruction = input("\nWhat instructions are needed? When done please type 'next':  ")
        if instruction == "next":
            break
        else:
            total_instructions.append(instruction)


    recipes[name] = {
        "description" : description,
        "ingredients" : total_ingredients,
        "instructions" : total_instructions
    }

    print(f"\n---Recipe for {name} has been saved---\n")


#valid input
def valid_input(prompt,error):
    while True:
        user_input = input(prompt)
        if user_input:
            return user_input
        else:
            print(error)


#view specific recipe
def search_recipes():
    search = input("What recipe would you like to search for: ")
    if search in recipes:
        details = recipes[search]
        print(f"Name : {search}")
        print(f"    Descrption: {details["description"]}")
        print(f"    Ingredients: {details["ingredients"]}")
        print(f"    Instructions: {details["instructions"]}\n")
    else:
        print(f" Recipe for {search} not found.\n")

def delete_recipe():
    delete = input("What recipe do you want to delete?")
    if delete in recipes:
        choice = input("\nAre you sure you want to delete this recipe?\n")
        if choice == "yes":
            del recipes[delete]
            print("\nRecipe has been deleted. Returning to main menu.\n")
        else:
            print("\nCanceling.\n")
    else:
        print("\nThat recipe cannot be found. Returning to main menu.\n")


#main
if __name__ == "__main__":
    main_menu()


# add descrpition