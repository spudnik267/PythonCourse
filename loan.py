# Get details of loan
money_owed = float(input('How mucg money do you owe, in GBP?\n'))
apr = float(input('What is the annual interest rate (APR) in %?\n'))
payment = float(input('How much will you pay off each month in GBP?\n'))
months = int(input('How many months do you want to pay off the loan over?\n'))

monthly_rate = apr/100/12

for i in range(months):
    #Calculate interest to pay
    interest_paid = money_owed*monthly_rate

    #Add interest
    money_owed = money_owed + interest_paid

    if (money_owed - payment < 0):
        print('The last payment will be', money_owed)
        print('You paid off the loan in', i + 1, 'months')
        break

    #Make payment
    money_owed = money_owed - payment

    print('Paid', payment, 'of which', interest_paid, 'was interest', end=' ')
    print('Remaining balance is', money_owed)