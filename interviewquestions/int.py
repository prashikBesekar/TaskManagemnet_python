# #prim number
# n = 7
# def findPrime(n):
#     if n <= 1:
#         return False
    
#     for i in range(2, int(n**0.5) + 1):
#         if n % i == 0:
#             return False
#     return True

# print(findPrime(n))

# fibonacci
# def finbonacci(n):
#     if n <= 0:
#         return []
    
#     if n == 1:
#         return [0]
    
#     fib = [0,1]

#     for i in range(2,n):
#         fib.append(fib[-1] + fib[-2])

#     return fib
# print(finbonacci(7))


# Factorial of a number n means:

# 👉 Multiply all numbers from n down to 1

# n = 5
# def factorial(n):
#     result  = 1

#     for i in range(1, n+ 1):
#         result = result * i

#     return result

# print(factorial(n))


#Write a Python function to find the largest word in a sentence.

# def maxSetence(sentenc):
#     word = sentenc.split()

#     return max(word,key = len)

# print(maxSetence("I am learning python programming"))

#Write a Python function to check if two lists have any common elements.

# list1 = [1, 2, 3, 4]
# list2 = [5, 4, 6]

# def commonNum(list1, list2):
#     for elem in list1:
#         if elem in list2:
#             return True
#     return False

# print(commonNum(list1, list2))

#Write a Python function to count words in a sentence.

# def countWord(words):
#     word = words.split()
#     return len(word)

# print(countWord("I love learning Python"))



# Write a Python function to find the sum of all numbers in a list.
# nums = [10, 20, 30,60] 

# def sumOf(nums):
#     total = 0 

#     for i in nums:
#         total += i

#     return total

# print(sumOf(nums))