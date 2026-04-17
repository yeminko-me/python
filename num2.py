firstnum=input("PLease enter first number:")
secondnum=input("PLease enter second number between 1-10:")
try:
    firstnum=int(firstnum)
    secondnum=int(secondnum)
    if secondnum<=0:
     print("Second number greater than 0")
    elif secondnum < 1 or secondnum > 10 : 
     print ("Second number must be between 1-10") 
    else:
     print (firstnum, " divied by ",secondnum) 
     print (firstnum/secondnum)


except ValueError:   
    print("Please enter only number:") 