total_data = int(input())
months =  int(input())

for mon in range(months):
    if mon == 0:
        used = int(input("Add used data: "))
        remain = total_data - used
        next_data = remain + total_data
    
    elif mon != 0:
        used = int(input("Add used data: "))
        remain = next_data - used
        next_data = remain + total_data
        
print(next_data)

"""
# Correction
monthly_mb = int(input())
months =  int(input())

excess = 0

for mon in range(months):
    used = int(input())
    excess = excess + monthly_md - used

print(excess + monthly_mb)
"""

