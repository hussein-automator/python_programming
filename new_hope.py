num_far = int(input())

line = 'A long time ago in a galaxy '
line = line + 'far, ' * (num_far - 1)
line = line + 'far '
line = line + 'away...'

print(line)