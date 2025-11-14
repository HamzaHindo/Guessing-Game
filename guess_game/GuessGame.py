import random2
from .utils import getRangeInput, getIntInput
class GuessGame:
    def __init__(self, __minValue=1, __maxValue=10, __max_attemps=5) -> None:
        self.__number = -1
        self.__minValue = __minValue
        self.__maxValue = __maxValue
        self.__attemps = []
        self.__max_attemps = __max_attemps
        self.__state = ""
    def generateRandomNumber(self) -> None:
        self.__number = random2.randint(self.__minValue, self.__maxValue)
    def getNumber(self) -> int:
        return self.__number
    def exit(self) -> None:
        sys.exit("We want only brave people! See you soon")
    def getMaxValue(self) -> int:
        return self.__maxValue
    def setMaxValue(self, value) -> int:
        self.__maxValue = value
    def getMinValue(self) -> int:
        return self.__minValue
    def setMinValue(self, value) -> int:
        self.__minValue = value
    def attemp(self) -> str:
        if len(self.getAttemps()) >= self.getMaxAttemps():
            self.__state = "lost"
            return "You are out of attemps"
        else:
            number = getIntInput("\nYour Guess")

        self.__attemps.append(number)
        if number >= self.__minValue and number <= self.__maxValue:
            if number == self.__number:
                self.__state = "won"
                return f"\n{"*" * 20}\nYou Won!\n{"*" * 20}"
            elif number > self.__number:
                return "Hint: I Think it is lower"
            elif number < self.__number:
                return "Hint: I Think it is Higher"
        elif number > self.__maxValue:
            return f"Hint: Lower than {self.__maxValue}"
        elif number < self.__minValue:
            return f"Hint: Higher than {self.__minValue}"
    def getAttemps(self) -> [int]:
        return self.__attemps
    def getMaxAttemps(self) -> int:
        return self.__max_attemps
    def getState(self):
        return self.__state