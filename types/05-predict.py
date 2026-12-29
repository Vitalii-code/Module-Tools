imran = {
    "name": "Imran",
    "age": 22,
    "preferred_operating_system": "Ubuntu",
}

eliza = {
    "name": "Eliza",
    "age": 34,
    "preferred_operating_system": "Arch Linux",
}


print(imran["name"])
print(imran["address"])

# TASK 5:
# This code contains some untyped objects.
# Try checking it with mypy before running the code and predict what you think will happen when you run the code.
#
# Prediction:
# Mypy said there's no issues in this file
# I think it will print an error because imran doesn't have an address field
# Can you explain what actualy happens?
# It said there is no key called address which I expected to happen
