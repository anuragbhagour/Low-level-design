#class
class car:
    #constructor
    def __init__(self, brand , model):
       #attribute    
        self.brand = brand
        self.model = model
        self.speed = 0
    #method to accelerate
    def accelerate(self, increment):
        self.speed += increment
        
    #method to display info
    def display_status(self):
        print(f"{self.brand} is running at {self.speed} km/hr")


if __name__ == "__main__":
    #objects
 corolla = car("toyota", "corolla")
 mustang = car("ford", "mustang")

 corolla.accelerate(20)
 mustang.accelerate(40)
 
 corolla.display_status()
 mustang.display_status()