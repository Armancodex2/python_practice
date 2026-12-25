# Return True if a number is prime number return False


def is_prime(num):
    count = 0
    for i in range(1, num + 1):
        if num % 2 == 0:
            count += 1
    if count == 2:
        print("true")
    else:
        print("False")


print(is_prime(17))
