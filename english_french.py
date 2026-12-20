lines = int(input())

s_counts = 0
t_counts = 0

for line in range(lines):
    texts = input()
    s_counts = s_counts + texts.count('s') + texts.count('S')
    t_counts = t_counts + texts.count('t') + texts.count('T')

if t_counts > s_counts:
    print('English')
else:
    print('French')