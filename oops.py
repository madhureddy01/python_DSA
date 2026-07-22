# Encapsulation
# access modifiers
# class A:
#     def __init__(self,name,age,gender):#constructor
#         self.__name=name#private variable can be accessed inside of same class which defines with__
#         self._age=age#protected variable can be accessed inside of the class and its child class which defines with _
#         self.gender=gender#public variable can be accessed inside of same class and outside of all classes which defines with no prefix
# def display(self):
#     print(self.__name)
#     print(self._age)
#     print(self.gender)
# a1=A("madhurima",20,"female")
# a2=A("lucky",21,"male")
# print(a1.display())

# abstraction
# from abc import ABC,abstractmethod
# class BankAccount(ABC):
#     def __init__(self,balance):
#         self.__balance=balance
#     def deposit(self,amount):
#         self.__balance+=amount
#     def withdraw(self,amount):
#         self.__balance-=amount
#     def getBalance(self):
#         return self.__balance
#     @abstractmethod
#     def interestcalc(self):
#         pass
# class SavingAccount(BankAccount):
#     def interestcalc(self):
#         return self.__balance*0.05

#Inheritence
#polymorphism
class Animal:
    print("Animal Sound")
class Dog(Animal):
    def sound(self):
        print("woof")
class Cat("Animal"):
    def sound(self):
        print("Meow")
    
    