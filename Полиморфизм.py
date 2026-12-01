class Dog:
    def speak(self):
        return "Гав!"

class Cat:
    def speak(self):
        return "Мяу!"

animals = [Dog(), Cat()]

for animal in animals:
    print(animal.speak())