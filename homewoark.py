def prime_generator():
    num = 2  # перше просте число
    while True:
        is_prime = True
        
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        
        if is_prime:
            yield num
        
        num += 1


gen = prime_generator()

for _ in range(10):
    print(next(gen))


######################################

import itertools
digits = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
passwords = itertools.product(digits, repeat=4)
pass_list = list(passwords)
print(pass_list)