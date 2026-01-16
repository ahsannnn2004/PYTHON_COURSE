secret_number = 6
i=1
while i <=3:
    print ("Attempt"+ str(i))
    no=input("Enter the number : ")
    if no == secret_number:
        print ("You guessed it correctly!")
        break
    else:
     i +=1