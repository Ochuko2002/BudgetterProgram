# Calculates my Budget and Saves Files


# Prompt that asks me if I recieved a new paycheck yes or no
    # If yes, it will ask me how much income I brought back home
        # It will start a new file to make accounting for the new paycheck
    # If no, It will skips to asking data to input and keeps inputting data into the current file
def promptPaycheck():
    print("\nPaycheck\n-----------------------------------")

    userInput = input("\nDid you recieve a new paycheck? (Y for yes, N for no): ")
    response = userInput.strip()

    if response == "Y" or response == "y":
        income = input("\nHow much money did you bring home in your paycheck: $")
        return income
    elif response == "N" or response == "n":
        return

# Prompts to ask me for the expenses I spent that day
def promptSpending():
    print("\nSpending\n-----------------------------------")
    
    loop = "exit"
    spending = 0

    while loop == "exit":
        userInput = input("\nWhat are we recording? An expense or misellenous?: ")
        response = userInput.strip()

        if response == "Expense" or response == "expense":
            category = input("\nWhat category is this expense: ")
            loop = "start"
        elif response == "misellenous" or response == "Misellenous":
            category = input("\nWhat would you categorize this as: ")
            loop = "start"
    
    # Store the category in a file

    while loop == "start":
        price = int(input("Enter price of purchase (type \"exit\" to exit this category): $"))
        
        try:
            spending += price
        except ValueError:
            string(price)


        if price == "exit":
            loop == "exit"

        # (continues to ask for price of purhcase until i type "1")

# Calculates how much money I spent in that Category and shows expenses and how much I have left in the budget
    # Budget is 50% Expenses 30% mischelleneous 20% Savings
    # Any left over money goes into Overall Savings account