## Discount Calculator Program

This program gives a customer a discount based on two things:

Customer's age (must be 18 or above)

Shopping amount (₹5000 or above → 20% discount, below → 10% discount)

If the age is below 18, the customer is "Not Eligible" and gets no discount.

The program is organized into 6 small steps. Below is what each step does (without showing the code).

# Step 1: Take the Age
First, the program asks the user to enter their age. The age is converted into a whole number (integer), because age is never a decimal (like 22, 18, 16).

# Step 2: Validate the Age
The program checks whether the age is valid or not:

If age is 0 or negative → invalid (age cannot be negative).

If age is more than 100 → invalid (not realistic).

If the age is invalid, the program prints an error message and stops (does not continue).

If the age is valid, the program moves on to the next step.

Why this step? So the program doesn't crash or give wrong results for bad input (like -5 or 200).

# Step 3: Take the Shopping Amount
The program now asks the user to enter their shopping amount. The amount is converted into a decimal number (float), because money can have decimals (like 4999.50).

# Step 4: Validate the Shopping Amount
The program checks whether the amount is valid or not:

If the amount is 0 or negative → invalid.

If the amount is positive → valid, continue.

If invalid, an error message is printed and the program stops.

# Step 5: Give Discount Based on Age
This is the main part of the program. There are two big cases:

# Case A: Age 18 or Above (Eligible)
The customer is eligible for a discount. Now the shopping amount is checked:

If the amount is 5000 or more:

A 20% discount is given.

Discount amount = 20% of the shopping amount.

Payable amount = shopping amount − discount.

# Example: 
Amount 6000 → discount 1200 → payable 4800.

If the amount is less than 5000:

A 10% discount is given.

Discount amount = 10% of the shopping amount.

Payable amount = shopping amount − discount.

# Example: 
Amount 3000 → discount 300 → payable 2700.

In both cases, the program prints the discount amount and the payable amount.

# Case B: Age Below 18 (Not Eligible)
The customer is not eligible for a discount:

The program prints "Not Eligible".

No discount is given.

The customer must pay the full shopping amount.

# Step 6: Process the Payment
Now the customer is asked to pay. The program asks the user how much they are paying.

Then the program compares the payment with the payable amount. There are four possible situations:

Situation	Meaning	What the program does
Payment is 0 or negative	Invalid payment	Prints an error message
Payment is less	Customer paid too little	Prints the remaining amount still owed
Payment is more	Customer paid too much	Prints the return amount (change to give back)
Payment is equal	Exact payment	Prints "Payment Completed"
This payment check happens in both cases (eligible and not-eligible), because payment is always needed.

## Program Flow (How It Runs)
Start

Enter age

Is age valid? → No → Error → End

Yes → Enter shopping amount

Is amount valid? → No → Error → End

Yes → Is age 18 or above?

Yes → Is amount 5000 or above?

Yes → 20% discount

No → 10% discount

No → "Not Eligible" (no discount)

Print payable amount

Take payment from customer

Compare payment (less / more / equal)

Print remaining / return / completed

End

# Example 1: Age 22, Amount 6000
Age 22 is valid ✅

Amount 6000 is valid ✅

Age 22 ≥ 18 → eligible ✅

Amount 6000 ≥ 5000 → 20% discount

Discount = 1200, Payable = 4800

Customer pays 4800 → "Payment Completed"

# Example 2: Age 16, Amount 6000
Age 16 is valid ✅

Amount 6000 is valid ✅

Age 16 < 18 → "Not Eligible"

No discount, Payable = 6000

Customer pays → payment is checked

# Example 3: Age 25, Amount 3000
Age 25 is valid ✅

Amount 3000 is valid ✅

Age 25 ≥ 18 → eligible ✅

Amount 3000 < 5000 → 10% discount

Discount = 300, Payable = 2700

Customer pays 2000 → "Remaining Payable Amount : 700"