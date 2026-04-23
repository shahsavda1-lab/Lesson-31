from abc import ABC, abstractmethod 
class Animal(ABC):
    def move(self):
        pass

class Human(Animal):
    def move(self):
        print('I can walk and run')

class Snake(Animal):
    def move(self):
        print('I can crawl')
        
class Dog(Animal):
    def move(self):
        print('I can bark')

class Lion(Animal):
    def move(self):
        print('I can roar')

a=Human()
a.move()

b=Snake()
b.move()

c=Dog()
c.move()

d=Lion()
d.move()
