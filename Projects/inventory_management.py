
# ==================================================
# INVENTORY MANAGEMENT SYSTEM
# Python Lists - Practical Project
# ==================================================


# STEP 1: INVENTORY INITIALIZATION

inventory = [
    ["Laptop", 5, 120000],
    ["Mouse", 15, 1500],
    ["Keyboard", 8, 3500]
]


def find_product_index(product_name):
    """
    Search for a product by name.
    Return its index if found, otherwise return -1.
    Laptop, laptop, LAPTOP 
    """

    for index, product in enumerate(inventory):

        if product[0].lower() == product_name.lower():
            return index

    return -1


# STEP 2: ADD PRODUCT

def add_product():

    print("\n--- ADD PRODUCT ---")

    name = input("Enter product name: ").strip()

    # Validate product name
    if not name:
        print("Error: Product name cannot be empty.")
        return

    # Check for duplicate products
    if find_product_index(name) != -1:
        print("Error: Product already exists.")
        return

    # Get and validate quantity and price
    try:
        quantity = int(input("Enter quantity: "))

        if quantity < 0:
            print("Error: Quantity cannot be negative.")
            return

        price = float(input("Enter price per unit: "))

        if price < 0:
            print("Error: Price cannot be negative.")
            return

    except ValueError:
        print("Error: Please enter valid numeric values.")
        return

    # Add product to inventory
    inventory.append([name, quantity, price])

    print(f"\n{name} has been added successfully!")


# STEP 3: DISPLAY INVENTORY

def display_inventory():

    print("\n--- INVENTORY ---")

    if not inventory:
        print("Inventory is empty.")
        return

    print("-" * 85)

    print(
        f"{'Product':<18}"
        f"{'Quantity':<12}"
        f"{'Unit Price':<16}"
        f"{'Stock Value':<16}"
        f"{'Status':<15}"
    )

    print("-" * 85)

    for product in inventory:

        name = product[0]
        quantity = product[1]
        price = product[2]

        stock_value = quantity * price

        # Determine stock status
        if quantity == 0:
            status = "Out of Stock"

        elif quantity <= 5:
            status = "Low Stock"

        else:
            status = "In Stock"

        print(
            f"{name:<18}"
            f"{quantity:<12}"
            f"{price:<16.2f}"
            f"{stock_value:<16.2f}"
            f"{status:<15}"
        )

    print("-" * 85)


# STEP 4: SEARCH PRODUCT

def search_product():

    print("\n--- SEARCH PRODUCT ---")

    name = input("Enter product name to search: ").strip()

    if not name:
        print("Error: Product name cannot be empty.")
        return

    index = find_product_index(name)

    if index == -1:
        print("Product not found.")
        return

    product = inventory[index]

    print("\nProduct Found!")
    print("-" * 35)

    print(f"Product Name: {product[0]}")
    print(f"Available Quantity: {product[1]}")
    print(f"Unit Price: {product[2]:,.2f}")

    stock_value = product[1] * product[2]

    print(f"Total Stock Value: {stock_value:,.2f}")

    if product[1] == 0:
        print("Status: Out of Stock")

    elif product[1] <= 5:
        print("Status: Low Stock")

    else:
        print("Status: In Stock")

    print("-" * 35)


# STEP 5: UPDATE STOCK

def update_stock():

    print("\n--- UPDATE STOCK ---")

    name = input("Enter product name: ").strip()

    if not name:
        print("Error: Product name cannot be empty.")
        return

    index = find_product_index(name)

    if index == -1:
        print("Product not found.")
        return

    product = inventory[index]

    print(f"\nProduct: {product[0]}")
    print(f"Current Stock: {product[1]}")

    print("\n1. Add Stock")
    print("2. Remove Stock")

    choice = input("Select an option: ").strip()

    if choice not in ("1", "2"):
        print("Invalid option.")
        return

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Error: Quantity must be greater than zero.")
            return

    except ValueError:
        print("Error: Please enter a valid whole number.")
        return

    if choice == "1":

        product[1] += quantity

        print("\nStock increased successfully!")

    else:

        if quantity > product[1]:
            print("Error: Insufficient stock.")
            return

        product[1] -= quantity

        print("\nStock decreased successfully!")

    print(f"Updated Stock: {product[1]}")


# STEP 6: REMOVE PRODUCT

def remove_product():

    print("\n--- REMOVE PRODUCT ---")

    name = input("Enter product name to remove: ").strip()

    if not name:
        print("Error: Product name cannot be empty.")
        return

    index = find_product_index(name)

    if index == -1:
        print("Product not found.")
        return

    removed_product = inventory.pop(index)

    print(
        f"\n{removed_product[0]} "
        "has been removed successfully!"
    )


# STEP 7: LOW STOCK REPORT

def show_low_stock():

    print("\n--- LOW STOCK REPORT ---")

    try:
        threshold_input = input(
            "Enter low stock threshold (default 5): "
        ).strip()

        if threshold_input:
            threshold = int(threshold_input)
        else:
            threshold = 5

        if threshold < 0:
            print("Error: Threshold cannot be negative.")
            return

    except ValueError:
        print("Error: Please enter a valid whole number.")
        return

    found = False

    print(
        f"\nProducts with stock at or below {threshold}:"
    )

    for product in inventory:

        if product[1] <= threshold:

            print(
                f"{product[0]} - "
                f"Available Quantity: {product[1]}"
            )

            found = True

    if not found:
        print("No low-stock products found.")


# STEP 8: CALCULATE INVENTORY VALUE

def calculate_inventory_value():

    print("\n--- INVENTORY VALUE ---")

    if not inventory:
        print("Inventory is empty.")
        return

    total_value = 0

    for product in inventory:

        quantity = product[1]
        price = product[2]

        total_value += quantity * price

    print(
        f"\nTotal Inventory Value: "
        f"{total_value:,.2f}"
    )


# STEP 9: MAIN MENU AND APPLICATION LOOP

def main():

    while True:

        print("\n" + "=" * 45)
        print("       INVENTORY MANAGEMENT SYSTEM")
        print("=" * 45)

        print("1. Add Product")
        print("2. Display Inventory")
        print("3. Search Product")
        print("4. Update Stock")
        print("5. Remove Product")
        print("6. Show Low Stock Products")
        print("7. Calculate Inventory Value")
        print("8. Exit")

        print("=" * 45)

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            add_product()

        elif choice == "2":

            display_inventory()

        elif choice == "3":

            search_product()

        elif choice == "4":

            update_stock()

        elif choice == "5":

            remove_product()

        elif choice == "6":

            show_low_stock()

        elif choice == "7":

            calculate_inventory_value()

        elif choice == "8":

            print("\nThank you for using Inventory Management System!")
            print("Goodbye!")

            break

        else:

            print("\nInvalid choice. Please select 1 to 8.")


# STEP 10: APPLICATION EXECUTION

if __name__ == "__main__":
    main()
