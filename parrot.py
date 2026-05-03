class parrot:
    species='bird'
    def __init__(self,name,age):
        self.name=name
        self.age=age

object1=parrot('blu',10)
object2=parrot('woo',15)

print("blu is a ",object1.species)
print("woo is a ",object2.species)
print("name of object1=\n",object1.name,"age of the object1=",object1.age)
print("name of object2=\n",object2.name,"age of the object2=",object2.age)