import random 
import string
import re

num=int(input("length of password:"))
symbols=["@","#","$","_","&"]
password=[]

def savepass(pass1):
  try:
    filename="password.txt"
    file=open(filename,"w")
    file.write(pass1)
  except Exception as e:
    print(f"Unexpected error occured:{e}")
  else:
    print("Password saved in", filename)

def checkpass(pass1):
  score=0
  if len(pass1)>=8:
    score+=1
  if re.search(r'\d+',pass1):
    score+=1  
  if re.search(r'[A-Z]',pass1):
    score+=1
  if re.search(r'[a-z]', pass1):
    score+=1
  
  if score==4:
    print("💪 Strong password!!")
  elif(score>1):
    print("😐 Average password")
  else:
    print("⚠️ WEAK AAHH PASSWORD")

if num>=8:
  password.append(random.choice(string.ascii_letters))
  password.append(str(random.randint(0,9)))
  password.append(random.choice(symbols))
  
  for i in range(0,num-3):
    choice=random.randint(0,2)
    if choice==0:
      password.append(random.choice(string.ascii_letters))
    elif choice==1:
      password.append(str(random.randint(0,9)))
    else:
      password.append(random.choice(symbols))
      
  print("Your new password is:")
  result="".join(password)
  print(result)
  savepass(result)
  checkpass(result)
  
else:
  print("Password can't be less than 8 characters")  
