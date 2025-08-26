class Duck:
    def quack(self):
        print("Quack!")


class Person:
    def quack(self):
        print("I can quack too!")


class Dog:
    def bark(self):
        print("Woof!")


def make_it_quack(thing):
    try:
        thing.quack()
    except AttributeError:
        print(f"{thing.__class__.__name__} is not a duck!")


donald = Duck()
john = Person()
dog = Dog()

make_it_quack(donald)
make_it_quack(john)
make_it_quack(dog)