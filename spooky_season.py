s = int(input())

season = 'spooky'

cast_spooky = season[3]

spookiness_level = cast_spooky * s

final_cast_spooky = season.replace('oo', spookiness_level)

print(final_cast_spooky)