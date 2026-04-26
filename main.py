# def count_down(n):
#     while n > 0:
#         yield n
#         n -= 1

# results = count_down(10)
# print(results)
##################################################


# def count_up(n):
#     i = 0
#     while i < n + 1:
#         yield i
#         i += 1

# results = count_up(10)
# for i in results:
#     print(i)

##################################################

# def count_up(a, b):
#     if a > b:
#         a, b = b, a
#     while a < b+1 :
#         yield a
#         a += 1

# results = count_up(5, 10)
# for i in results:
#     print(i)

#############################################


# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# sqaress_of_numbers = (x**2 for x in numbers if x % 2 == 0)

# for square in sqaress_of_numbers:
#     print(square)

#############################################

# def count_up(a, b):
#     if a > b:
#             raise ValueError("a should not be greater than b")
#     while a < b+1 :
#         yield a
#         a += 1

# results = count_up(5, 10)
# for i in results:
#     print(i)


# Завдання: Створіть генеративний вираз, що виробляє послідовність парних чисел до 1000.

# result = (x for x in range(1, 1001) if x%2 == 0)


# print(next(result))
# print(next(result))



def number_generator():
    i = 0
    while True:
          
        yield i
        i += 1
        print(i)

number_generator()