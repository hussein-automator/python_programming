password = input()

password_length = 0
capital = ""
small = ""
digits = 0

for char in password:
    if char.isupper():
        capital += char
        password_length += 1
        caps_count = len(capital)
    elif char.islower():
        small += char
        password_length += 1
        small_count = len(small)
    elif char.isdigit():
        digits += 1
        password_length += 1
    else:
        symbols += char
        password_length += 1
  
if ((password_length == 8 or 8 < password_length <= 12) and
    (caps_count == 2 or caps_count > 2) and
    (small_count == 3 or small_count > 3) and
    (digits == 1 or digits > 1)):
    print("Valid")
else:
    print("Invalid")