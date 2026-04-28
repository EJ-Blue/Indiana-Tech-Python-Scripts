class Livestock: 
    def __init__(self, age): 
        self.age = age 
     # Return this animal's age. 
    def get_age(self): 
        return self.age  
     # Return the type of this animal (Alpaca, Camel, or Donkey). 
    def get_animal_type(self): 
     	return self.type 
    # Determine and return the price of this animal. 
    def get_price(self): 
        return 0 

class Alpaca(Livestock): #Alpaca is a subclass of Livestock
    def __init__ (self,age,weight,type="Alpaca"): #As per the requirements provided.
        self.weight = weight
        self.age = age
        self.type = type
    def get_price(self):#Will Determine price based on qualities
        if self.age <= 3:
            return 10000
        if self.age > 3 and self.weight <= 300:
            return 800000
        if self.weight > 300:
            return 100000

class Camel(Livestock):
    def __init__ (self,age,humps,type="Camel"):
        self.humps = humps
        self.age = age
        self.type = type
    def get_price(self):
        if self.age <= 3:
            return 50000
        if self.age > 3:
            if self.humps == 2:
                return 150000
            elif self.humps == 3:
                return 200000
    
class Donkey(Livestock):
    def __init__ (self,age,breed,type="Donkey"):
        self.breed = breed
        self.age = age
        self.type = type
    def get_price(self):
        if self.age < 3:
            return 20000
        if self.age > 3:
            if self.breed == "Miniature":
                return 100000
            elif self.breed == "Burro":
                return 120000
            elif self.breed == "American Mammoth Jack":
                return 180000

class FarmApp: #This class will list the animals present and add the price each based on qualities
    def __init__(self): 
        self.livestockList = [] 
    # Return a list of sold animals
    def get_livestock(self): 
        return self.livestockList 
        
    def add_livestock(self,something):
        self.livestockList += [something]
        
    def get_totoal_price(self):
        gather_total = 0
        for live in self.livestockList:
            gather_total += live.get_price()
        return gather_total
    
def main(): 
    farm = FarmApp() 
    animal1 = Alpaca(5, 600) # Parameters:(int age, int weight) 
    animal2 = Camel(5, 3) # Parameters: (int age, int numberOfHumps) 
    animal3 = Donkey(6, "Miniature") # Parameters: (int age, String breed) 
    
    farm.add_livestock(animal1) 
    farm.add_livestock(animal2)
    farm.add_livestock(animal3) 
    
    animals = farm.get_livestock() 
    print("List of Animals Sold") 
    print("====================\n") 
    for animal in animals: 
        print(animal.get_animal_type(), '\t$', animal.get_price()) 
    print("\nTotal sales \t$", farm.get_totoal_price(), "\n") 
    
    animal4 = Donkey(2, "American Mammoth Jack") # Parameters: (int age, String breed) 
    animal5 = Donkey(7, "Burro") # Parameters: (int age, String breed) 
    animal6 = Alpaca(2, 250) # Parameters:(int age, int weight) 
    
    farm.add_livestock(animal4) 
    farm.add_livestock(animal5) 
    farm.add_livestock(animal6) 
    
    for animal in animals: 
        print(animal.get_animal_type(), '\t$', animal.get_price()) 
    print("\nTotal sales \t$", farm.get_totoal_price())
    
main()









