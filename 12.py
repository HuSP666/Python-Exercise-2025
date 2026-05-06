def check_number(num):
    try:
        int(num)
        return "整数"
    except ValueError:
        pass

    try:
        float(num)
        return "浮点数"
    except ValueError:
        pass

    try:
        complex(num)
        return "复数"
    except ValueError:
        return "不是数字"

print(check_number("3"))
print(check_number("6.56"))
print(check_number("6.353.5"))
print(check_number("1+2j"))
print(check_number("abc"))
