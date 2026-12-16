

def add_expense(key, value, category, store):
    if not isinstance(value, (int, float)) or value <= 0 or not isinstance(key, str) or not isinstance(category, str):
        print("Invalid input format")
        return

    store.setdefault(key, {"value": value, "category": category})
    print("Expense added successfully")

def get_expenses(store):
    print(f"Here is your expenses: {store.get()}")

def total_expenses(store):
    totalValue = 0

    for v in store.values():
        totalValue += v

    if totalValue <= 0:
        print("Nothing found")
        return

    print(f"Here is total expense: {totalValue}")

def serachByCategory(category, store):
    if not isinstance(category, str):
        print("Invalid input format")
        return 

    result = store.get(category)

    if result is False:
        print("Nothing found")
        return 

    print(f"Here is your expense: {result}")


def main():
    user_input = input("Enter command (add, get, total, search, exit): ")   

    if user_input not in ["add", "get", "total", "search", "exit"]:
        return "Invalid input format"

    store = {}

    if user_input == "add":
        name = input("Enter name: ")
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        
        add_expense(name, amount, category, store)

    if user_input == "get":
         get_expenses(store)

    if user_input == "total":
             total_expenses(store)

    if user_input == "search":
        category = input("Enter category name")

        serachByCategory(category, store)

    if user_input == "exit":
        return "Exit successfully"



main()
