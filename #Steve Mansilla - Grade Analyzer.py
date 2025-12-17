#Grade Analyzer


f_average = 0.0 ##ran the code and realized that this was f- instead of f_

#Input

str_name = input("Name of person that we are calculating the grades for: ")

test_score1 = int(input("Test 1: "))
test_score2 = int(input("Test 2: "))
test_score3 = int(input("Test 3: "))
test_score4 = int(input("Test 4: "))

#Validating scores
 
if test_score1 < 0 or test_score2 < 0 or test_score3 < 0 or test_score4 < 0:
    print("Test scores must be greater than 0.")
    exit()
##I knew that or statement would come in handy

#dropping lowest grade?

dlg_answer = input("Do you wish to Drop the Lowest Grade Y or N?")

if dlg_answer not in ['Y', 'y', 'N', 'n']:
    print('Enter Y or N to Drop the Lowest Grade')
    exit()
##I allowed lowercase
#average based on drop lowest grade choice

if dlg_answer == 'Y' or 'y':
    # Find lowest score without using min() or lists
        if test_score1 <= test_score2 and test_score1 <= test_score3 and test_score1 <= test_score4:
            f_average = (test_score2 + test_score3 + test_score4) / 3.0
        elif test_score2 <= test_score1 and test_score2 <= test_score3 and test_score2 <= test_score4:
            f_average = (test_score1 + test_score3 + test_score4) / 3.0
        elif test_score3 <= test_score1 and test_score3 <= test_score2 and test_score3 <= test_score4:
            f_average = (test_score1 + test_score2 + test_score4) / 3.0
        else:
            f_average = (test_score1 + test_score2 + test_score3) / 3.0
        # Average all four scores
else:
   f_average = (test_score1 + test_score2 + test_score3 + test_score4) / 4.0


# Determining letter grade

str_grade = ""
if f_average >= 97.0:
 str_grade = "A+"
elif f_average >= 94.0:
  str_grade = "A"
elif f_average >= 90.0:
  str_grade = "A-"
elif f_average >= 87.0:
  str_grade = "B+"
elif f_average >= 84.0:
    str_grade = "B"
elif f_average >= 80.0:
  str_grade = "B-"
elif f_average >= 77.0:
   str_grade = "C+"
elif f_average >= 74.0:
  str_grade = "C"
elif f_average >= 70.0:
  str_grade = "C-"
elif f_average >= 67.0:
  str_grade = "D+"
elif f_average >= 64.0:
  str_grade = "D"
elif f_average >= 60.0:
  str_grade = "D-"
else:
 str_grade = "F"
##elif is so useful but repetetive

# Output results formatted to 1 decimal place
print(f"{str_name}'s Average: {f_average:.1f}, Letter Grade: {str_grade}")
##shortest output I could of done