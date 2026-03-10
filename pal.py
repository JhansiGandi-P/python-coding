
def pal(s):
    if s == s[: : -1]:
        return "palindrome"
    else:
        return "not a palimdrome"

print(pal("test"))