class Car:
    def __init__(self, brand):
        self.brand = brand

    def drive(self):
        print(f"Ahmad's {self.brand} broke down ")

class Mechanic:
    def __init__(self, name):
        self.name = name

    def call(self):

        print(f"{self.name}: Ok Ill come in one hour.")

class Human:
    def __init__(self, name, car, mechanic):
        self.name = name
        self.car = car
        self.mechanic = mechanic

    def go_somewhere(self):
        print(f"{self.name} is going to work")
        self.car.drive()
        print(f"{self.name} is calling mecanic...")
        print(f"{self.name}: My car broke down. I need a mechanic.")
        self.mechanic.call()

my_car = Car("Opel Astra")
mechanic = Mechanic("Rasim")
person = Human("Ahmad", my_car, mechanic)
person.go_somewhere()