word= input("enter your word")
character=input("enter the character you want to search ")
count=0
for t in word:
    if t==character:
        count=count+1
print("frequency =",count)