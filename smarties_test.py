import random

colors = ["orange", "blue", "green", "yellow", "pink", "violet", "brown", "red"]

all_inputs = []
all_outputs = []

for _ in range(10):  # 10 test cases[cite: 3]
    n = random.randint(50, 200)  # 50 <= N <= 200[cite: 3]
    counts = {c: 0 for c in colors}
    
    for _ in range(n):
        c = random.choice(colors)
        counts[c] += 1
        all_inputs.append(c)
    all_inputs.append("end of box")  #[cite: 3]
    
    total_time = 0
    for c, count in counts.items():
        if c == "red":
            total_time += count * 16  # 16 seconds per red[cite: 3]
        else:
            handfuls = (count + 6) // 7  # max 7 per handful[cite: 3]
            total_time += handfuls * 13  # 13 seconds per handful[cite: 3]
            
    all_outputs.append(str(total_time))

print("=== COPY THIS INPUT ===")
print("\n".join(all_inputs))

print("\n=== EXPECTED OUTPUT ===")
print("\n".join(all_outputs))