"""this module does three different types of converation from temparature to length to area"""
def temperatureconverter(options, celsius, fahrenheit ):
     """this function contains the formula for converting any given number either from celsius to fahrenheit and faherenheit to celsius"""
     if options==1: 
            #if statement checks whether option selected is equal to 1 and if so calculate a fahrenheit convertion 
            fahrenheit=float(celsius*1.8)+32
            print(f"This is the converted figure into fahrenheit:{fahrenheit:.2f}")
     elif options==2:
        #elif checks whether option is equal to 2 if so calculate a celsius convertion 
        celsius=float(fahrenheit-32)/1.8
        print(f"This is the converted figure into celsius:{celsius:.2f}")
        #format conversation to 2 decimal place 
     else:
         print("invalid options selected ")
     return 
        
def lengthconverter(options,inches, centimeters):
            """function calculate a length convertions using units centimeters and inches """
            if options==1:
                #if checks when options 
                centimeters=float(inches*2.54)
                print(f"This is the converted figure into centimeters:{centimeters:.2f}cm")
            elif options==2:
                inches= float(centimeters/2.54)
                print(f"This is the converted figure into inches:{inches}in")
            else:
                print("invalid options selected ")
            return 
        
def Areaconverter(options,squmeters,squfeet):
            """function calcuate a Area convertion using units squmeters and squfeet"""
            if options==1:
                squfeet=float(squmeters*10.7639)
                print(f"This is the converted figure into squaredmeter:{squfeet}sqft")
            elif options==2:
                squmeters=float(squfeet/10.7639)
                print(f"This is the converted figure into squaredfeet:{squmeters}sqm")
            else:
                print("invalid options selected ")
            return 
        
            

    




while True:
    #while loop run programin a loop until exit option is selected 
    try:
        #try execept block to catch value error that would arrive if letter is inputted instead of letter 
        choice=int(input("Please input the number associated to the options you would like:\nunit converter\nwhat would you like to convert\n1.Temperature\n2.length\n3.Area\n4.exit\n>"))
    except ValueError:
         print("Please input a number not a letter")

    if choice==1:
        furtherchoiceone=int(input("Please select the number associated to the conversion you would like:\n1.celsius to fahrenheit\n2.fahrenheit to celsius\n>"))
        #variable contain user choice of what type of conversation they would like to do 
        try:
            if furtherchoiceone==1:
                number=float(input("Please enter the number you would like to convert in celsius:"))
                #variable contain user number they would like to convert 

                temperatureconverter(furtherchoiceone,number,'')
        
    
            elif furtherchoiceone==2:
             numbertwo=float(input("Please enter the number you would like to convert in fahrenheit:"))
             temperatureconverter(furtherchoiceone,'',numbertwo)
            else:
                print("invalid option inputted")
        except ValueError:
                 print("invalid input please enter a number")
        
                
    elif choice==2:
        furtherchoicetwo=int(input("Please select the number associated to the conversion you would like:\n1.Inches to centimeters \n2.centimeters to inches\n>"))
        try:
            if furtherchoicetwo==1:
                numberthree=float(input("Please enter the number you would like to convert in inches:"))
                lengthconverter(furtherchoicetwo,numberthree,'')
            elif furtherchoicetwo==2:
                numberfour=float(input("Please enter the number you would like to convert in centimeters:"))
                lengthconverter(furtherchoicetwo,'',numberfour)
            else:
                print("invaild option inputted")
        except ValueError:
            print("Please only input integers")
    
    elif choice==3:
        furtherchoicethree=int(input("Please select the number associated to the conversion you would like:\n1.Squaremeter to squarefeet\n2.squarefeet to squaremeter\n>"))
        try:
            if furtherchoicethree==1:
        
                numberfive=float(input("Please enter the number you would like to convert in sqauremeter:"))
                Areaconverter(furtherchoicethree,numberfive,'')
            
                
            elif furtherchoicethree==2:
                numbersix=float(input("Please enter the number you would like to convert in squarefeet:"))
                Areaconverter(furtherchoicethree,'',numbersix)
            else:
              print("invaild choice options")
        except ValueError:
            print("please input integer only")
    
    elif choice==4:
        #elif if choice is equal to 4 loop is ended 
        print("Thank you for using this converter")
        break
        
    