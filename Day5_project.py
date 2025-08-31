import random
print("Welcome I'm here for Generating a strong pass. for you")
a=int(input("How many capital letters you wnat in pass.:"))
b=int(input("How many small letters you wnat in pass.:"))
c=int(input("How many numbers you wnat in pass.:"))
d=int(input("How many special characters you wnat in pass.:"))
capital="A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z"
capital1=capital.split(",")
small="a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z"
small1=small.split(",")
special="!,@,$,%,&,?"
special1=special.split(",")
string1=""

for e in range(1,a+1):
    cap=random.choice(capital1)
    string1+=str(cap)
for f in range(1,b+1):
    sml=random.choice(small1)
    string1+=str(sml)
for g in range(1,c+1):
    nm=random.randint(0,10)
    string1+=str(nm)
for h in range(1,d+1):
    sp=random.choice(special1)
    string1+=str(sp)
print("Your strong Password Suggested by me is:")
print(string1)