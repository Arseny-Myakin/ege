# from string import digits, ascii_uppercase
# data = "LOCIZQT00795CCAELL"
# alph = digits + ascii_uppercase
# good = alph[:15]
# bad = alph[15:]
# even = good[::5]
# left = 0
# substrings = []
# for right in range(len(data)):
#     if data[right] in bad:
#         left = right + 1
#         continue
#     while data[left] == "0":
#         left += 1
#     if data[right] in even:
#         substring = data[left:right+1]
#         substrings.append((substring,right))
# ans = max(substrings, key = lambda x: len(x[0]))
# print(ans)

from string import digits, ascii_uppercase
data = "LOCIZQT00795CCAELL"
alph = digits + ascii_uppercase
good = alph[:12]
bad = alph[12:]
even = good[1::2]
left = 0
substrings = []
for right in range(len(data)):
    if data[right] in bad:
        left = right + 1
        continue
    while data[left] == "0" and left < right:
        left += 1
    if data[right] in even:
        substring = data[left:right+1]
        substrings.append((substring, left))
ans = max(substrings, key = lambda x: int(x[0], 12))
print(ans)









