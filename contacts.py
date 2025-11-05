contacts = {
    'number': 4,
    'students':
        [
            {'name':'Noel Murphy', 'email':'noel@example.com'},
            {'name':'Jane Doe', 'email':'Jane@example.com'},
            {'name':'John Smith', 'email':'John@example.com'},
            {'name':'Emily Davis', 'email':'Emily@example.com'}
        ]
}

print('Student emails:')
for student in contacts['students']:
    print(student['email'])