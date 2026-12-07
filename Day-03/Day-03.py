# Student Admission Checker

# Input student's age
age = int(input("Enter student's age: "))

# Input student's marks
marks = float(input("Enter student's marks (0-100): "))

# Validate marks range
if marks < 0 or marks > 100:
    print("Invalid marks! Marks must be between 0 and 100.")
else:
    # Check admission criteria
    if age >= 18:
        if marks >= 50:
            print("Admission Approved")
        else:
            print("Admission Rejected")
    else:
        print("Age Requirement Not Met")