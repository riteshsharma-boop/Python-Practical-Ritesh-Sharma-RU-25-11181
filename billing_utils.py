# Name: <Your Name>
# Roll Number: <Your Roll Number>
# Unit: 2
# Question Number: 2.1 (Helper Module) - billing_utils.py

import math

def calculate_discount(subtotal):
    if subtotal >= 5000:
        return subtotal * 0.15
    elif subtotal >= 2000:
        return subtotal * 0.10
    elif subtotal >= 1000:
        return subtotal * 0.05
    return 0.0

def calculate_gst(amount, rate=0.18):
    return round(amount * rate, 2)

def final_payable(subtotal, discount, gst):
    return math.ceil(subtotal - discount + gst)
