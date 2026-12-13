
def replaceDigits(s: str) -> str:
    result = ""
    for i in range(len(s)):
        if i % 2 == 0:
            prev = s[i]
            result += s[i]
            
        else:
            result += chr((ord(prev) + int(s[i])) % ord("a") + ord("a"))
            
            
    return result



s = "a1c1e1"
print(replaceDigits(s))