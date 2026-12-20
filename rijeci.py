num = range(int(input()))

new_A = 1
new_B = 0

for clicks in num:
    old_A = new_B
    old_B = new_A + new_B
    
    new_A = old_A
    new_B = old_B
print(new_A, new_B)