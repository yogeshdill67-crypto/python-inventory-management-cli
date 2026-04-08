import csv
import os

FILENAME = 'inventory.csv'

def load_data():
    """Module: Load existing data from CSV into the program."""
    inventory = {}
    if os.path.exists(FILENAME):
        with open(FILENAME, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                inventory[row['Name']] = {
                    "quantity": int(row['Quantity']),
                    "price": float(row['Price'])
                }
    return inventory

def save_data(inventory):
    """Module: Save the current inventory state back to the CSV file."""
    with open(FILENAME, mode='w', newline='') as file:
        fieldnames = ['Name', 'Quantity', 'Price']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for name, details in inventory.items():
            writer.writerow({
                'Name': name, 
                'Quantity': details['quantity'], 
                'Price': details['price']
            })

def add_item_module(inventory):
    """Module: Handle the addition of new items with validation."""
    name = input("Enter item name: ").strip()
    if name in inventory:
        print(f"Error: '{name}' already exists.")
    else:
        try:
            qty = int(input(f"Enter quantity for {name}: "))
            price = float(input(f"Enter price for {name}: "))
            inventory[name] = {"quantity": qty, "price": price}
            save_data(inventory)
            print(f"Success: '{name}' added.")
        except ValueError:
            print("Invalid input! Please enter numbers only.")

def manage_items_module(inventory):
    """Module: Display items and allow the user to Update or Delete."""
    if not inventory:
        print("\nInventory is empty.")
        return

    print("\n--- Current Inventory List ---")
    items = list(inventory.keys())
    for i, name in enumerate(items, 1):
        print(f"{i}. {name} | Qty: {inventory[name]['quantity']} | Price: ${inventory[name]['price']:.2f}")

    try:
        sel = int(input("\nSelect Item # to Manage (or 0 to go back): "))
        if sel == 0: return
        
        selected_name = items[sel-1]
        print(f"\n1. Update Quantity/Price\n2. Delete '{selected_name}'\n3. Back")
        action = input("Action: ")

        if action == '1':
            inventory[selected_name]['quantity'] = int(input("New Quantity: "))
            inventory[selected_name]['price'] = float(input("New Price: "))
            save_data(inventory)
            print("Update saved.")
        elif action == '2':
            confirm = input(f"Delete {selected_name}? (y/n): ")
            if confirm.lower() == 'y':
                inventory.pop(selected_name)
                save_data(inventory)
                print("Item deleted.")
    except (ValueError, IndexError):
        print("Invalid selection.")

def main():
    """Main Controller: Runs the menu-driven loop."""
    inventory = load_data()
    while True:
        print("\n--- INVENTORY SYSTEM ---")
        print("1. Add Item\n2. Manage Items (Update/Delete)\n3. Exit")
        choice = input("Choice: ")

        if choice == '1':
            add_item_module(inventory)
        elif choice == '2':
            manage_items_module(inventory)
        elif choice == '3':
            print("Data saved to CSV. Goodbye!")
            break
        else:
            print("Invalid selection.")

if __name__ == "__main__":
    main()