while True:
    print('HELLO SIR, WELLCOME TO SAVING MANAGEMENT.COM')
    una = str(input('Please enter your name'))
    uad = str(input('Please enter your current home address'))
    unu = int(input('Please provide us your cell phone number'))
    us = int(input('Please give us your salary figure'))
    ueb = int(input('What is your current electricty bill?'))
    uhh = us*0.50
    usav = us*0.20
    uu = us*0.30
    if (us <= 50000):
        print('You should mantain a electricity bill of max 15000')
        if (ueb > 15000):
            print('Your bill is too high')
        else:
            print('Your bill is in right range')
    elif (us >= 50000) and (us < 200000):
        print('You should mantain a electricity bill of max 30000')
        if (ueb > 30000):
            print('Your bill is too high')
        else:
            print('Your bill is in right range')
    else:
        print('You should mantain a electricity bill of max 70000')
        if (ueb > 70000):
            print('Your bill is too high')
        else:
            print('Your bill is in right range')

        print('********************')
        print('The name of user:', una)
        print('The address of user is:', uad)
        print('The cell number of the user is:', unu)
        print('The salary of the user is :', us)
        print('The electricity bill of user is:', ueb)
        print('Budget of user for household expenses:', uhh)
        print('Budget of user for personal saving:', usav)
        print('Budget of user for utility expenses:', uu)
        print('********************')

    break
