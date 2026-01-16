#Exceptions are used to print anything we want instead of the regular error msg that we get

try:
    age =int(input("Enter your age : "))
    print(age)
    Salary = 20000
    Person = Salary / age
    print(Person)

except ZeroDivisionError:    
    print( " The value of age can not be 0")

except ValueError:
    print("Write a number for the age")   