"""This module add, delete, dispay and searchs for phone numbers using entered or stored name associated with that number"""
def phonebook(options,name,add,book):
    '''This function add delete, search for phonenumbers'''
    options=options.lower().strip()
    if options=="add":
           #if statement check if options inputed by user is equal to add
           book[name]=add
           print(f"\nThe inputted name and number:{book} has been added")
    elif options=="delete":
     #elif check if option is equal to delete 
     if name in book:
         #checks if name are in book
         book.pop(name)
         #removes name from phonebook  
         print(f"\nThe name: {name} and number associate with it has been deleted")
     else:
         print(f"\nThe name provided '{name}' is not registered and can not be deleted")
    elif options=="search":
        if name in book:
          result=book.values()

          print(f"\nThe requested  name and number,{name}:{result}")
        else:
            print(f"\nThe name provided '{name}' is not registered on the system")
        
    return 

books={}
#variable with dict data structure store 

while True:
   #a loop to allow for repeatable choice entry 
   choice=input("Please Enter what you would like to do with the PhoneBook\noptions(1.add, 2.search,3.delete, 4.display):").lower().strip()
   if choice=="add":
      Name=input("please enter the name thats will be conntected to the number you going to add:").strip()
      if Name in books:
          print("This is an exisiting name and will not be added")
      else:
         try:
               phonenumber=int(input("Please Enter the phone number: "))
               phonebook(choice,Name,phonenumber,books)
         except ValueError:
               #valueerror validation check 
               print("Please only enter a number")

   elif choice=="delete":
             deleteinput=input("Please input the name assicoated with the number you would like to delete:").strip()
             phonebook(choice,deleteinput,'',books)
         
   elif choice=="search":
       searchinput=input("Please input the name that was used to add the number: ").lower().strip()
       phonebook(choice,searchinput,'',books)
       
   elif choice=="display":
       display=books.items()
       print(f"Here are all available records:{display}")
       phonebook('','','',books)

       
   