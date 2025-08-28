
# Activity 2: Polymorphism Challenge


class Vehicle:
    def __init__(self, name):
        self.name = name

    def move(self):
        print(f"{self.name} is moving...")


class Car(Vehicle):
    def move(self):
        print(f"{self.name} is driving 🚗")


class Plane(Vehicle):
    def move(self):
        print(f"{self.name} is flying ✈️")


class Boat(Vehicle):
    def move(self):
        print(f"{self.name} is sailing ⛵")


# Example usage
if __name__ == "__main__":
    vehicles = [Car("Toyota"), Plane("Boeing 737"), Boat("Sea Breeze")]

    for v in vehicles:
        v.move()   # Polymorphism in action
