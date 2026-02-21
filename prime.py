lower= int(input("enter your lower number"))
higher=int(input("enyter your higher number"))
print("prime number between ",lower,"and",higher,"are")
for number in range(lower,higher+1):
    if number>1:
        for denominator  in range(2,number):
            if number %denominator==0:
                break
        else:
            print(number)