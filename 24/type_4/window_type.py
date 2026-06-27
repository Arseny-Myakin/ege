data = "abbacadbada"
left = 0
used = set()
max_len = 0
string = ""
for right in range(len(data)):
    while data[right] in used:
        used.remove(data[left])
        left+=1
    used.add(data[right])
    current_len = right - left + 1
    if current_len > max_len:
        max_len = current_len
        string = data[left:right + 1]
print(string, max_len)