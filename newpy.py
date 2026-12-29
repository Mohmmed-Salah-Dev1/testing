print("Begin:")
class CarBlueprint:
    CarBPC = 0
    def __init__(self, structureSize="small"):
        self.structureSize = structureSize
        self.st_material = "Metal"
        CarBlueprint.CarBPC = CarBlueprint.CarBPC + 1
        
    def create(self, vals):
        return 100
    
class Car(CarBlueprint):
    counter = 0 # class attribute
    
    @classmethod
    def printInstacesCount(cls):
        print(cls.counter)

    @staticmethod
    def printa():
        print("hello from staticmethod")
        
    def __init__(self, structureSize, color="White"):
        super().__init__()
        self.battery = 0
        self.color = color
        Car.counter+=1
        
    
    def charge(self, *args):
        for x in args:
            self.battery += x
        return self
        
    def discharge(self, *args):
        for x in args:
            self.battery -= x
        return self
    
    def printCarInfo(self):
        print("Car's info:")
        print(self.color)
        print(self.battery)
        
    def __str__(self): # __str__ returns human readable data for a class
        return "This is Car class bs keda"
        
    def create(self, vals):
        res = super().create(vals)
        # my logic start
        for x in vals:
            res += x
        res += 1000
        # my logic end
        return res
        

Tesla = Car("Medium","Black")
print("1-", Tesla.CarBPC)
Tesla2 = Car("Big","Blue")
print(Tesla.st_material)
print(Tesla.color)
print(Tesla2.structureSize)
print(Tesla2.color)

print(Tesla.create([1,2,5,623,362,35,111]))

Tesla.charge(60).discharge(20).charge(10).charge(10).discharge(5)


print(dir(Tesla))
print("*"*50)
print(f"Production cars counter = {Car.counter}")
print("*"*50)
print(f"Battery in {Tesla.color} Tesla = {Tesla.battery}%")
print("*"*50)
Car.printInstacesCount()
Car.printa()
Tesla.printCarInfo()

def MyCustoms(outer_function):
    def nestedFun(*args):
        sum = 0
        for x in args:
            if str(type(x)) != '<class \'int\'>':
                print(f"(Warning) value: ({x}) is not integer number!")
            else:
                sum += x
        outer_function(*args)
    return nestedFun


def MyCustoms2(outer_function):
    def nestedFun(*args):
        print("Added to the top")
        outer_function(*args)
    return nestedFun
    
def NewDecoration(ofun):
    def nestedFun(*args):
        for i in args:
            print('arg->',i)
        return ofun(*args)
    return nestedFun

# @MyCustoms
# @MyCustoms2
@NewDecoration
def sayHello(*args):
    print("Hello from Outer Function!")
    return 100
    
if 1 == 1:
    res = sayHello(1,2,3,4,5,6,7,'a', "Man")
    print(res)
    
else:
    print("noooooooo")
