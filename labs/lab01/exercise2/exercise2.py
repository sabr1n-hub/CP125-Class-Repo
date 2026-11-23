# Lab 01 Exercise 2: Camping Logistics
import math
def calculate_tent_cost(participants,tent_capacity,tent_price):
    tent_needed=math.ceil(participants/tent_capacity)
    tent_cost= tent_needed*tent_price
    return tent_cost
print(calculate_tent_cost(12,4,100))
print(calculate_tent_cost(13,4,100))