def whatShouldThisFunctionBeCalled(data, val):
    i = 0
    result = False
    while i < len(data):
        if data[i] == val:
            result = True
            return result
        i += 1
    return result
print(whatShouldThisFunctionBeCalled([-2, 8, 2, -5, 9], 6))
