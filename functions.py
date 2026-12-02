# Calculates my Budget and Saves Files


# Prompt that asks me if I recieved a new paycheck yes or no
    # If yes, it will ask me how much income I brought back home
        # It will start a new file to make accounting for the new paycheck
    # If no, It will skips to asking data to input and keeps inputting data into the current file
def promptPaycheck():
    print("\nPaycheck\n-----------------------------------")

    userInput = input("\nDid you recieve a new paycheck? (Yes or No): ")
    response = userInput.strip().lower()

    if response == "yes":
        income = input("How much money did you bring home in your paycheck: $")
        return income
    elif response == "n":
        return

# Prompts to ask me for the expenses I spent that day
def promptSpending():
    print("\n\nSpending\n-----------------------------------")
    
    loop = "exit"
    spending = 0
    account = {}
    quantity = 0

    while loop == "exit":
        userInput = input("What are we recording? An expense or misellenous? (type \"done\" to calculate): ")
        response = userInput.strip().lower()

        if response == "expense":
            sector = "expense"
            category = input("What category is this expense: ")
            loop = "start"
        elif response == "misellenous":
            sector = "misellenous"
            category = input("What would you categorize this as: ")
            loop = "start"
        elif response == "done":
            return sector, category, spending, quantity

        while loop == "start":
            price = (input("Enter price of purchase (type \"exit\" to exit this category): $"))
            quantity += 1

            if price.strip().lower() == "exit":
                account = {category, spending}
                loop = price
            else:
                price = int(price)
                spending += price




        # (continues to ask for price of purhcase until i type "1")

# Calculates how much money I spent in that Category and shows expenses and how much I have left in the budget
    # Budget is 50% Expenses 30% mischelleneous 20% Savings
    # Any left over money goes into Overall Savings account