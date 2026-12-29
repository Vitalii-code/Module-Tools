from datetime import date


class Person:
    def __init__(self, name: str, age: date, preferred_car_brand: str):
        self.name = name
        self.age = age
        self.preferred_car_brand = preferred_car_brand

    def is_adult(self) -> bool:
        today = date.today()
        born = self.age

        years = (
            today.year - born.year - ((today.month, today.day) < (born.month, born.day))
        )
        return years >= 18


def drivers_license_check(person: Person):
    if person.is_adult():
        return "Valid drivers license"

    return "This person is underage!"


imran = Person("Imran", date(year=2004, month=1, day=1), "Mercedes")
print(drivers_license_check(imran))  # should return 'Valid drivers license'

# TASK 8:
#
# Add an `is_adult` method into the class, and make sure your code gives the expected output.
#
# Change the `Person` class to take a date of birth using
# the standard library's `datetime.date` class
# https://docs.python.org/3/library/datetime.html#datetime.date))
# and store the `date of birth` instead of `age`.
#
# Try to run your code now and observe how this change breaks your code.
# What kind of error do you get? Is it helpful in identifying where your next change needs to be?
# This doesnt break the code but mypy flags it as bad types
# Now update only the `is_adult` method to fix the error and check everything works correctly.
