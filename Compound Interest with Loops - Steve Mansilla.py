# Used Hungarian notation like we learned in class.

def get_number(prompt, can_be_zero=False, can_be_negative=False):
    # This little helper keeps asking until we get a good number
    while True:
        try:
            num = float(input(prompt))
            if num < 0 and not can_be_negative:
                print("   Whoops! Can't use negative numbers here.")
            elif num == 0 and not can_be_zero:
                print("   Gotta be greater than zero, try again.")
            else:
                return num
        except ValueError:
            print("   Hmm, that doesn't look like a number. Let's try again.")

def print_money(amount):
    # Makes money look pretty with $ and commas
    return "${:,.2f}".format(amount)

# === Main Program Starts Here ===
print("Steve\'s Compound Interest.py")

# Getting all the inputs with validation
f_deposit = get_number("What is the Original Deposit (positive value): ")
f_rate = get_number("What is the Interest Rate (positive value): ")
i_months = int(get_number("What is the Number of Months (positive value): "))
f_goal = get_number("What is the Goal Amount (can enter 0 but not negative): ", 
                    can_be_zero=True)

# Turn the yearly rate into a monthly decimal
f_monthly_rate = (f_rate / 100) / 12

# === First Part: Show balance for each month up to the limit ===
print()  # just a blank line to separate sections
f_balance = f_deposit

for i in range(1, i_months + 1):
    # Calculate interest for this month
    f_interest = f_balance * f_monthly_rate
    f_balance += f_interest
    # Show the month and current balance
    print(f"Month: {i} Account Balance is: {print_money(f_balance)}")

# === Second Part: Figure out how many months to hit the goal ===
if f_goal > 0 and f_balance < f_goal:
    # Start fresh for the prediction
    f_temp_balance = f_deposit
    i_months_needed = 0
    
    # Keep going until we hit or pass the goal
    while f_temp_balance < f_goal:
        f_interest = f_temp_balance * f_monthly_rate
        f_temp_balance += f_interest
        i_months_needed += 1
    
    print(">>>")
    print(f"It will take: {i_months_needed:,} months to reach the goal of {print_money(f_goal)}")
    
else:
    # Goal was already met or not set
    print(">>>")
    if f_goal == 0:
        print("No goal was set, so we're done here!")
    else:
        print(f"Goal of {print_money(f_goal)} already met or exceeded in {i_months} months.")
    