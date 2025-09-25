"""the module evalute grades when inputted, by collecting inputs of scores and outputing it eqivelent in letter grade"""
import os,json
import sqlite3

def gradeevaluator(name,name2nd,gradestore, grade):
    """function turn mark into percentage and store them under the key fullname """
    fullname=name+name2nd
    percentage=float(grade/100)*100
    gradestore[fullname]=percentage 
       
    return gradestore

os.chdir("C:/Users/David/OneDrive/all programming/python/simple projects/Grade project")
print("working in",os.getcwd())
mydatabase=sqlite3.connect("grade")
cursor=mydatabase.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS grade(
                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                  firstname TEXT NOT NULL,
                  lastname TEXT NOT NULL,
                  score INTEGER NOT NULL,
                  percentage REAL NOT NULL,
                  lettergrade TEXT NOT NULL)""")
mydatabase.commit()
gradestorage={}
#gradesorage uses dictionary data type to store grade in key-value pairs(fullname:grade)

while True:
    print("Welcome to grade evaluator")
    Firstn=input("Please input the first name of the person the grade entry is for: ").strip()
    lastn=input("Please input the last name of the person the grade entry is for: ").strip()
    fulln=Firstn+lastn
    cursor.execute("SELECT * FROM grade WHERE firstname=? AND lastname=?",(Firstn,lastn))
    #search the grade table for any row where the value type in by user is equals to what is in the first name and last name column, (?) the question marks are used as placeholders 
    if cursor.fetchone():
        print("This is a duplicate entry. Exiting")
        break
    if fulln in gradestorage:
        #if statement checks if concatenation of firstn and lastn is stora
        print("This is a duplicate ")
        break 
    else:
        try:
            
            usergrade=int(input("Please enter User mark with the maximum mark of 100:"))
            if 0<=usergrade<=100:
                #checks if user grade entry is greater or equal to 0 and whether user entry is less or equal to 100 
                gradeevaluator(Firstn,lastn, gradestorage,usergrade)
                storagelist=gradestorage.values()
                for  score in storagelist:
                #checks every items in storagelist 
                    if score>=70:
                        print(f"The letter grade for {Firstn},{lastn}is:A\n your percentage grade is:{score:.2f}%")
                    elif score>59 and score<=69:
                        print(f"The letter grade for {Firstn}, {lastn}is:B\n your Percentage grade is {score:.2f}%")
                    elif score<=59 and score>=40:
                        print(f"The letter grade for {Firstn},{lastn} is:C\n your Percentage grade is {score:.2f}%")
                    elif score<=39 and score>0:
                        print (f"The letter grade for {Firstn},{lastn} is:D\n your percentage grade is {score:.2f}%")
                    else:
                        print(f"The letter grade {Firstn},{lastn} is:F\n your percentage grade is {score:.2f}%")
                percentage=float(usergrade)
            else:
                print("Your input is out of max mark range,  please insert a number within range")
            displayrecord=input("Would you like grade record to be displayed:").strip()
            lowercase=displayrecord.lower()
            #ensure that as long as user enter yes or no the programme continue no matter whether entry is captilize or not 
            if lowercase=="yes":
                try:
                    
                    cursor.execute("SELECT ")
                    cursor.execute("""INSERT INTO grade(firstname, lastname, score, percentage, lettergrade)
                                   VALUES(?,?,?,?,?)""", (Firstn,lastn,usergrade,percentage,score))
                    mydatabase.commit()

                    cursor.execute("SELECT firstname,lastname,lettergrade FROM grade")
    
                    records=cursor.fetchall()
                    for record in records:
                        print(records)
                    with open("store.txt","w")as file:
                        for name, score in gradestorage.items():
                            #for store loop through dictionary called gradestorage then store a key in the variable "name" and a item in variable "score"
                            file.write(f"{name}:{score:.2f}\n")
                            # then each key and and it pair item stored in variables name and score after each iteration, is store in a txt file using one of the method for opening file "write"
                    
                    with open("store.txt","r") as p:
                        print(p.read())


                    with open("namestorage.json","w") as name:
                        json.dump(gradestorage,name,indent=4)
                    print("\n Grades saved to namestorage.json")

                    with open("namestorage.json", "r") as name:
                        saved_data=json.load(name)
                        print((json.dumps(saved_data, indent=4)))
                except Exception as e:
                    print("error saving or loading json")


                #checks the lower cased formatted user input to see whether it equal to yes or No 
                print(f"Here is the currently store data:{gradestorage}")
            elif lowercase=="no":
                print("Thank you for using the evaluator")
            else:
                break 
                

        except ValueError:
            print("Please input a integer")
            #catch valueError when user enters anything other than an integer

