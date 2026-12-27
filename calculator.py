
while True:  
    num1 = int(input("Enter a number : "))
    num2 = int(input("Enter a number : "))    
    menu = input('''
    
        1. Addition 
    
        2. Substraction
    
        3. Multiplication
    
        4. Division
    
        5. Power of 
    
        6. Modulus
    
        7. exit
    
        ''')
    
    if menu == "1":   
        add = num1 + num2
        print(f"The result of addition is {add}")
    elif menu == "2":
        sub = num1 - num2
        print(f"The result of substraction is {sub}")
    elif menu == "3":
        mul = num1 * num2
        print(f"The result of multiplication is {mul}")
    elif menu =="4":
        div = num1 % num2
        print(f"The result of division is {div}")
    elif menu == "5":
        pow = num1 ** num2
        print(f"The power of {num1} is {num2} is {pow}")
    elif menu =="6":
        mod = num1 % num2
        print(f"The modulus of {num1} and {num2} is {mod}")
    elif menu =="7":
        break











