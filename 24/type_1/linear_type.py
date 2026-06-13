# data = "QRW1Q112424QQ1"
# data = data.translate(str.maketrans("QRW124", "***000"))
# cnt = 1
# max_len = 0
# for i in range(len(data) - 1):
#     if data[i] != data[i-1]:
#        cnt += 1
#        max_len = max(max_len, cnt)
#     else:
#         cnt = 1
# print(max_len)