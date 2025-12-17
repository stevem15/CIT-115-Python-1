import math

def getFloatInput(prompt):
    """Keeps asking until user enters a positive number (greater than 0)"""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("   Error: Please enter a number greater than zero.")
            else:
                return value
        except ValueError:
            print("   Error: That's not a valid number. Try again.")


def getGallonsOfPaint(f_sq_feet, f_feet_per_gallon):
    """Returns whole gallons needed - always round UP because you buy full cans"""
    gallons_needed = f_sq_feet / f_feet_per_gallon
    return math.ceil(gallons_needed)          # rounds up to next whole gallon


def getLaborHours(i_gallons, f_hours_per_gallon):
    """Total labor hours = gallons × hours needed per gallon"""
    return i_gallons * f_hours_per_gallon


def getPaintCost(i_gallons, f_price_per_gallon):
    """Cost of paint = gallons × price per gallon"""
    return i_gallons * f_price_per_gallon


def getLaborCost(f_total_hours, f_charge_per_hour):
    """Labor cost = total hours × hourly rate"""
    return f_total_hours * f_charge_per_hour


def getSalesTax(str_state):
    """Returns the correct tax rate based on state code (2-letter)"""
    str_state = str_state.strip().upper()
    if str_state == "CT" or str_state == "VT":
        return 0.06
    elif str_state == "MA":
        return 0.0625
    elif str_state == "ME":
        return 0.085
    elif str_state == "NH":
        return 0.0
    elif str_state == "RI":
        return 0.07
    else:
        return 0.0


def showCostEstimate(f_wall, f_paint_price, f_feet_gallon, f_labor_hours_gallon,
                    f_labor_charge, str_customer, str_state,
                    i_gallons, f_hours, f_paint_cost, f_labor_cost,
                    f_tax_rate, filename):
    """Prints everything nicely to screen AND to file"""
    
    f_subtotal = f_paint_cost + f_labor_cost
    f_tax_amount = f_subtotal * f_tax_rate
    f_total = f_subtotal + f_tax_amount

    # Build the output lines
    lines = ["Customer Last Name: " + str_customer,
        "Gallons of paint: " + str(i_gallons),
        f"Hours of labor: {f_hours:.1f}",
        f"Paint charges: ${f_paint_cost:,.2f}",
        f"Labor charges: ${f_labor_cost:,.2f}",
        f"Tax: {f_tax_rate*100:.1f}%",
        f"Total cost: ${f_total:,.2f}",
        "",
        f"File {filename} was created."]

    # Print to screen
    print()
    for line in lines:
        print(line)

    # Write exact same thing to file
    with open(filename, "w") as file:
        for line in lines:
            file.write(line + "\n")


# ============================= MAIN PROGRAM =============================
def main():
    print("Paint Job Estimator")
    print()

    # Get all five float inputs using the required function
    f_wall_area       = getFloatInput("Enter wall space in square feet: ")
    f_paint_price     = getFloatInput("Enter paint price per gallon: ")
    f_feet_per_gallon = getFloatInput("Enter feet per gallon: ")
    f_labor_per_gallon = getFloatInput("Enter labor hours per gallon: ")
    f_labor_rate      = getFloatInput("Enter labor charge per hour: ")

    str_state         = input("State job is in: ").strip()
    str_last_name     = input("Customer Last Name: ").strip()

    # used for filename

    # Calculations using the required separate functions
    i_gallons_needed = getGallonsOfPaint(f_wall_area, f_feet_per_gallon)
    f_total_hours    = getLaborHours(i_gallons_needed, f_labor_per_gallon)
    f_cost_of_paint  = getPaintCost(i_gallons_needed, f_paint_price)
    f_cost_of_labor  = getLaborCost(f_total_hours, f_labor_rate)
    f_tax_rate       = getSalesTax(str_state)

    # Create filename exactly as specified
    filename = str_last_name + "_PaintJobOutput.txt"

    # Show everything (screen + file)
    showCostEstimate(f_wall_area, f_paint_price, f_feet_per_gallon,
                     f_labor_per_gallon, f_labor_rate,
                     str_last_name, str_state,
                     i_gallons_needed, f_total_hours,
                     f_cost_of_paint, f_cost_of_labor,
                     f_tax_rate, filename)

# Run the program
main()