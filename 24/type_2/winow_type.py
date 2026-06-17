# # #задание 2416
# # data = "AABECAEABECADA"
# # chars = "AE"
# # left = right = 0
# # max_len = 0
# # while right < len(data) - 1:
# #         if data[right] in chars and data[right + 1] not in chars:
# #             right += 2
# #             current_len = (right - left) // 2
# #             max_len = max(max_len, current_len)
# #         else:
# #             right += 1
# #             left = right
# # print(max_len)
# #
#
#
# data = "KKLMNNNNLLLKLMNKLMNKLMNNMM"
# next_char = {
#     "K":"L",
#     "L":"M",
#     "M":"N",
#     "N":"K"
# }
#
# left = 0
# max_len = 0
# for right in range(len(data) - 1):
#     if next_char[data[right]] != data[right+1]:
#         left = right
#     lenght = right - left + 1
#     max_len = max(max_len, lenght)
# print(max_len)



# Текстовый файл состоит из десятичных цифр и заглавных букв латинского алфавита.
# Определите в прилагаемом файле последовательность из максимального количества
# идущих подряд одинаковых букв, начинающуюся и заканчивающуюся чётной цифрой,
# не содержащую других букв, кроме повторяющихся, не содержащую цифр, кроме
# первой и последней. В ответе запишите число — количество символов в найденной
# последовательности.
#одинаковые буквы с первой и последней цифрой четной
# data = "2AAAA416BB87"


#2AA4


# max_len = 0
# current = 0
# evens = "02468"
# for i in range(len(data)):
#     if data[i] in evens and data[i + 1].isalpha():
#         j = i + 1
#
#         while j < len(data) and data[j] == data[i + 1]:
#             j += 1
#         if data[j] in evens:
#             lenght =  j - i + 1
#             max_len = max(max_len,lenght)
#         i = j
# print(max_len)



# data = "NPOPNOPNOPNOPNOPNONNOPPNOP"
# max_len = 0
# cnt = 1
# q="NPO"
# w="PNO"
# right = 0
# left = 0
# while right<len(data)-1:
#     if data[right]+data[right+1]+data[right+2]==q or data[right]+data[right+1]+data[right+2]==w:
#         right+=3
#         left = right
#         cnt += 1
#     else:
#         right += 1
#         left = right
# max_len = max(max_len,cnt) // 2 + 1
# print(max_len)