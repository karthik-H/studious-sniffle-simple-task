# simple_crud.py

# In-memory "database"
items = []
next_id = 1


def create_item(name):
    global next_id
    if not isinstance(name, str) or name.strip() == '':
        raise Exception("Item name must be non-empty and not whitespace only")
    item = {"id": next_id, "name": name}
    items.append(item)
    next_id += 1
    return item


def read_items():
    return items


def update_item(item_id, new_name):
    for item in items:
        if item["id"] == item_id:
            item["name"] = new_name
            return item
    return None


def delete_item(item_id):
    global items
    items = [item for item in items if item["id"] != item_id]


# CLI menu
def menu():
    while True:
        print("\n--- Simple CRUD Menu ---")
        print("1. Create item")
        print("2. Read items")
        print("3. Update item")
        print("4. Delete item")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter name: ")
            item = create_item(name)
            print("Created:", item)

        elif choice == "2":
            print("Items:", read_items())

        elif choice == "3":
            try:
                item_id = int(input("Enter item id to update: "))
                new_name = input("Enter new name: ")
                updated = update_item(item_id, new_name)
                if updated:
                    print("Updated:", updated)
                else:
                    print("Item not found.")
            except ValueError:
                print("Invalid ID.")

        elif choice == "4":
            try:
                item_id = int(input("Enter item id to delete: "))
                delete_item(item_id)
                print("Deleted if existed.")
            except ValueError:
                print("Invalid ID.")

        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    menu()