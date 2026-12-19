
# Q3: Online Shopping Discount Eligibility

# Accept order amount and membership status
order_amount = float(input("Enter order amount: ₹"))
membership = input("Are you a member? (yes/no): ")

# Convert membership input to lowercase
membership = membership.strip().lower()

# Validate membership
if membership != "yes" and membership != "no":
    print("Invalid membership status")

# Validate order amount
elif order_amount < 0 or order_amount > 100000:
    print("Invalid order amount")

else:
    # Determine discount percentage
    if order_amount >= 5000:
        discount_percentage = 15

    elif membership == "yes" and order_amount >= 2000:
        discount_percentage = 10

    else:
        discount_percentage = 0

    # Calculate discount and final amount
    discount_amount = order_amount * discount_percentage / 100
    final_amount = order_amount - discount_amount

    # Display the bill
    print("\n----- Shopping Bill -----")
    print("Original Amount: ₹", order_amount)
    print("Discount Percentage:", discount_percentage, "%")
    print("Discount Amount: ₹", discount_amount)
    print("Final Payable Amount: ₹", final_amount)
