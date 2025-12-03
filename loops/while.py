# count = 1
# while count <= 5:
#     print("Chai pe lo! ☕", count)
#     count += 1

# while True :
#     chai = input("chai chayhi hai (yes/no): ")
#     if chai == "no":
#        print("thik hai bhai fir kabhi")
#        break
#     print("le bhai chai pe")


# for i in range(1,6):
#     if i ==3 :
#         print("chai khatam ho gay bhai (skip)")
#         continue
#     print("chai cup no .",i )

# while True:
#     print("\n Chai wala menu")
#     print("1 . chai - 10")
#     print("2. biscuit - 5")
#     print ("3 . Exit")

#     choice = input("ky longe bhai (1/2/3): ")
#     if choice == "1":
#         print("le bhai garam chai 10 rupees")
#     elif choice == "2":
#         print("le parle- G 5 rupee")
#     elif choice == "3":
#         print("Next time ana ")
#         break
#     else :
#         print("O bhai menu mese kuch select kar")


# while True:
#     pin = input("Enter your PIN : ")

#     if pin == "1234":
#         print("Access is granted")
#         break 
#     else :
#         print("deny the Access")

import random

secret_number = random.randint(1, 10)

while True:
    guess = int(input("Bhai ek number guess kar (1 se 10 ke beech): "))

    if guess == secret_number:
        print("🎉 Bhai wah! Sahi pakde hain! Number tha:", secret_number)
        break
    else:
        print("❌ Galat hai bhai! Dobara try kar...")