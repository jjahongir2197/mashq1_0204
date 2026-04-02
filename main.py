class Transport:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed

    def move(self):
        print(f"{self.name} harakatlanmoqda {self.speed} km/h tezlikda.")

    def stop(self):
        print(f"{self.name} to'xtadi.")


class Car(Transport):
    def __init__(self, name, speed, fuel):
        super().__init__(name, speed)
        self.fuel = fuel

    def refuel(self, amount):
        self.fuel += amount
        print(f"{self.name} yoqilg'i to'ldirildi: {self.fuel}")

    def move(self):
        print(f"Mashina {self.name} yurmoqda 🚗")


class Bike(Transport):
    def move(self):
        print(f"Velosiped {self.name} yurmoqda 🚴")


def run_transport():
    car = Car("Nexia", 120, 20)
    bike = Bike("BMX", 40)

    car.move()
    car.refuel(10)
    car.stop()

    bike.move()
    bike.stop()


run_transport()
