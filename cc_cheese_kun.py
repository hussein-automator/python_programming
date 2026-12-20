width = int(input())
cheese_percent = int(input())

# width != 0 and 1 <= width <= 3
# cheese_percent != 0 and 0 <= cheese_percent <= 100
 
if (width == 3 and cheese_percent >= 95):
    M = 'absolutely'
elif (width == 1 and 0 <= cheese_percent <= 50):
    M = 'fairly'
else:
    M = 'very'
 
print(f"C.C. is {M} satisfied with her pizza.")