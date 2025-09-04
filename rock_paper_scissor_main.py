import random
computer=random .choice([0,1,-1])
you1=input("enter your choice from r,p,s : ")
dict={"r":0,"p":1,"s":-1}
dictrev={0:"rock",1:"paper",-1:"scessior"}
you=dict[you1]
you1=dictrev[you]
print("your choice :",you1)
print("computer choice :",dictrev[computer])
if(computer==you):
    print("draw...")
else:
    if(computer==0 and you==1):
        print("you win...")
    elif(computer==0 and you==-1):
        print("computer win...")
    elif(computer==1 and you==0):
        print("computer win...")
    elif(computer==1 and you==-1):
        print("you win...")
    elif(computer==-1 and you==0):
        print("you win...")
    elif(computer==-1 and you==1):
        print("computer win...")
