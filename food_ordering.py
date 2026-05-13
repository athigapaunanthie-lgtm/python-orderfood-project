# Food Ordering System

def display_menu():
    print("=" * 30)
    print("   WELCOME TO OUR RESTAURANT")
    print("=" * 30)
    print("1. Burger  - Rs. 500")
    print("2. Pizza   - Rs. 1000")
    print("3. Juice   - Rs. 300")
    print("4. Pasta   - Rs. 700")
    print("=" * 30)

def get_price(choice):
    if choice == "1" or choice == "burger":
        return 500, "Burger"
    elif choice == "2" or choice == "pizza":
        return 1000, "Pizza"
    elif choice == "3" or choice == "juice":
        return 300, "Juice"
    elif choice == "4" or choice == "pasta":
        return 700, "Pasta"
    else:
        return None, None

def main():
    display_menu()
    choice = input("Enter your choice: ").strip().lower()
    price, item_name = get_price(choice)
    if price is None:
        print("Invalid choice!")
        return
    quantity = int(input(f"How many {item_name}s? "))
    total = price * quantity
    print("=" * 30)
    print(f"Item: {item_name}")
    print(f"Total: Rs. {total}")
    print("Thank you!")

main()
