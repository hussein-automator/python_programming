
# Add inputs
month = int(input())
date = int(input())

# Check if day is special, before or after ccc day
if month < 2 or (month == 2 and date < 18):
    print('Before')
elif month == 2 and date == 18:
    print('Special')
else:
    print('After')