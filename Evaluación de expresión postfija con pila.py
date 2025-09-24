def evaluar_postfija(tokens):
    stk = []
    ops = {"+": lambda a,b:a+b, "-": lambda a,b:a-b,
           "*": lambda a,b:a*b, "/": lambda a,b:int(a/b)}
    for t in tokens.split():
        if t in ops:
            b, a = stk.pop(), stk.pop()
            stk.append(ops[t](a, b))
        else:
            stk.append(int(t))
    return stk.pop()

print(evaluar_postfija("5 1 2 + 4 * + 3 -"))  # 14
