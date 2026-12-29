from dataclasses import dataclass


@dataclass(frozen=True)
class Animal:
    name: str
    species: str


@dataclass(frozen=True)
class Person:
    name: str
    age: int


@dataclass(frozen=True)
class FamilyTree:
    parent: Person
    members: list


pet = Animal(name="Gromit", species="Dog")
fatma = Person(name="Fatma", age=4)
aisha = Person(name="Aisha", age=6)
imran = Person(name="Imran", age=30)

family = FamilyTree(parent=imran, members=[fatma, aisha, pet])


def print_family_tree(family: FamilyTree):
    print(family.parent.name)
    for child in family.members:
        print(f"{child.name} ({child.age} years old)")


print_family_tree(family)

# TASK 11
# There is a bug in this code. Can you spot it?
# class Animal doesnt have age in it's properties
# Run your code through mypy. Does mypy spot it?
# No errors were reported by mypy
# Offer an explanation for what is happening.
# the compiler is saying that Animal has no attribute age. To fix this animal can inherit the properties of child or just add age to it's properties
