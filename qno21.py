# ATM Simulation

is_valid = True          # Assume card is valid
balance = 50000          # Initial balance
correct_pin = 123        # Correct PIN

# Step 1: Check card validity
if is_valid:
    print("Card Accepted!")
    
    # Step 2: PIN verification
    pin = int(input("Enter your PIN: "))
    
    if pin == correct_pin:
        while True:
            print("\n===== ATM MENU =====")
            print("1. Withdraw")
            print("2. Check Balance")
            print("3. Exit")
            
            choice = int(input("Enter your choice: "))
            
            # Withdraw option
            if choice == 1:
                amount = int(input("Enter amount to withdraw: "))
                
                if amount <= balance:
                    balance -= amount
                    print("Please collect your cash.")
                    print("Remaining Balance:", balance)
                else:
                    print("Insufficient Balance!")
            
            # Check balance option
            elif choice == 2:
                print("Your Account Balance:", balance)
            
            # Exit option
            elif choice == 3:
                print("Thank you for using our ATM!")
                break
            
            else:
                print("Invalid choice! Please try again.")
                
    else:
        print("Incorrect PIN! Try again.")
else:
    print("Invalid card! Please contact bank.")