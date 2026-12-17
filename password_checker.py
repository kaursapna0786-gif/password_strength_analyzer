import getpass
print("=" * 45)
print("password strength analyzer")
print('=' * 45)
print("welcome!check your password strength")
print("=" * 45)
print("your password will not be saved")
print("=============================")
print("password strength analyzer")
print("=============================")
password=getpass.getpass("enter your password= ")
print("your password has been received!")
print("thank you for using password analyzer")
length=len(password)
print("password length=",length)
if length >= 8:
    print("good!password length is acceptble.")
else:
    print("weak!password should contain atleast 8 characters.")
capital_letters = any(char.isupper()for char in password)
lower_letters = any(char.islower()for char in password)
digits = any(char.isdigit() for char in password)
special_characters = any(char in "@#$!%&*" for char in password)
print("capital letters=",capital_letters)
print("lower letters=",lower_letters)
print("digits=",digits)
print("special symbols=",special_characters)
score = sum([capital_letters,lower_letters,digits,special_characters])
print("your password score",score,"/4")
if length >= 12 and score == 4:
    print("password strength=,strong")
elif length >= 8 and score >=3:
    print("password strength=,Medium")
else:
    print("password strength=,weak")
percentage = (score/4) * 100
print("password score=",score,"/4")
print("password percentage",percentage)
print("\n--- password improvement tips ---")
if length < 12:
    print("use atleast 12 characters")
if not capital_letters:
    print("use atleast 1 capital letters")
if not lower_letters:
    print("use small letters")
if not digits:
    print("add atleast any 1 no. from 0-9")
if not special_characters:
    print("add atleast any 1 special character")
if length >= 12 and score == 4:
    print("excellent")
else:
    print("requires changes")
print("=" * 45)
print("analysis completed")
print("=" * 45)
print("thank u for using password anayzer!")
