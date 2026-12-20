n = int(input().strip())

for _ in range(n):
    line = input().strip()
    out = ''
    t = 1
    
    for i in range(len(line) - 1):
        if line[i] == line[i + 1]:
            t += 1
        else:
            out = out + f'{t} {line[i]} '
            t = 1
    out = out + f'{t} {line[-1]}'
    
    print(out)