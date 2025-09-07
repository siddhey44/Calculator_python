cal=["1. Addition ","2. Subtraction ","3. Multiplication","4. Division ","5. Modulus ","6. Power ","7. Exit "]
for calculater in cal :
    print(calculater)

select = int(input("Enter your choice :"))
match select :
    case 1 :
        num1 = int(input("Enter the first number :"))
        num2 = int(input("Enter the secand number :"))
        print(f"{num1}+ {num2} = {num1+num2}")

    case 2 :
        num1 = int(input("Enter the first number :"))
        num2 = int(input("Enter the secand nnumber :"))
        if num1 > num2 :
            print(f"{num1} - {num2} = {num1 - num2}")

        else :
            print(f"{num2} -{num1} = {num2 - num1}")

    case 3 :
        num1 = int(input("Enter the Dividend  :"))
        num2 = int(input("Enter the Divisor :"))

        print(f"{num1}/{num2} = {num1 / num2}")

    case 4 :
        num1 = int(input("Enter the first number :"))
        num2 = int(input("Enter the secand nnumber :"))

        print(f"{num1}*{num2} = {num1 * num2}")

    case 5 :
        num1 = int(input("Enter the first number :"))
        num2 = int(input("Enter the secand nnumber :"))
        print(f"{num1}%{num2} = {num1 % num2}")

    case 6 :
        num1 = int(input("Enter the first number :"))
        num2 = int(input("Enter the secand nnumber :"))
        print(f"{num1} ^ {num2} = {num1 ** num2 }")

    case 7 :
        print("Thank you for Visit")

    



