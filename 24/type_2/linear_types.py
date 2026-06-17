# #задание 2416
# data = "AABECAEABECADA"
# chars = "AE"
# i = 0
# cnt = 0
# max_len = 0
# while i < len(data) - 1:
#     if data[i] in chars and data[i+1] not in chars:
#         i += 2
#         cnt += 1
#         max_len = max(cnt, max_len)
#     else:
#         i += 1
#         cnt = 0
# print(max_len)

#задача 2405
# with open("../files/2405") as f:
#      data = f.readline()
# #data = "KKLMNNNNLLLKLMNKLMNKLMNNMM"
# next_char = {
#     "K":"L",
#     "L":"M",
#     "M":"N",
#     "N":"K"
# }
# cnt = 1
# max_len = 0
# for i in range(len(data) - 1):
#     if next_char[data[i]] == data[i+1]:
#         cnt += 1
#         max_len = max(max_len,cnt)
#     else:
#         cnt = 1
# print(max_len)

# data = "2AAAAAA416BB87"
#
# max_len = 0
# current = 0
# evens = "02468"
# for i in range(len(data)):
#     if data[i] in evens and data[i+1].isalpha():
#         j = i + 1
#         while j < len(data) and data[j] == data[i+1]:
#             j += 1
#         if data[j] in evens:
#             lenght = j - i + 1
#             max_len = max(max_len, lenght)
# print(max_len)


data = "CBAABABCBAAABCBBAB"
pairs = ["AB", "CB"]
i = 0
cnt = 0
max_len = 0
while i < len(data)-1:
    if data[i] + data[i+1] in pairs:
        cnt += 1
        i += 2
        max_len = max(max_len, cnt)
    else:
        i += 1
        cnt = 0
print(max_len)
