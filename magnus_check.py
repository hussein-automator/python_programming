import sys
s = sys.stdin.readline().strip()

print("length:", len(s))
print("substring:", s.count("HONI"))

"""h = o = n = i = 0
for c in s:
    if c == "H": h += 1
    elif c == "O": o += h
    elif c == "N": n += o
    elif c == "I": i += n
print("subsequences:", i)"""