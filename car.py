from abc import abstractmethod, ABC


import utils.transport
import utils.session
class Serviceable(ABC):
    @abstractmethod
    def needs_service(self):
        pass
class Car(Serviceable):
    def __init__(self, engine, battery):
        self.engine = engine
        self.battery = battery

    def needs_service(self):
        return self.engine.needs_service() or self.battery.needs_service()
    
    