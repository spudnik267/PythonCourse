expenses = [10.50, 8, 5, 15, 20, 5, 3]
subtotal = 0

for x in expenses:
    subtotal = subtotal + x

print('You spent £', subtotal, sep = '')

total = sum(expenses)

print('You spent £', total, sep = '')

expenses2 = []
for i in range(7):
    expenses2.append(float(input("Enter an expense:")))

total2 = sum(expenses2)
print('You spent £', total2, sep = '')

expenses3 = []
num_expenses = int(input("How many expenses do you want to enter? "))
for i in range(num_expenses):
    expenses3.append(float(input("Enter an expense:")))

total3 = sum(expenses3)
print('You spent £', total3, sep = '')