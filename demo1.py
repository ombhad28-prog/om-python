#class Employees:
    #def __init__(self,id1,name1,sal1):
       #self.id=id1
       #self.name=name1
       #self.sal=sal1
    #def display(self):
       # print(f"Id={self.id}Name={self.name}Salary={self.sal}")
#e1 = Employees(1,"Sachin",456789)
#e1 .display()
#print("___________________")

#class Transformer:
    #def __init__(self, name, rating, voltage):
        #self.name = name
        #self.rating = rating
        #self.voltage = voltage

    #def display(self):
        #print(f"Name={self.name}")
        #print(f"Rating={self.rating} KVA")
        #print(f"Voltage={self.voltage} V")


#t1 = Transformer("Power Transformer", 100, 11000)
#t1.display()

#class Motor:
    #def __init__(self, name, power, speed):
        #self.name = name
        #self.power = power
        #self.speed = speed

    #def display(self):
        #print(f"Name={self.name}")
        #print(f"Power={self.power} HP")
        #print(f"Speed={self.speed} RPM")


#m1 = Motor("Induction Motor", 5, 1440)
#m1.display()

#class Generator:
    #def __init__(self, name, power, voltage):
        #self.name = name
        #self.power = power
        #self.voltage = voltage

    #def display(self):
        #print(f"Name={self.name}")
        #print(f"Power={self.power} KW")
        #print(f"Voltage={self.voltage} V")


#g1 = Generator("AC Generator", 50, 415)
#g1.display()

#class Battery:
    #def __init__(self, name, voltage, capacity):
        #self.name = name
        #self.voltage = voltage
        #self.capacity = capacity

    #def display(self):
        #print(f"Name={self.name}")
        #print(f"Voltage={self.voltage} V")
        #print(f"Capacity={self.capacity} Ah")


#b1 = Battery("Lithium Battery", 12, 100)
#b1.display()

class Engineer:
    def __init__(self, id1, name1, salary1):
        self.id = id1
        self.name = name1
        self.salary = salary1

    def display(self):
        print(f"ID={self.id}")
        print(f"Name={self.name}")
        print(f"Salary={self.salary}")


e1 = Engineer(2, "Om", 30000)
e1.display()
        