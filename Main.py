def add(s):
    if len(s) == 0:
        return 0
    s = s.replace("\n", ",")
    s = s.split(",")
    res = 0
    for i in s:
        number = int(i)
        res += number
    return res
