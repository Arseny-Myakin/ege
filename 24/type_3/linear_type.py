# from string import digits, ascii_uppercase,printable
# alph = digits + ascii_uppercase
# print(alph[:22])
# print(printable[:16])
from string import digits, ascii_uppercase
data = "XZ1234AZZ1234AAZZ"
alph = digits + ascii_uppercase
good = alph[:16]
bad = alph[16:]
cnt = max_len = 0
for i in range(len(data)):
    if data[i] in good:
        cnt += 1
    else:
        cnt = 0
    max_len = max(max_len,cnt)
print(max_len)


