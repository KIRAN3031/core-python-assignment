def add_item(menu, item):
    if item not in menu:
        menu.append(item)
    return menu

def remove_item(menu, item):
    if item in menu:
        menu.remove(item)
    else:
        print(f"Item '{item}' not found in the menu.")
    return menu

def check_item(menu, item):
    if item in menu:
        return f"{item} is available"
    else:
        return f"{item} is not available"

def input_menu():
    menu = []
    print("Enter menu items one by one (type 'done' when finished):")
    while True:
        item = input("Item: ")
        if item.lower() == 'done':
            break
        menu.append(item)
    return menu

initial_menu = input_menu()
add_item_name = input("Enter item to add: ")
remove_item_name = input("Enter item to remove: ")
check_item_name = input("Enter item to check availability: ")

menu = add_item(initial_menu, add_item_name)
menu = remove_item(menu, remove_item_name)
availability = check_item(menu, check_item_name)

print("Updated menu:", menu)
print("Availability:", availability)