from datetime import datetime

class Shopping:
    def __init__(self):
        self.balance = 1000
        self.items = []

    def purchase(self):
        try:
            position = ["1st", "2nd", "3rd", "4th", "last"]
            data = []
            numb = 2
            for i in range(numb):
                print()
                print(f"Please enter the {position[i]}")
                value = str(input("Enter item name: "))

                while True:
                    try:
                        valueCost = int(input(f"Enter {value} cost: ").replace(",", ""))
                        break
                    except ValueError as e:
                        print(f"{e}") 
                x = str(datetime.now().strftime("%A, %B %d %Y, %I:%M:%S %p"))
                item = {
                    "item": value,
                    "cost": valueCost,
                    "time": f"{x}"
                }
                data.append(item)
            

            totalCost = sum(i["cost"] for i in data)
            print()
            if self.balance >= totalCost:
                
                self.balance -= totalCost
                self.items.extend(data)

            else:
                print("Ineffiencient Balance")
           
        except ValueError as e:
            print(f"{e}")

    def viewStatement(self):
        try:
            print()
            num = 0
            for i in self.items:
                num += 1
                print(f"S/N:{num} At {i["time"]} you bought {i["item"]} for ₦{i["cost"]}")
                print()
            total = sum(i['cost'] for i in self.items)
            print(f"Total spent is {total}")
        except ValueError as e:
            print("Error")

    def currentBalance(self):
        try:
            print()
            
            total = sum(i['cost'] for i in self.items)
            print(f"current balance will be {self.balance}")
        except ValueError as e:
            print("Error")


p = Shopping()
p.purchase()
p.viewStatement()
p.currentBalance()

# x = str(datetime.now().strftime("%d-%m-%Y %I:%M %p"))
# xx = str(datetime.now().strftime("%A, %B %d %Y, %I:%M:%S %p"))

# print(xx)