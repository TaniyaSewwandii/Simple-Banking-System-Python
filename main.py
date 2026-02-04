Customer_Name = "Taniya Sewwandi"
Balance = 0.00
Account_No = "123456"
History = []

while True:
    print("\n-- ABC Bank Menu--")
    print("1.Deposit")
    print("2.Withdrawal")
    print("3.Check Balance")
    print("4. View History")
    print("5.Exit")

    choice = input("Select option (1-5):")

    if choice == "1":
        amount = float(input("Enter amount to deposit :"))
        Balance = Balance + amount
        History.append(f"Deposited:LKR{amount}")
        print("Deposit Is Successful!")
        
    elif choice == "2":
        Withdrawal_amount = float(input("Enter amount to Withdrawal :"))
        if Balance >= Withdrawal_amount:
            Balance = Balance - Withdrawal_amount
            History.append(f"Withdrawn:LKR{Withdrawal_amount}")
            print("Withdrawal Is Successful!")
            
        else:
            print ("Insufficient Balance")

    elif choice == "3":
        print ("Your Current Balance is:",Balance)

    elif choice == "4":
        print("\n--Transaction History--")
        if not History:
            print("No Transaction Yet.")
        else:
            for item in History:
                print(item)

    elif choice == "5":
        print("Thank you for using ABC Bank!")
        break
    else:
        print("Invalid choice. Try again.")
        



