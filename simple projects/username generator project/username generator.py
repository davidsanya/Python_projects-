""" this module generates a username using first, last name and a random number generator   """
import random
def username(first, second):
        randomgenerator=random.randint(1,100)
        if len(first)>=3 and len(second)>=3:
             #Checks IF length of parameter named first is less greater or equal to 3 if so string slice 
             nameparts=first[2:3]+second[1:4] 
        else:
             #else returns orginal parameters without string slicings 
             nameparts=first+second 
        makingnumberstring= str(randomgenerator)
        generator=nameparts+makingnumberstring
        return generator #returns concatenation of names and randomnumber 
try:
    firstname=str(input("please enter your first name:  ")).strip()
    lastname=str(input("please enter your last name: ")).strip()
    if len(firstname)<2 or len(lastname)<2:
        #checks IF length of names are less than 2 display that the minium required length number is 2
        print("names must be at least 2 characters")
    else:
         generated=username(firstname, lastname)
         # else return user inputs into function 
         print("Username:",generated)
         #output of concatenated name and numbers 

except Exception as a: 
    print("Error:", a)
        


