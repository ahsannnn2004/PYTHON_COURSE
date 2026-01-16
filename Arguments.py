
#1- Arguments : passing the arguments in the parameter.

def name(first_name , middle_name , last_name):
    print (f"{"Hello my name is"} {first_name} {middle_name} {last_name}")


name ("Syed" , "Ahsan" , "Anzar")    
name ("Muhammad", "Subhan" , "Alvi")
name("Syeda", "Areesha" , "Anzar")

#2- Key Words-Arguments:

def addition(first , last):
    print (f"{first} {last}")
    total= first+last
    print(total)


addition(first=3, last=2)  # Varaivle type is Int


def addition(first , last):
    print (f"{first} {last}")
    total= first+last
    print(total)


addition(first="3", last="2")    # Varaivle type is String


#3- Default Arguments:

def addition(first , last=2):
    print ("Default arguments no 1 : ")
    print (f"{first} {last}")
    total= first+last
    print(total)


addition(3) #Here the last=2 is a by default argument like we dont need to provide a arugment while calling the function


def addition(first , last=2):
    print ("Default arguments no 2 : ")
    print (f"{first} {last}")
    total= first+last
    print(total)


addition(3 , 7) # Here I have given 7 so the default arguement wont work and it will consider 3 as the first 
# arguement and 7 as the last.