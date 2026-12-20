"""
composition = input()
comp = composition.split('|')

acc_tones = []

amin = 0
cmaj = 0

for tone in comp:
    if tone:
        acc_tones.append(tone[0])

for atone in acc_tones:
    if atone in 'ADE':
        amin += 1
    elif atone in 'CFG':
        cmaj += 1

if amin == cmaj:
    if composition[-1] == 'A':
        amin += 1
    else:
        cmaj += 1
        
if amin > cmaj:
    print('A-mol')
else:
    print('C-dur')
    
"""
composition = "A|C"
for i in range(len(composition)):
    print(i, composition[i])
    