# Simple user login system using nested if-else

# Step 1: Take username and password as input
username = input("Enter your username: ")
password = input("Enter your password: ")

# Step 2: Check username first
if username == "admin":
    # Step 3: Now check password inside nested if
    if password == "12345":
        print("Login successful! Welcome, admin.")
    else:
        print("Incorrect password.")
else:
    print("Username not found.")
