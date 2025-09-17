from abc import ABC, abstractmethod
class Abst(ABC):
    @abstractmethod
    def info(self):
        pass

class normal(Abst):
    def info(self):
        print("It's a normal class in which i have inheret the abstract class.")
        print("Abstract class cannot be initiated.")

obj = normal()
obj.info()