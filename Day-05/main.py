# Loan Eligibility Checker

print("===== WELCOME TO THE BANK =====")

# Input
age = int(input("Enter your age: "))
salary = float(input("Enter your monthly salary: "))
loan = float(input("Enter loan amount you need: "))

# Age validation
if age <= 0 or age > 100:
    print("Invalid age! Must be between 1 and 100.")

# Salary validation
elif salary <= 0 or salary > 1000000:
    print("Invalid salary! Must be between 1 and 10,00,000.")

# Age restriction
elif age < 18:
    print("Not Eligible! You must be at least 18 years old.")

elif age > 60:
    print("Not Eligible! Loan not available above age 60.")

# Salary requirement
elif salary < 30000:
    print("Loan Rejected! Minimum salary required is 30,000.")

# Loan amount validation
elif loan <= 0 or loan > 500000:
    print("Invalid loan amount! Must be between 1 and 5,00,000.")

# Loan limit check (10x salary)
elif loan > salary * 10:
    print("Loan Rejected! Maximum allowed:", salary * 10)

# All checks passed -> Approve
else:
    interest = loan * 0.10
    total = loan + interest
    installment = total / 12
    print("\n✅ Loan Approved!")
    print("Loan Amount      :", loan)
    print("Interest (10%)   :", interest)
    print("Total Payable    :", total)
    print("Monthly Installment:", round(installment, 2))

print("\n===== THANK YOU =====")