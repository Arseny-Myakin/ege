# from string import digits, ascii_uppercase,printable
# alph = digits + ascii_uppercase
# print(alph[:22])
# print(printable[:16])
# from string import digits, ascii_uppercase
# data = "XZ1234AZZ1234AAZZ"
# alph = digits + ascii_uppercase
# good = alph[:16]
# bad = alph[16:]
# cnt = max_len = 0
# for i in range(len(data)):
#     if data[i] in good:
#         cnt += 1
#     else:
#         cnt = 0
#     max_len = max(max_len,cnt)
# print(max_len)

# from string import digits, ascii_uppercase
# data = "LOCIZQT00795CCAELL"
# alph = digits + ascii_uppercase
# good = alph[:15]
# bad = alph[15:]
# even = good[::5]
# cnt = 0
# max_len = 0
# index = 0
# for i in range(len(data)):
#     if cnt == 0 and data[i] == "0":
#         continue
#     if data[i] in good:
#         cnt += 1
#     else:
#         cnt = 0
#     if data[i] in even and max_len < cnt:
#         max_len = cnt
#         index = i
# print(max_len, index)


