# Task 1: Student Admission Checker
# Ek Python program banao:
# Student ki age input lo.
# Student ke marks input lo.
# Agar age 18 ya us se zyada hai, toh marks check karo.
# Agar marks 50 ya us se zyada hain, print karo "Admission Approved".
# Agar marks 50 se kam hain, print karo "Admission Rejected".
# Agar age 18 se kam hai, print karo "Age Requirement Not Met".


# print("======= Student Admission Checker =======\n")

# std_age = int(input("Student Age : "))
# std_marks = int(input("Enter Your Marks : "))
# if std_marks >= 0 and std_marks <=100:
#     if std_age >=18:
        
#         if std_marks >= 50:
#             print("Admission Approved! ")
#         else:
#             print("Admission Rejected")
#     else:
#         print("Age Requirement Not Met")
# else:
#     print("Please Check Your marks")


# Ek Python program banao jo customer ko discount de.
# Requirements
# Customer ki age input lo.
# Shopping amount input lo.
# Agar age 18 ya us se zyada hai, toh shopping amount check karo.
# Agar shopping amount 5000 ya us se zyada hai, toh customer ko 20% discount do.
# Agar shopping amount 5000 se kam hai, toh 10% discount do.
# Agar age 18 se kam hai, toh print karo "Not Eligible".
# Example 1
# Age 22
# Shopping Amount 6000
# 20% Discount
# Final Price = 4800
# Example 2
# Age 16
# Shopping Amount 6000
# Not Eligible
customer_age = int(input("Enter Your age : "))
shopping_amount = float(input("Enter Shopping amount : "))

discount_morethen_5000 = (shopping_amount * 20)/100
total_amount_for_20percen_duscount = shopping_amount-discount_morethen_5000
discount_lessthen_5000 = (shopping_amount * 10)/100
total_amount_for_10percen_duscount = shopping_amount-discount_lessthen_5000


if customer_age >= 18:
    if shopping_amount >= 5000:
        print("You have 20 % Discount\n")
        print("20 % Discount For Your total Amount : ",discount_morethen_5000)
        print("Payable Amount : ",total_amount_for_20percen_duscount)
        
        customer_pay_for_20percen_duscount = float(input("Enter your Payable amount : "))
        remaining_payable_amount = total_amount_for_20percen_duscount - customer_pay_for_20percen_duscount
        return_amount = customer_pay_for_20percen_duscount - total_amount_for_20percen_duscount
        if customer_pay_for_20percen_duscount < total_amount_for_20percen_duscount:
            print("Remaining Payable Amount : ",remaining_payable_amount)
        elif customer_pay_for_20percen_duscount > total_amount_for_20percen_duscount:
            print("Return Amount : ",return_amount)
        else:
            print("Payment Completed")
    elif shopping_amount < 5000:
        print("You have 10 % Discount\n")
        print("10 % Discount For Your total Amount : ",discount_lessthen_5000)
        print("Payable Amount : ",total_amount_for_10percen_duscount)
        customer_pay_for_10percen_duscount = float(input("Enter your Payable amount : "))
        remaining_payable_amount1 = total_amount_for_10percen_duscount - customer_pay_for_10percen_duscount
        return_amount1 = customer_pay_for_10percen_duscount - total_amount_for_10percen_duscount
        if customer_pay_for_10percen_duscount < total_amount_for_10percen_duscount:
            print("Remaining Payable Amount : ",remaining_payable_amount1)
        elif customer_pay_for_10percen_duscount > total_amount_for_10percen_duscount:
            print("Return Amount : ",return_amount1)
        else:
            print("Payment Completed")
elif customer_age < 18:
    if shopping_amount > 0:
        print("Payable Amount : ",shopping_amount)
        customer_pay = float(input("Enter Your Payable Amount : "))
        remaining_payable_amount3 = shopping_amount - customer_pay
        return_amount3 = customer_pay - shopping_amount
        if customer_pay < shopping_amount:
            print("Remaining Payable Amount : ",remaining_payable_amount3)
        elif customer_pay > shopping_amount:
            print("Return Amount : ",return_amount3)
        else:
            print("Payment Completed")


