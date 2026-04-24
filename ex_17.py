def function2(x,divider):
    if divider > int(x**0.5):# перебрали все возможные делители
        return 1
    elif x%divider == 0:
        return 0
    return function2(x,divider+1)  #не больше корня и не является делителем

def function1(x):
    divider = 2
    return function2(x,divider)

print(function1(150))