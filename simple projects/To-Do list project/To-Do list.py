"""This module store, removes and displays inputted tasks as lists"""

def TO_DO_LIST(options,removaloption,task,tasklist):
    """add and removes tasks from tasklist"""
    if options=="1":
        tasklist.append(task)
        print(f"{task} has been added")
    #checks if options selects is equal to 1 if so add item to list
    elif options=="2":
        if removaloption in tasklist:
            #validation check 
            tasklist.remove(removaloption)
            print(f"{removaloption} has been removed")
        else:
            print(f"{removaloption} not found in your tasklist")
    return tasklist #returns items in the tasklist below 



tasklist=[]
while True:
    choice=input("Please select the number of the option you would like to use\n1.Add a task\n2.Remove a task\n3.Display tasks\n4.exit:")
    try:
    
        if choice=="1":
            taskaddition=input("What Task would you like to add:")
            #store Tasks inputted by user
            tasklist=TO_DO_LIST(choice,"",taskaddition,tasklist)
        elif choice=="2":
            print(tasklist)
            taskremoval=input("Can you PLease inform me of what task you like to remove from the list:")
            #collects and stores item user woukd like to remove 
            tasklist= TO_DO_LIST(choice, taskremoval,"",tasklist)
            

        elif choice=="3":
            print(tasklist)

        elif choice=="4":
            print("goodbye")
            break 
            
    except ValueError:
        print("please enter a valid number")
    
        