# Assignment 1 : Design your own class
#Base class Smartphone

class Smartphone:
    def __init__(self, brand, model, storage, camera_quality):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.camera_quality = camera_quality

        def display_info(self):
            print(f"Brand: {self.brand}")
            print(f"Model: {self.model}")
            print(f"Storage: {self.storage}GB")
            print(f"Camera Quality: {self.camera_quality}MP")

        def make_call(self, number):
            print(f"Calling {number} with {self.brand} {self.model}...")

  #The smartphoneChild calass inherits from Smartphone and adds a new attribute battery_life
  #The display_info method is overridden to include battery life information, the new attribute, demonstrating inheritance and polymorphism.

        class SmartphoneChild(Smartphone):
            def __init__(self, brand, model, storage, camera_quality, battery_life):
                super().__init__(brand, model, storage, camera_quality)
                self.battery_life = battery_life

            def display_info(self):
                super().display_info()
                print(f"Battery Life: {self.battery_life} hours")

# Polymorphism Challenge!

class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Bicycle(Vehicle):
    def move(self):
        print("Pedaling 🚴")

# Demonstrate polymorphism
vehicles = [Car(), Plane(), Bicycle()]

for v in vehicles:
    v.move()


