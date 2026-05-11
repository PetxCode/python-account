# you have a balance of ₦20,000.
# you are to make a purchase of 5 items.

# 1, create a method that allow me to see the items you purchased.
# 2, create a method that showed me your statement of account.
# 3, create a method that shows your balance left.

# note you'd be using class to achieve it.
# name of the items and their prices

# 8137204472

class OpayAccountCompany:
    def __init__(self, name, ):
        self.name = name
        self.accBalance = 0

    def printDetail(self):
        print(f"This Account is owned by {self.name} which has a balance of ₦{self.accBalance}")
class SportCarCompany:
    def __init__(self,name, model, speed, color):
        self.name = name
        self. model = model
        self. speed = speed
        self. color = color

    def printDetail(self):
        print(f"this company is owned by {self.name}which is a lexus 350 of {self.model}and runs 100 kilo meters per hour of {self.speed} and its blue of {self.color} ")


class ShoppingEngagement:
    def __init__(self):
        self.balance = 20000
        self.items = []

    def purchase(self):
        try:
            print("You are about to make a Purchase of 5 items")
            numb = 0
            position = ["1st", "2nd", "3rd", "4th", "5th"]
            data = []
            while numb < 5 :
                print()
                print(f"Enter the {position[numb]} item's")
                nameItem = input("Enter the Item's name: ")      
                
                while True:
                    try:
                        costItem = float(input(f"Enter the cost of {nameItem}: ") ) 
                        break
                    except:
                        print("Please input the right value")
                
                item = {
                    "name": nameItem,
                    "cost": costItem
                }
                data.append(item)
                numb = numb + 1

            totalCost = sum(i["cost"] for i in data)
            if self.balance > totalCost:
                self.items.extend(data)
                self.balance -= totalCost
            else:
                print()
                print("You be thief")

        except ValueError as e:
           print("Error caught here!", e)
             

shopping = ShoppingEngagement()
shopping.purchase()