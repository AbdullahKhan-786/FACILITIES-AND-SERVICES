total=0
menu=['pizza','burger','broast','garlic bread','club sandwhich']
un=str(input('Wellcome sir, please give us your name'))
ug=str(input('Please enter your gender'))
ua=int(input('Please enter you age'))
while True:
    print(menu)
    uc1=str(input('What would you like to order sir?'))
    if (uc1=='pizza'):
           print('We are currently offering a regular size pizza only for just RS 900')
           total=total+900
    elif(uc1=='burger'):
           print('A chicken cheese burger would cost you RS 500')
           total=total+500
    elif(uc1=='broast'):
           print('A chicken broast bucket of 10 pieces would be RS 550')
           total=total+550
    elif(uc1=='garlic bread'):
           print('5 pieces of garlic filled bread would be RS 300')
           total=total+300
    elif(uc1=='club sandwhich'):
           print('A double layered cheesy club sandwhich would cost you RS 300')
           total=total+300
    uc2=int(input('If you wanna dine inn press 1, if you wanna parcel press 2, if you wanna deliever to your address press 3'))
    if (uc2==1):
           print('Please be seated we would serve you in a while')
           uc4='dine inn'
    elif(uc2==2):
           print('Ok sir your oirder for takeaway woul be ready shortly ')
           uc4='parcel'
    elif(uc2==3):
           print('For delivery within range of 5 km would be 250 while more than 5 km would be 350 within karachi')
           uc4='Delievery' 
    uc3=int(input('If you want to deliever press 1 else if not press 0'))
    if(uc3==1):
     uad=str(input('Thank you sir please give us your address'))
     ur=int(input('Also enter the distancr of your home in km'))
     if(ur<=5):
         total=total+250
     elif(ur>5):
         total=total+350
         break
     print('Ok we would be delievering to your address as soon as possible')
     print('********************')
     print('The name of user:',un)
     print('The gender of user is:',ug)
     print('The age of the user is:',ua)
     print('The address of the user is :',uad)
     print('The food user ordered is:',uc1)
     print('The mode of receiving food:',uc4)
     print('The total of user is:',total)
     print('********************')
    break
