from abc import ABC, abstractmethod 

class Art(ABC):
    def print(self,x):
        print('Passed value: ', x)
    
    @abstractmethod
    def task(self):
        print('We are art task')

class Science(Art):
    def task(self):
        print('We are inside science task')

obj=Science()
obj.task()
obj.print(100)
