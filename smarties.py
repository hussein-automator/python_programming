for _ in range(10):
    red, green, violet, orange = 0, 0, 0, 0
    blue, brown, pink, yellow = 0, 0, 0, 0

    while True:
        line = input().lower().strip()
        if line == 'end of box':
            break
        elif line == 'red':
            red += 1
        elif line == 'brown':
            brown += 1
        elif line == 'violet':
            violet += 1
        elif line == 'blue':
            blue += 1
        elif line == 'pink':
            pink += 1
        elif line == 'yellow':
            yellow += 1
        elif line == 'green':
            green += 1
        elif line == 'orange':
            orange += 1

    colors = [blue, brown, pink, yellow, green, violet, orange]
    
    handfuls = 0
    for count in colors:
        handfuls += count // 7
        if count % 7 > 0:
            handfuls += 1

    eat_time = (handfuls * 13) + (red * 16)
    print(eat_time)

"""red,green, violet, orange = 0, 0, 0, 0
blue, brown, pink, yellow = 0, 0, 0, 0
time_count = 0
eat_time = 0

while time_count < 10:
	while True:
		line = input().lower().strip()
		if line == 'end of box':
			break
		elif line == 'red':
			red += 1
		elif line == 'brown':
			brown += 1
		elif line == 'violet':
			violet += 1
		elif line == 'blue':
			blue += 1
		elif line == 'pink':
			pink += 1
		elif line == 'yellow':
			yellow += 1
		elif line == 'green':
			green += 1
		elif line == 'orange':
			orange += 1
	
	colors = [blue, brown, pink, yellow, green, violet, orange]
	red = red * 16
	rems, whole, color = 0, 0, 0

	for s in range(len(colors)):
		if colors[s] >= 7 and colors[s] % 7 != 0:
			rems += 1
		elif colors[s] > 7 and colors[s] % 7 == 0:
			num = colors[s] // 7
			whole = whole + num
			print(num)
			print(whole)
		if colors[s] > 0:
			color += 1
	eat_time = ((color + rems + whole) * 13) + red
	print(eat_time)

	red,green, violet, orange = 0, 0, 0, 0
	blue, brown, pink, yellow = 0, 0, 0, 0
	time_count += 1"""