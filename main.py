class SStudent:

    strean = 'cse'

    def _init_(self, roll):
        self.roll = roll
    
    def setAddress(self, address):
        self.address = address

    def getAddress(self):
        return self.address 

add = CSStudent(101)
add.setAddress("Pune, Maharastra")
print(add.getAddress())

a = CSStudent(101)
b = CSStudent(102)

print(a.stream)
print(b.stream)
print(a.roll)

print(CSStudent.stream)