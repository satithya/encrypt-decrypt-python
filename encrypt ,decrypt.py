def encrypt(srr,enk):
    return enk.join(srr)
def decrypt(srr,enk):
    return srr.split(enk)
a=input("enter the string :")
b=input ("enter the encrypt:")
ab=encrypt(a,b)
ba=decrypt (ab,b)
print("en",ab)
print ("de",a)
