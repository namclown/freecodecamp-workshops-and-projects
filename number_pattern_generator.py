def number_pattern(n):
    if type(n) is not int:
        return "Argument must be an integer value."
    elif n <= 0:
        return "Argument must be an integer greater than 0."
    numbers = ""
    for i in range (1, n+1):
        numbers += " " + str(i)
    return numbers.strip()
