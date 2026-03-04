transactions = []

while True:
    print("\n1. Add Transaction")
    print("2. Show Transactions")
    print("3. Show Balance")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter description: ")
        amount = float(input("Enter amount (+ income / - expense): "))
        transactions.append((name, amount))

    elif choice == "2":
        print("\nTransactions:")
        for t in transactions:
            print(t[0], ":", t[1])

    elif choice == "3":
        balance = sum([t[1] for t in transactions])
        print("Current Balance:", balance)

    elif choice == "4":
        break