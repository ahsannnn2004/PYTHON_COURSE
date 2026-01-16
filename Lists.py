names = ['ahsan' , 'subhan' , 'areesha' , 'uswah' ,'emaan']
print(names)
print(names[0])
print(names[4])
print(names[-1])
print(names[-2])
print(names[0:4])
names[2] ="AREESHA"
print(names)


#Trying to print the highest number in the list

numbers=[2,5,7,3,8,35,12 ,43]
max=numbers[0]
for number in numbers:
    if number > max:
        max=number
print(max)       