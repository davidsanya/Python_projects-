"This module allow for user to query for specific records or all records based of information requested from user"
def studentrecordseacher(options,identification,studentsrecord):
    """Checks if query is in the records"""
    if options=="1":
        #if statement triggered only if the option 1 is inputted 
        for student in studentsrecord:
            #takes item in list (nested with tuples) then each iteration of the loop it assign each tuple into the variable called student 
            if identification in student:
                #after execution of for statement if statement then check each loop with the variable student for the user query 
                print(f"{identification} found in record:{student}")
            else:
                 print(f"{identification} Record not found")
    return 



student1=("st14","alex","18","class 2")
student2=("st23","jason","15","class 4")
student3=("st3", "alica", "16", "class 3")
students=[student1,student2,student3]

while True:
    Choice=str(input("Please input the number of the option you would like:\n1.Search for a record\n2.View all records\n3.exit: "))
    if Choice=="1":
            studentquery=str(input("Please provide either the student name or ID number: "))
            #collects users input 
            studentrecordseacher(Choice,studentquery,students)
            #data return into parameters of function 
    elif Choice=="2":
            print("These are the requested records:")
            for i, student in enumerate(students,1):
                print(f"{i}.{student}")

    elif Choice=="3":
            print("Thank you for searching")
            break
        
    else:
     print("Invalid input. Please enter 1,2, or 3.")


