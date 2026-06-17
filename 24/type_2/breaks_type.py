# #задание 2416
# with open("../files/2416") as f:
#     data = f.readline()
#
# chars = "AE"
# i = 0
# breaks = [0]
# while i < len(data) - 1:
#     if data[i] in chars and data[i+1] not in chars:
#         i += 2
#     else:
#         i+=1
#         breaks.append(i)
# breaks.append(len(data)-1)
#
# max_len = 0
# for i in range(1, len(breaks)):
#     distance = breaks[i] - breaks[i-1] - 1
#     max_len = max(max_len, distance)
# print(max_len // 2)


# data = "KKLMNNNNLLLKLMNKLMNKLMNNMM"
# next_char = {
#     "K":"L",
#     "L":"M",
#     "M":"N",
#     "N":"K"
# }
#
# breaks = [0]
# max_len = 0
#
# for i in range(len(data) - 1):
#     if next_char[data[i]] != data[i+1]:
#         breaks.append(i)
# max_len = 0
# for i in range(1, len(breaks)):
#     distance = breaks[i] - breaks[i-1]
#     max_len = max(max_len, distance)
# print(max_len)

# data = "2AAAAAA416BB87"
#
# max_len = 0
# current = 0
# breaks = [0]
# evens = "02468"
# i = 0
# while i < len(data):
#     if data[i] in evens and data[i+1].isalpha():
#         j = i + 1
#         breaks.append(j)
#         while j < len(data) and data[j] == data[i+1]:
#             j += 1
#         if data[j] in evens:
#             breaks.append(j)
#         i=j
#     else:
#         i+=1
# breaks.append(len(data)-1)
# for i in range(1, len(breaks)):
#     distance = breaks[i] - breaks[i - 1]
#     max_len = max(max_len, distance)
# print(max_len)

# data = "NPOPNOPNONPONNOPPNOP"
# max_len = 0
# cnt = 1
# q="NPO"
# w="PNO"
# i = 0
# breaks =[0]
# while i<len(data)-1:
#     if data[i]+data[i+1]+data[i+2]!=q or data[i]+data[i+1]+data[i+2]!=w:
#         breaks.append(i)
#     for i in range(1, len(breaks)):
#         distance = breaks[i]-breaks[i-1]
#         max_len = max(max_len, distance)
# print(max_len)

