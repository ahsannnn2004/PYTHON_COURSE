"""
#Logical Operators :

print ("Scholarship program!")

Age = int(input("Your 18+ ? : "))
Grade =bool(input("Your Grade above A ? : "))

if Age>=18 and Grade == True:
    print ("You can have the scholarship")
elif Age<18 and Grade == True:
    print ("We will look into this")
else:
    print ("Sorry! your not eligible for the scholarship program")
"""
    #SHORT CIRCUIT EVALUATION :
 # The python uses the short circuit method that means it reads the piece of code it requires to come to a conclusion.
 # Here it checks 'a' if its true and then just print im okay without even reading the remaining line.
 # So, in python logical operators are short circuit.   
a = True
b = False
c = True
if a or b or not c:
    print ("Im okay")
else:
    print ("Not okay")    

      
