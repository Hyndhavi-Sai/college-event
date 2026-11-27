def register(s, r):
    if r < s:
        return "Success"
    return "Event Full"


print(register(50, 30))
print(register(50, 50))