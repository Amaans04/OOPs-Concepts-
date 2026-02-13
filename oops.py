class SmartDevice():  # Class Defination
    ecosystem="PyHome" #Class global variable
    def __init__(self,brand,model,price): #constructor
        self.brand = brand
        self._model = model
        self.__price = price
        self.__is_on = False

    @property #getter function
    def price(self):
        return (self.__price)
    
    @price.setter #setter function
    def price(self,value):
        if value>0:
            self.__price = value
        else:
            print("Invalid Price")

    def TogglePower(self): #defining methods
        self.__is_on = not self.__is_on
        state = "ON" if self.__is_on else "OFF"
        print(f"{self.brand} {self._model} is now {state}.")
    

class SmartPhones(SmartDevice): # INHERITANCE -> Smartphone inherits from smartdevices
    def __init__(self, brand, model, price,storage): #super() calls the constructor from parent class
        super().__init__(brand, model, price)
        self.storage = storage

    def TogglePower(self): #POLYMORPHISM (Method Overiding) : changing the behavior of parent method for a subclass
        print("Initializing Mobile OS")
        super().TogglePower()
    
    def StreamVideo(self):
        print(f"Streaming Video on {self.brand} {self._model}...")

class SmartLight(SmartDevice):
    def __init__(self, brand, model, price):
        super().__init__(brand, model, price)

    def TogglePower(self):
        print("Adjusting Voltage for LED")
        super().TogglePower()
    
class Camera:
    def takePhoto(self):
        print("Photo Captured and Saved")

#MULTIPLE INHERITANCE
class SmartCameraPhone(SmartPhones,Camera):
    def __init__(self, brand, model, price, storage,megapixel):
        super().__init__(brand, model, price, storage)
        self.megapixel = megapixel

#Execution
def working():
    #instantiation - creating an object for classes
    my_phone=SmartPhones("Apple","IP17",1200,"512GB")
    my_light=SmartLight("Havells","Hue","50$")

    #class attribute
    print(f"Ecosystem : {my_phone.ecosystem}")

    #using getter and setter function
    my_phone.price=1500
    print(f"New Price of {my_phone._model} : {my_phone.price}")

    # Demonstrating Polymorphism
    # The same method call behaves differently depending on the object type
    my_devices=[my_phone,my_light]
    for device in my_devices:
        device.TogglePower()

    # Demonstrating Multiple Inheritance
    pro_camera=SmartCameraPhone("Samsung","S25 Ultra",1100,"1TB",200)
    pro_camera.takePhoto()
    pro_camera.TogglePower()


#Driver Code
if __name__ == "__main__":
    working()