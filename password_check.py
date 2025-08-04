def word_in_password(s,words):
    for i in range(len(words)):
        full = len(words[i])
        j = 0
        while j < full and j < len(s):
            if words[i][j] != s[j]:
                break
            j += 1
        if j == full:
            return True
    return False
def check_password(s):
    grade = 2
    count = 0
    small = False
    capital = False
    num = False
    chars = False
    word = False
    words = ["password","admin","123456","qwerty","secret"]

    for count in range(len(s)):
        if s[count] >= 'a' and s[count] <= 'z':
            small = True
        elif s[count] >= 'A' and s[count] <= 'Z':
            capital = True
        elif s[count] >= '0' and s[count] <= '9':
            num = True
        else:
            chars = True
        if not word and word_in_password(s[count::],words):
            word = True
    
    if small and capital and num and chars:
        grade += 1
    if not word:
        grade += 1
    if count < 7:
        grade -= 2
    if grade == 1:
        print("the password '"+ s +"' is weak")
    elif grade == 2:
        print("the password '"+ s +"' is mediocre")
    elif grade == 3:
        print("the password '"+ s +"' is strong")
    else:
        print("the password '"+ s +"' is amazing")

    
    

s = "S667vkz6!"
check_password(s)