left_over_paint = int(input())

litres_for_badge = int(input())

badge_price = int(input())

PD_per_litre = 1

badge_count = left_over_paint // litres_for_badge

paint_after_badge = left_over_paint % litres_for_badge

badge_income = badge_count * badge_price

paint_income = PD_per_litre * paint_after_badge

james_total = badge_income + paint_income

print(james_total)