# TASK 9
#
# Having done some research on encapsulation, think about the benefits.
#
# Think of some examples and in your own words write down some benefits and trade-offs of using encapsulation in classes:
# It is userful when you don't want a value to be changed directly, instead you can write methods to change that value
# for example the age value in this file can be updated periodically with a method instead of running a function and modifiying it directly
# This ensures that the code stays in one place and is modular and extensible

# STRETCH TASK 9.1
#
# In the following  class, make the name property private
# Add a `get_name()` method to allow read-only access.


class Person:
    def __init__(self, name: str, age: int):
        self.__name = name
        self.__age = age

    def is_adult(self):
        return self.__age >= 18

    def get_name(self):
        return self.__name


imran = Person("Imran", 22)
print(imran.get)
print(imran.age)  # fails
print(imran.__age)  # fails
print(imran.is_adult())  # works and prints True

eliza = Person("Eliza", 12)
print(eliza.name)
print(eliza.age)  # fails
print(imran.__age)  # fails
print(eliza.is_adult())  # works and prints False
