"""
write a function called absolute_value that takes a number and return
the smallest without using any build in function.

"""

# def absolute_value(num):
#     if num < 0:
#         return -num
#     return num


# print(absolute_value(-5))
# print(absolute_value(7))


def absolute_value(n):
    if n < 0:
        return -n
    else:
        return n


print(absolute_value(5))
print(absolute_value(-6))
