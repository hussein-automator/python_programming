# Input bowl's weight 
lowest = int(input())
medium = int(input())
heaviest = int(input())

weight = (1 <= lowest and medium and heaviest <= 100)

medium_weight = 0

if weight:
    if ((medium >= lowest) and (medium <= heaviest) or
        (medium >= heaviest) and (medium <= lowest)):
        medium_weight += medium
    elif ((heaviest >= medium) and (heaviest <= lowest) or
          (heaviest >= lowest) and (heaviest <= medium)):
        medium_weight += heaviest
    else:
        medium_weight += lowest
else:
    print('Enter a number between 1 and 100')

print(medium_weight)