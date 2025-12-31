def encrypt(s):
    s=s[::1]
    char=list(s)
    for i in range(0,len(char)-1,2):
     char[i],char[i+1]=char[i+1],char[i]
    return "".join(char)

def decrypt(text):
    char=list(text)
    for i in range(0,len(char)-1,2):
        char[i],char[i+1]=char[i+1],char[i]
    text="".join(char)[::-1]
    return text
s=input("Enter a string:")
encrypted=encrypt(s)
decrypted=decrypt(encrypted)
print(encrypted)
print(decrypted)