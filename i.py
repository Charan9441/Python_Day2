def changecase(func):
    def myinner():
            return func().upper().strip()
    return myinner()
@changecase
def func():
    return "hello World"
print(func)  # Output: HELLO WORLD