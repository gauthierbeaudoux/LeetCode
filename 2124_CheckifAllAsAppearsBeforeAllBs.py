

def checkString(s: str) -> bool:
    first_b = False
    for lettre in s:
        if lettre == "b":
            first_b = True
        if first_b and lettre == "a":
            return False
    
    return True
            
            
            
s = "aaabbb"
print(checkString(s))