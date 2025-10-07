operation = input("What operation would you like to perform? (sum, subtraction, multiplication, division): ")

if operation != "sum" and operation != "subtraction" and operation != "multiplication" and operation != "division":
    print("Invalid operation")
    exit()


num_1 = float(input("Enter first number: "))
num_2 = float(input("Enter second number: "))



if operation == "sum":
    result = num_1 + num_2
elif operation == "subtraction":
    result = num_1 - num_2
elif operation == "multiplication":
    result = num_1 * num_2
elif operation == "division":
    result = num_1/num_2

print("Your result is", result)
