day_of_week = input("Enter the day of week: ").lower() # Convert lower case
print(day_of_week)


if day_of_week == "sunday" or day_of_week == "saturday":
    print("I will learn LIVE DevOps")
else:
    print("I will practicve DevOps")


num1 = int(input("Enter First number: ")) #str-> int Typecasting
num2 = int(input("Enter Second number: "))


choice = input("Enter the Operation: (Options +,-,*,/,%) ")

if choice == "+":
    sum_of_num = num1 + num2
    print("addition: ",sum_of_num)
elif choice == "-":
    diff_of_num = num1 - num2
    print("substraction: ",diff_of_num)
elif choice == "*":
    prod_of_num = num1 * num2
    print("multiplication: ",prod_of_num)
elif choice == "/":
    div_of_num = num1 / num2
    print("Division: ",div_of_num)
elif choice == "%":
    rem_of_num = num1 % num2
    print("remainder: ",rem_of_num)
else:
    print("Invalid choice")
