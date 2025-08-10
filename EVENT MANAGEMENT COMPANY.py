total=0
services=['wedding decor','birthday celebration','party catering','anniversary decor']
un=str(input('Wellcome sir, please give us your name'))
ug=str(input('Please enter your gender'))
ua=int(input('Please enter you age'))
uad=str(input('Please enter your address for the service to be delievered'))

while True:
    print(services)
    uc1=str(input('Which service of ours would you like to take sir ?'))

    if (uc1=='wedding decor'):
        print('Wedding decoration would cost you RS 8000 at your booked vanue ')
        total=total+8000
    elif (uc1=='birthday celebration'):
        print('You can surprise any of your closest in just RS 7000 with a wonderful cake included in the offer')
        total=total+7000
    elif (uc1=='party catering'):
        print('You can have a delicious food arrangement for any event in just RS 13000')
        total=total+13000
    elif (uc1=='anniversary decor'):       
        print('You can surprise your spouse using our service in RS 9000')
        total=total+9000

    uc2=int(input('If you wanna avail the offer in your house so press 1, else if you want the arrangement at our beautiful place press 2'))
    if (uc2==1):
        print('OK! there are no additional charges applied now ')
    elif (uc2==2):
        print('OK! This offer would charge you additional RS 2000')
        uc3=int(input('if agreed please press 1 and if not then press 2'))
        if (uc3==1):
            total=total+2000
            uad = "Our venue"
            print('OK! get seated we will tell you your plac for celebration in a minute  THANKS')
        elif (uc3==2):
            print('OK! we would service you at your doorsteps')
            uad=str(input('Please enter your address for the service to be delievered'))

    print('********************')
    print('The name of user:',un)
    print('The gender of user is:',ug)
    print('The age of the user is:',ua)
    print('The address of the user is :',uad)
    print('The service user availed is:',uc1)
    print('The total of user is:',total)
    print('********************')
    break
