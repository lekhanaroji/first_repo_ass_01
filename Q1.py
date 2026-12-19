
# Q1: Username Validation System

username = input("Enter username: ")

# Remove spaces from beginning and end
username = username.strip()

# Check username conditions
if username == "":
    print("Invalid username: Username cannot be empty")

elif len(username) < 5:
    print("Invalid username: Minimum 5 characters required")

elif username.lower() == "admin":
    print("Invalid username: Admin is not allowed")

else:
    print("Valid username")
