s=input("enter line of text")
constants=0
vowels=0
digits=0
for ch in s:
    if ch.lower() in "aeiou":
        vowels+=1
    elif ch.isalpha():
        constants+=1
    elif ch.isdigit():
        digits+=1
print("vowels:{}\nconstants:{}\ndigits:{}".format(vowels,constants,digits))
