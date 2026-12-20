"""american = input()
canadian = ''

while american != 'quit!':
    count = len(american)
    suffix = american[-2:]
    
    if ((suffix == 'or' and count > 4) and
        (american[-3] not in 'aeiouy')):
        canadian = canadian + american[:-2] + 'our' + '\n'
    else:
        print(canadian)
    
    american = input()
"""
american = input()

while american != 'quit!':
    count = len(american)
    suffix = american[-2:]
    
    if ((suffix == 'or' and count > 4) and
        (american[-3] not in 'aeiouy')):
        print(american[:-2] + 'our')
    else:
        print(american)
        
    american = input()  # Indented inside the while loop so it reads the next word