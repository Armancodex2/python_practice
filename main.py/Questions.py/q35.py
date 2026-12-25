# write a function that ask a number from user and print if that number is odd or even.


def odd_even():
    num = int(input("Enter the number = "))
    if num % 2 == 0:
        print("even")
    else:
        print("Odd")


odd_even()
