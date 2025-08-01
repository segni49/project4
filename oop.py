# Base class
class Hero:
    def __init__(self, name, power_level):
        self.name = name
        self._power_level = power_level  # Encapsulated (protected)

    def display_info(self):
        print(f"{self.name} has a power level of {self._power_level}.")

    def boost_power(self, amount):
        self._power_level += amount
        print(f"{self.name}'s power level increased to {self._power_level}.")

# Subclass
class FlyingHero(Hero):
    def __init__(self, name, power_level, flight_speed):
        super().__init__(name, power_level)
        self.flight_speed = flight_speed

    def display_info(self):
        super().display_info()
        print(f"{self.name} flies at {self.flight_speed} km/h.")

    def fly(self):
        print(f"{self.name} is soaring through the sky! 🦅")
        

flashwing = FlyingHero("Flashwing", 85, 300)
flashwing.display_info()
flashwing.fly()
flashwing.boost_power(15)        