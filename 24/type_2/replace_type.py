# #задание 2416
# data = "AABECAEABECADA"
#
# pairs = ["AB", "AC", "AD", "EB", "EC", "ED"]
# for pair in pairs:
#     data = data.replace(pair, "*")
# data = data.translate(str.maketrans("ABCDE", "     "))
# data = data.split()
# max_len = len(max(data, key=len))
# print(max_len)
import string

#задание 2405
####не правильно
# with open("../files/2405") as f:
#     data = f.readline()
# # data = "KKLMNNNNLLLKLMNKLMNKLMNNMM"
#
# data = data.replace("KLMN","*")
#
# data = data.translate(str.maketrans("KLMN","    "))
# data = data.split()
# print(len(max(data, key=len)))

#7272
data = "CBAABABCBAAABCBBAB"
data = data.replace("AB", "*")
data = data.replace("CB", "*")
data = data.translate(str.maketrans("ABC", "   "))
data = data.split()
max_len = len(max(data, key=len))
print(max_len)