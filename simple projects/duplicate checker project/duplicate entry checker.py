"""The module below collects and checks the data within a set, looking for duplicates"""

def duplicatechecker(option,data,entryrecord):
    """this funtion checks for duplicates """
    if option=="1":
        caseconverter=[items.lower() for items in entryrecord]
        #this variable contains a list which holds the items of the entryrecord but has just been made lowercase 
        if data.lower() not in caseconverter:
                   #if statement check if lower case formatted data is not in caseconveter variable 
                   entryrecord.add(data)
                   print("New data entry added")
        elif data.lower() in caseconverter:
               entryrecord.discard(data)
               print("This is a Duplicate entry and will be deleted ")
           

    return entryrecord

Entryrecord=set()
#entry data are store here in a set 
while True:
     #a loop to allow contious entry until exit option is selected 
     choice=input("Please input the number of the options you would like:\n1.Add data entry\n2.Show exisiting entries\n3.Exit: ")
     if choice=="1":
        dataamount=int(input("Please enter within the amount of 12 the amount of entry you would like to make  "))
        if dataamount<=12:
            for i in range (dataamount):
                
                Entry=input("Please enter Data Entry: ").strip()
                duplicatechecker(choice,Entry,Entryrecord)
        else:
            print("invaild entry amount please make it either up to 12 or below ")
     elif choice=="2":
        print(f"Here is The exisiting Entryrecord:{Entryrecord}")
     elif choice=="3":
          print("Thank you for Data added")
          break



                


                
                
