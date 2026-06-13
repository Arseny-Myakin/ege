# with open("../files/16333") as f:
#     data = f.readline()
#
# data = data.translate(str.maketrans("QRW124", "aaa000"))
# #список ощибок
# breaks = [0]
#
# for mistake in range(1, len(data)):
#     if data[mistake] == data[mistake - 1]:
#         breaks.append(mistake)
#
# breaks.append(len(data) - 1)
# max_len = 0
# for i in range(1, len(breaks)):
#     distance = breaks[i] - breaks[i - 1]
#     max_len = max(distance, max_len)
# print(max_len)






