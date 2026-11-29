def vc_ct(s,i=0):
    return 0 if i==len(s) else vc_ct(s,i+1) + 1 if s[i] in "aeiou" else vc_ct(s,i+1) + 0
print(vc_ct(input("Enter a str: ")))