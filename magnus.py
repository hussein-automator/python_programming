# DMOJ coci18c3p1 Magnus
word = input() + ' '
found = 'HONI'
count = 0

for i in range(len(word)):
    if word[i] in 'HONI':
        if word[i] != word[i + 1]: """ Your original check if word[i] != word[i + 1]:
        filtered out consecutive duplicate letters (like removing one N if it saw NN). However,
        the problem allows arbitrary letters in between and does not penalize proper
        block formation—it just looks for the sequence H $\rightarrow$ O $\rightarrow$ N $\rightarrow$ I.
        Using a state machine (tracking target_index from 0 to 3) handles the sequence matching robustly and efficiently!""" 
        found = found + word[i]
print(count("HONI"))

# AI Correction
word = input()
target = "HONI"
target_index = 0
count = 0

for char in word:
    if char == target[target_index]:
        target_index += 1
        if target_index == 4:
            count += 1
            target_index = 0  # Reset to look for the next 'H'

print(count)