def veci_broj(a, b):
    if a > b:
        return a
    elif a == b:
        return a
    else:
        return b

prvi = 5
drugi = 2
if prvi == drugi:
    print("Brojevi su jednaki")
else:
    print(veci_broj(5, 2))