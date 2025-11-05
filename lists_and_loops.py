list1 = []
list2 = ['item 1', 'item 2', 'item 3']
print('list1:', list1)
print('list2:', list2)

list1.append('new item to list 1')
print('list1 after append:', list1)
list2.append('new item to list 2')
print('list2 after append:', list2)
list2.remove('item 2')
print('list2 after remove:', list2)
del list2[2]
print('list2 after del:', list2)

if 'item 1' in list2:
    print('item 1 is in list2')
if not 'item 2' in list2:
    print('teim 2 is not in list2')

for listitem in list2:
    print('listeitem:', listitem)