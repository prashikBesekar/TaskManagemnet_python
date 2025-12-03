# def greet(name):
#     print("Jay Bhim", name, "bhau!")

# greet("Raju")
# greet("Munna")


# def print_table(num):
#     for i in range(1,11):
#         print(num,"x",i,"=",num * i)

# print_table(5)        

# def add(a,b):
#     return a + b

# total = add(20,5)
# print("total paise: ",total)

# def even_odd_checker(number):
#   if number % 2 == 0 :
#     print("even number",number)
#   else:
#     print("odd number",number)

# even_odd_checker(2)
# even_odd_checker(3)
# even_odd_checker(4)
# even_odd_checker(6)
# even_odd_checker(5)

# def area_of_redius(redius):
#     return 3.14 * redius * redius

# area  = area_of_redius(2)
# print("are of value : ",area)

# def max_of_two(a,b):
#     if a  > b:
#         return a
#     else:
#         return b
    
# big = max_of_two(10,20)
# print("big number",big)   

# loop
# def even_table(num):
#         if num % 2 == 0:
#             print("print even table")
#             for i in range(1,11):
#                 print(num,"x",i,"=",num * i)
#             else:
#                 print("odd num ")

# even_table(5)
# even_table(2)

# def atm_machine(pin_attempt):
#     correct_pin = "1234"

#     for attempt in range(pin_attempt):
#         user_input = input("Enter your PIN ")
#         if user_input == correct_pin :
#             print("Access granted")
#             return
#         else:
#             print("PIN is not correct")

           
#             print("you are cross your limit")


# atm_machine(3)

# def even_num_count(number):

#     if number % 2 == 0 :
#         print("even num number",number)
#     else:

#         print("not even number")


# even_num_count(2)
# even_num_count(3)

# def gread_checker(marks):
    
#     total = 100
#     percentage = (marks / total) * 100
    
#     if percentage >= 90:
#         print("A+ pass")
#     elif percentage >= 70:
#         print("B+ pass")

#     else:
#         print("bhai fail as always")

# gread_checker(85)

# def odd_num(num):
#     if num % 2 != 0:
#         print("odd number",num)
#     else:
#         print("even number")

# odd_num(3)
# odd_num(2)

# def calculator(a, b, operation):
#     if operation == 'add':
#         return a + b
#     elif operation == 'sub':
#         return a - b
#     elif operation == 'mul':
#         return a * b
#     elif operation == 'div':
#         if b != 0:
#             return a / b
#         else:
#             return "Bhai zero se divide nahi hota!"
#     else:
#         return "Galat operation bhai!"

# # 👇 Function calls:
# num = int(input("pahela number : "))
# num1 = int(input("second number: "))
# op = input("Operation choose kar (add / sub / mul / div): ")

# result = calculator(num,num1,op)
# print('Result : ',result)

# def calculator(a, b, operation):
#     if operation == 'add':
#         return a + b
#     elif operation == 'sub':
#         return a - b
#     elif operation == 'mul':
#         return a * b
#     elif operation == 'div':
#         if b != 0:
#             return a / b
#         else:
#             return "Zero se divide nahi hota bhai!"
#     elif operation == 'mod':
#         return a % b
#     else:
#         return "Galat operation bhai!"

# while True:
#     print("\n📋 Chhota Calculator Menu:")
#     print("1. Add")
#     print("2. Subtract")
#     print("3. Multiply")
#     print("4. Divide")
#     print("5. Modulus")
#     print("6. Exit")

#     choice = input("Bhai kya karna hai? (1-6): ")

#     if choice == '6':
#         print("Calculator band ho gaya bhai. Milte hain break ke baad! 👋")
#         break

#     num1 = int(input("Pehla number daal: "))
#     num2 = int(input("Doosra number daal: "))

#     if choice == '1':
#         print("Result:", calculator(num1, num2, 'add'))
#     elif choice == '2':
#         print("Result:", calculator(num1, num2, 'sub'))
#     elif choice == '3':
#         print("Result:", calculator(num1, num2, 'mul'))
#     elif choice == '4':
#         print("Result:", calculator(num1, num2, 'div'))
#     elif choice == '5':
#         print("Result:", calculator(num1, num2, 'mod'))
#     else:
#         print("Galat choice bhai, sahi se number daal! 🤦‍♂️")


# def is_prime(number):
#     if number <= 1:
#         return False
#     for i in range(2,number):
#         if number % i == 0:
#             return False
#         return True
    
    
# num = int(input("put the any prime number: "))

# if is_prime(num):
#     print(num, "==> this is prime number! ")
# else:
#     print(num, "==> this is not  prime number! ")

# print("1 to 100 prime number")

# for i in range(1,101):
#     if is_prime(i):
#         print(i,end="")


# row = int(input("print star number: "))

# for i in range(1,row + 1):
#     print("*" * i)

# row = int(input("print star number: "))

# for i in range(1,row + 1):
#     print(" " * (row - i) + "*" * i)

# row = int(input("print star number: "))

# for i in range(1,row + 1):
#     print(" " * (row - i) + "* " * i)

# row = int(input("print number: "))

# for i in range(1,row + 1):
#     for j in range(1 ,i + 1):
#         print(j,end= "")
#     print()

# row = int(input("print star number: "))

# for i in range(row,0,-1):
#     print("*" * i)

#diamonds shapes
# def pattern(row):
#     for i in range(1, row + 1):
#         print(" " * (row - i) + "* " * i)

#     for i in range(row - 1,0,-1):
#         print(" " * (row - i) + "* " * i)

# pattern(10)

# def factorial(n):
#     result = 1
#     for i in range(1,n + 1):
#         result *=i
#     return result

# num = int(input("which factorial do you want: "))
# print("factorial of",num ,"is",factorial(num))


#recursive
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

num = int(input("Enter number bhai: "))
print("Factorial is:", factorial(num))