def half(value):
    return value / 2

def double(value):
    return value * 2

def second(value):
    return value[1]

# TASK 1:
# 1. Predict what you think will happen with each of the following functions
# 2. Then, test it, and explain in your own words what is actually happening and why
# (feel free to comment out lines if you think they cause errors or crashes while testing)

print(half(22))
# Prediction:
# I think this will return 11
# What actually happens and why:
# It did return 11

#print(half("22"))
# Prediction:
# I think this will split the line into two? Or it might throw an error
# What actually happens and why:
# This threw an error because you can't use the operand / on int and str

print(double(22))
# Prediction:
# This will return 44
# What actually happens and why:
# This returned 44

print(double("22"))
# Prediction:
# This will return 2222 because it's the same string twice
# What actually happens and why:
# This returned 2222 because it joins two strings 22 and 22

# print(second(22))
# Prediction:
# this wil error
# What actually happens and why:
# int is a single item so it can't try to access the second element from it


# print(second(0x16))
# Prediction:
# also throw an error
# What actually happens and why:
# a binary number is a single item so it can't try to access the second element from it

print(second("22"))
# Prediction:
# this will return the second 2
# What actually happens and why:
# Returns 2 because you can retrieve elements from string like in lists
