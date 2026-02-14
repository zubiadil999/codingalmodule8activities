# Creating tuple of product prices
prices = ()

# Taking 6 prices from user
for i in range(6):
    price = int(input("Enter product price: "))
    prices = prices + (price,)

while True:
    print("\n--- MENU ---")
    print("1. Display All Prices")
    print("2. Show First and Last Price")
    print("3. Count Occurrence of a Price")
    print("4. Show Maximum and Minimum Price")
    print("5. Add New Price (Convert to List)")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Prices Tuple:", prices)

    elif choice == 2:
        print("First Price:", prices[0])
        print("Last Price:", prices[-1])

    elif choice == 3:
        p = int(input("Enter price to count: "))
        print("Count:", prices.count(p))

    elif choice == 4:
        print("Maximum Price:", max(prices))
        print("Minimum Price:", min(prices))

    elif choice == 5:
        new_price = int(input("Enter new price to add: "))
        price_list = list(prices)
        price_list.append(new_price)
        prices = tuple(price_list)
        print("Updated Tuple:", prices)

    elif choice == 6:
        print("Exiting Program...")
        break

    else:
        print("Invalid choice!")
