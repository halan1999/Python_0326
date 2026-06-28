# Bài 1: Xây dựng hệ thống Element
from abc import ABC, abstractmethod

class BaseElement(ABC):
    def __init__(self, locator):
        self.__locator = locator
    def get_locator(self):
        return self.__locator
    @abstractmethod
    def click(self):
        pass

class Button(BaseElement):
    def click(self):
        print(f"Clicking on a button with locator {self.get_locator()}")

class Checkbox(BaseElement):
    def click(self):
        print(f"Toggling a checkbox with locator {self.get_locator()}")
    def is_selected(self):
        print("Checking selection status...")


elements = [Button("#btnLogin"), Checkbox("#Remember")]

for element in elements:
    element.click()
    
Checkbox_1 = Checkbox("#Remember")
Checkbox_1.is_selected()