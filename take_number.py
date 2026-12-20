next = int(input().strip())

take, serve, = 0, 0
in_line = 0

while True:
    line = input().upper().strip()
    if line == 'EOF':
        break
    if line == 'TAKE':
        take += 1
        next += 1
        if next == 1000:
            next = 1
    elif line == 'SERVE':
        serve += 1
    elif line == 'CLOSE':
        in_line =  take - serve
        print(take, in_line, next)
        take, serve = 0, 0