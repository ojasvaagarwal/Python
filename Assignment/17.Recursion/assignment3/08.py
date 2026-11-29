def length(s):
    s0=s.upper()+"e"
    def check(i=0):
        if s0[i]=='e':
            return i
        return check(i+1)
    return check()
    # try:
    #     if s[i]: return length(s,i+1)
    # except IndexError:
    #     return i
print(length(input("Enter a str: ")))