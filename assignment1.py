
# Assignment 1: Design Your Own Class


# Base class (Parent)
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self.is_on = False

    def power_on(self):
        if not self.is_on:
            self.is_on = True
            print(f"{self.brand} {self.model} is now ON.")
        else:
            print(f"{self.brand} {self.model} is already ON.")

    def power_off(self):
        if self.is_on:
            self.is_on = False
            print(f"{self.brand} {self.model} is shutting down.")
        else:
            print(f"{self.brand} {self.model} is already OFF.")

    def info(self):
        print(f"Device: {self.brand} {self.model} — {'On' if self.is_on else 'Off'}")


# Child class (Inheritance + Encapsulation)
class Smartphone(Device):
    def __init__(self, brand, model, storage_gb, owner):
        super().__init__(brand, model)    # call parent constructor
        self.storage_gb = storage_gb
        self.owner = owner
        self.apps = []
        self.__battery = 100   # private attribute (encapsulation)

    def get_battery(self):
        return self.__battery

    def charge(self, amount):
        self.__battery = min(100, self.__battery + amount)
        print(f"{self.brand} {self.model} charged to {self.__battery}%.")

    def __use_battery(self, amount):
        self.__battery = max(0, self.__battery - amount)
        if self.__battery == 0:
            print(f"{self.brand} {self.model}'s battery is dead. Powering off...")
            self.power_off()

    def install_app(self, app_name, size_gb=1):
        if size_gb > self.storage_gb:
            print(f"Not enough storage to install {app_name}.")
            return
        self.apps.append(app_name)
        self.storage_gb -= size_gb
        print(f"Installed {app_name}. Remaining storage: {self.storage_gb} GB.")
        self.__use_battery(5)

    def info(self):
        super().info()
        print(f"Owner: {self.owner}, Battery: {self.__battery}%, Storage: {self.storage_gb}GB, Apps: {', '.join(self.apps) or 'None'}")


# Subclass of Smartphone (Inheritance + Polymorphism)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage_gb, owner, cooling_system="Standard"):
        super().__init__(brand, model, storage_gb, owner)
        self.cooling_system = cooling_system

    def install_app(self, app_name, size_gb=3):
        print(f"Installing heavy game {app_name} with extra cooling...")
        super().install_app(app_name, size_gb)
        self.charge(-10)  # simulate heavy battery drain

    def info(self):
        super().info()
        print(f"Cooling System: {self.cooling_system}")


# Example usage
if __name__ == "__main__":
    phone1 = Smartphone("Apple", "iPhone 16", 256, "Nomize")
    phone1.power_on()
    phone1.install_app("WhatsApp", 2)
    phone1.info()

    print("------")

    gaming = GamingPhone("ASUS", "ROG Phone 6", 128, "John", "Vapor Chamber")
    gaming.power_on()
    gaming.install_app("Call of Duty", 5)
    gaming.info()
