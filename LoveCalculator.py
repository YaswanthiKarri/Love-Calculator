print("Welcome to the Love Calculator")
name1=input("Enter the name : ")
name2=input("Enter the name : ")
name3=(name1+name2).lower()
t=name3.count("t")
r=name3.count("r")
u=name3.count("u")
e=name3.count("e")
true=t+r+u+e

l=name3.count("l")
o=name3.count("o")
v=name3.count("v")
e=name3.count("e")
love=l+o+v+e
score=int(str(true)+str(love))
print(f" your score is {score}")
if score <30:
    print("You are like coke and mentos")
elif score >=40 and score <=60:
    print("You are Perfect match")
else:
    print("Your love is Strong")