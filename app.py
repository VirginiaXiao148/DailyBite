


class Food:
    def __init__(self, name, date):
        self.name = name
        self.date = date
        

foods: list[Food] = []

def register_food():
    date = input("When did you eat?")
    name = input("What did you eat")
    foods.append(Food(name,date))

def list_food():
    for food in foods:
        print(f"Food: {food.name} Date: {food.date}")


def search_food():
    search = input("Do you want to search by the date or the food?")
    
    if search.contains("date"):
        date = input("What date?")
        for food in foods:
            if food.date.equals(date):
                return food
    
    elif search.contains("food"):
        food_search = input("What food?")
        for food in foods:
            if food.date.equals(food_search):
                return food
 
def show_food():
    food = search_food()
    print(f"Food: {food.name} Date: {food.date}")

def erase_food():
    food = search_food()
    foods.remove(food)

def main_menu():
    show = True
    while show:
        print("1. Register food")
        print("2. List food")
        print("3. Search food")
        print("4. Erase food")
        print("5. Exit")
        choice = input("What do you want to do?")
        if choice.equals("1"):
            register_food()
        elif choice.equals("2"):
            list_food()
        elif choice.equals("3"):
            show_food()
        elif choice.equals("4"):
            erase_food()
        elif choice.equals("5"):
            show = False
    


