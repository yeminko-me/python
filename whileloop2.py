x=False 
while x==False:
    value=input("Enter number between 0and9:")
    try :
        value= int(value)
        if value>9:
          print("Your value is greater than 9")
        elif value<0:
         print("You are value is less than 0")
        else:
         print("Your value is:",value)
        x=True
    except ValueError:
         print("Pease enter between 0 and 9")
    