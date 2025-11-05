acronyms = {'LOL': 'Laughing out loud', 'BRB': 'Be right back', 'GTG': 'Got to go', 'TBH': 'To be honest'}

print(acronyms['LOL'])

acronyms['IDK'] = "I don't know"
print(acronyms)

dictget1 = acronyms['BRB']
print(dictget1)

dictget2 = acronyms.get('PMSL')
if dictget2:
    print(dictget2)
else:
    print('Key not found')

#dictget3 = acronyms('PMSL')
#print(dictget3)

sentence = 'IDK' + ' what happened ' + 'TBH'
translation = acronyms.get('IDK') + ' what happened ' + acronyms.get('TBH')

print('sentence:', sentence)

print('translation:', translation)