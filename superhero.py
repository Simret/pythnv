# Base class
class Superhero:
    def __init__(self, name, power, strength_level):
        self.name = name
        self.power = power
        self.strength_level = strength_level

    def introduce(self):
        print(f"I am {self.name}, and my power is {self.power}!")

    def fight_crime(self):
        print(f"{self.name} is fighting crime with {self.power}!")

# Subclass
class FlyingHero(Superhero):
    def __init__(self, name, power, strength_level, flight_speed):
        super().__init__(name, power, strength_level)
        self.flight_speed = flight_speed

    def fly(self):
        print(f"{self.name} is flying at {self.flight_speed} km/h!")

    # Polymorphism example (method override)
    def fight_crime(self):
        print(f"{self.name} swoops from the sky to fight crime with {self.power}!")

# Another subclass
class TechHero(Superhero):
    def __init__(self, name, power, strength_level, gadget):
        super().__init__(name, power, strength_level)
        self.gadget = gadget

    def use_gadget(self):
        print(f"{self.name} uses their {self.gadget} in battle!")

# Example usage
hero1 = FlyingHero("SkyBlade", "Flight", 85, 300)
hero2 = TechHero("Gadgeteer", "Intellect", 70, "Laser Watch")

hero1.introduce()
hero1.fly()
hero1.fight_crime()

hero2.introduce()
hero2.use_gadget()
hero2.fight_crime()
