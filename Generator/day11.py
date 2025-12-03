# def get_number():
#     yield 1
#     yield 2
#     yield 3
 
# gen = get_number()
# print(next(gen))
# print(next(gen))

#Loop with Generator

# def count(n):
#     for i in range(1,n + 1):
#         yield 1

# for num in count(5):
#     print("Number",num)

#Generator Expression

# gen = (x*x for x in range(5))
# for num in gen:
#     print("Square",num)

def infinite_loop(start=1):
    while True:
        yield start
        start += 1

gen = infinite_loop()
for i in range(1000):
 print(next(gen))


print("Prashik" * 20)