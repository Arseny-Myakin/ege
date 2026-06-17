from string import digits, ascii_uppercase
data = "XZ1234AZZ1234AAZZ"
alph = digits + ascii_uppercase
bad = alph[16:]
for i in bad:
    data = data.replace(i, " ")
print(data.split())