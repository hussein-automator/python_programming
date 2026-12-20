""" My code
mood = input()

mood_count = 1 <= len(mood) <= 255

if (':-)' in mood and ':-)' > ':-(') and mood_count:
    current_mood = "happy"
elif (':-(' in mood and ':-(' > ':-)') and mood_count:
    current_mood = "sad"
else:
    current_mood = "none"

print(current_mood)

"""

mood = input()

# Check length constraint
mood_count = 1 <= len(mood) <= 255

# Count occurrences of each emoji
happy_count = mood.count(':-)')
sad_count = mood.count(':-(')

if mood_count:
    if happy_count > sad_count:
        current_mood = "happy"
    elif sad_count > happy_count:
        current_mood = "sad"
    elif happy_count == 0 and sad_count == 0:
        current_mood = "none"
    else:
        current_mood = "none"  # If they are equal
else:
    current_mood = "none"

print(current_mood)
