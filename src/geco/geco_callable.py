from abc import ABC, abstractmethod
from environment import Environment
import time
from Return import Return

class GecoCallable(ABC):
    @abstractmethod
    def arity(self):
        pass

    @abstractmethod
    def call(self, interpreter, arguments):
        pass

class Clock(GecoCallable):
    def arity(self): #type: ignore
        return 0

    def call(self, interpreter, arguments): #type: ignore
        return time.time()

    def __str__(self) -> str:
        return "<fn nativa>"

class GecoFunction(GecoCallable):
    def __init__(self, declaration, closure):
        self.closure = closure
        self.declaration = declaration

    def arity(self): #type: ignore
        return len(self.declaration.params)

    def call(self, interpreter, arguments): #type: ignore
        environment = Environment(self.closure)
        for i in range(len(self.declaration.params)):
            environment.define(self.declaration.params[i].lexeme, arguments[i])
        try:
            interpreter.executeBlock(self.declaration.body, environment)
        except Return as returnValue:
            return returnValue.value

    def __str__(self) -> str:
        return f"<fn {self.declaration.name.lexeme}>"