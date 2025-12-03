# fruits = ['apple','orange','banana']
# #add fruits
# #fruits.append('berry')
# fruits.remove('apple') #remove
# print(len(fruits))

# def print_item(item_list):
#     print("item List")

#     for item in item_list:
#         print('-' + item)

# my_list = ["chai","biscuit","pav"]
# print_item(my_list)

# nums = []

# for i in range(5):
#     val = int(input("put your number: "))
#     nums.append(val)

# print("Total number: ",nums)

def even_odd_separation(number):
    even = []
    odd = []

    for num in number:
        if num % 2 == 0:
            even.append(num)
        else:
            odd.append(num)

    print("Even numbers:", even)
    print("Odd numbers:", odd)

nums = []

for i in range(5):
    val = int(input("put a number: "))
    nums.append(val)

even_odd_separation(nums)

def total_sum(numbers):
    total = 0
    for i in numbers:
        total += n
    print("total sum: ",total)

total_sum(nums)