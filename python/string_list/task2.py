
# 📘 Question

# Write a Python program to validate a PAN (Permanent Account Number).
# The program should:

# Ask the user to enter a PAN Card number.

# Convert the input to uppercase to handle case-insensitive input.

# Check whether the PAN number follows the format AAAAA1234A, where:

# The first 5 characters must be alphabets.

# The next 4 characters must be digits.

# The last 1 character must be an alphabet.

# Display “Valid PAN Card Number” if all conditions are satisfied; otherwise, display “Invalid PAN Card Number”.


pan = input("Enter the PAN Card number: ").upper()

if (
    len(pan) == 10 and
    pan[0:5].isalpha() and
    pan[5:9].isdigit() and
    pan[-1].isalpha()
):
    print("Valid PAN Card Number.")
else:
    print("Invalid PAN Card Number.")


