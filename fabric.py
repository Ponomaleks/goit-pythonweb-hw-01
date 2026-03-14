from abc import ABC, abstractmethod
import logging


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


class Vehicle(ABC):
    @abstractmethod
    def start_engine(self) -> None: ...


class Car(Vehicle):
    def __init__(self, make: str, model: str) -> None:
        self.make = make
        self.model = model

    def start_engine(self) -> None:
        logging.info(f"{self.make} {self.model}: Двигун запущено")


class Motorcycle(Vehicle):
    def __init__(self, make: str, model: str) -> None:
        self.make = make
        self.model = model

    def start_engine(self) -> None:
        logging.info(f"{self.make} {self.model}: Мотор заведено")


class VehicleFactory(ABC):
    @abstractmethod
    def create_car(self, make: str, model: str) -> Vehicle: ...

    @abstractmethod
    def create_motorcycle(self, make: str, model: str) -> Vehicle: ...


class USVehicleFactory(VehicleFactory):
    def create_car(self, make: str, model: str) -> Vehicle:
        return Car(f"{make} (US Spec)", model)

    def create_motorcycle(self, make: str, model: str) -> Vehicle:
        return Motorcycle(f"{make} (US Spec)", model)


class EUVehicleFactory(VehicleFactory):
    def create_car(self, make: str, model: str) -> Vehicle:
        return Car(f"{make} (EU Spec)", model)

    def create_motorcycle(self, make: str, model: str) -> Vehicle:
        return Motorcycle(f"{make} (EU Spec)", model)


# Використання
us_factory = USVehicleFactory()
eu_factory = EUVehicleFactory()

us_car = us_factory.create_car("Ford Mustang", "2021")
us_car.start_engine()
us_motorcycle = us_factory.create_motorcycle("Harley-Davidson", "2021")
us_motorcycle.start_engine()

eu_car = eu_factory.create_car("Volkswagen Golf", "2021")
eu_car.start_engine()
eu_motorcycle = eu_factory.create_motorcycle("BMW R1200", "2021")
eu_motorcycle.start_engine()
