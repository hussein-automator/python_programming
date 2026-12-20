n = int(input())
answers = input().upper()

adrian = []
bruno = []
goran = []

# Correct answers for Adrian, Bruno and Goran
a_len, b_len, g_len, i = 0, 0, 0, 0

while i < n:
    if i % 3 == 0:
        adrian.append('A')
    elif i % 3 == 1:
        adrian.append('B')
    else:
        adrian.append('C')
    
    if i % 4 == 0 or i % 4 == 2:
        bruno.append('B')
    elif i % 4 == 1:
        bruno.append('A')
    else:
        bruno.append('C')
    
    if i % 6 == 0 or i % 6 == 1:
        goran.append('C')
    elif i % 6 == 2 or i % 6 == 3:
        goran.append('A')
    else:
        goran.append('B') 
    i += 1

i = 0
for i in range(n):
    if answers[i] == adrian[i]:
        a_len = a_len + 1    
    if answers[i] == bruno[i]:
        b_len = b_len + 1   
    if answers[i] == goran[i]:
        g_len = g_len + 1
            
    i += 1
    
m = max(a_len, b_len, g_len)
print(m)

if a_len == m:
    print('Adrian')
if b_len == m:
    print('Bruno')
if g_len == m:
    print('Goran')