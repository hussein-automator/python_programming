obeys = input().upper()
duels = int(input())

obeyed = obeys # Keep the first wizard the wand obeys

for d in range(duels):
    duel = input()  
    winner = duel[0]
    loser = duel[2]
    
    if obeys == loser:
        obeys = winner
       # if winner not in obeyed: # Skip adding the kept wizards the wand obeys in the obeyed
        obeyed = obeyed + winner
print(obeys)
print(len(set(obeyed)))