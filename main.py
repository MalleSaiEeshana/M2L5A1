word=input("Please enter your word:")
string=word.lower()
char=input("Please enter your character:")
c=char.lower()
i=0
count=0
while (i<len(string)):
    if (string[i]==c):
        count=count+1
    i=i+1
print("Total number of times",char,"has occured",count)