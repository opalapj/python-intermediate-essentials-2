class Pet:
    def __init__(self, name):
        self.name = name


class Dog(Pet):
    def speak(self):
        print(f"{self.name} says whoof!")


class Cat(Pet):
    def speak(self):
        print(f"{self.name} says mhoew!")


if __name__ == "__main__":
    dog = Dog("Roxana")
    dog.speak()
    Dog.speak(dog)  # Call dog.speak() is exactly equivalent to Dog.speak(dog).
    Cat.speak(dog)  # It works as well, but dog says mhoew.
