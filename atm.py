og_pin_number = 2234
current_balance = 20000000
transactions = []

def pin_check(number):
        if number == og_pin_number:
            return ("access granted")
        else:
            return("please enter the valid pin number")
   
    
while True:     
    pin_number = int(input("enter the pin number please:"))
    result = pin_check(pin_number)
    print(result)
    
    if result=="access granted":
        break


def langauges():
    return input("enter your langauge:")
langauge = langauges()


def balance_checking():
        return current_balance


print("your current balance is :",current_balance)
result = balance_checking()
    
def depositing_money(number):
    global current_balance
    if number<=0:
        return "please enter the valid amount"
    else:
        current_balance+=number
        transactions.append({
            "type":"deposit",
            "amount":number
            })
        return "deposit money"
    
 
deposit_money = int(input("enter the amount you want to deposit:"))
result = depositing_money(deposit_money)
print(result)
print("the updated balance is :",current_balance)
     
def withdrawing_money(number):
    global current_balance
    
    if number<=0:
        return "please enter the valid amount"
    elif number>current_balance:
        return "insufficent money"
    else:
        current_balance-=number
        
        transactions.append({
    "type":"withdraw",
    "amount":number
    })
    return "withdrwal successfully"
    
withdraw_money = int(input("enter the money you want to withdraw:"))

result = withdrawing_money(withdraw_money)
print(result)
print("remaining balance:",current_balance)

def transaction_history():
    if len(transactions)==0:
        print("no transaction abailable")
        return 
    print("\n---------transaction history---------")
    for index,transaction in enumerate(transactions,start=1):
        print(
            f"{index}.{transaction['type'].title()}:"
            f"rs.{transaction['amount']:,}"
            )
    print("-----------------------------------------")
    
def change_pin_number(): 
    global og_pin_number 
     
    old_pin = int(input("enter the current pin number:"))
    
    if old_pin!=og_pin_number:
        return "sorry sir incorrect current pin number"
    
    new_pin_number = int(input("enter the new pin number:"))
    
    if new_pin_number<1000 or new_pin_number>9999:
       return "pin must be 4 digits"
    og_pin_number = new_pin_number
    return "pin change successfully"


    
while True:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transaction History")
    print("5. Change PIN")
    print("6. Exit")

    option = int(input("Choose an option: "))

    if option == 1:
        print("Your balance:", current_balance)

    elif option == 2:
        amount = int(input("Enter deposit amount: "))
        print(depositing_money(amount))

    elif option == 3:
        amount = int(input("Enter withdrawal amount: "))
        print(withdrawing_money(amount))

    elif option == 4:
     transaction_history()

    elif option == 5:
     result = change_pin_number()
     print(result)

    elif option == 6:
        print("Thank you!")
        break
    else:
        print("please enter a valid option")

