"""
write a function call discount_price that takes original_price and discount_percent as parameters
and prints the final price after dicount.
"""


def discount_price(original_price, discount_percent):
    final_price = original_price - (original_price * discount_percent / 100)
    print("Final Price =", final_price)


discount_price(5000, 20)
