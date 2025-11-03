mark=int(input("Enter your mark: "))
if (mark> 91 and mark <=100):
    print(" Your Grade is A+")
elif (mark> 81 and mark <=91):
    print(" Your Grade is A")
elif (mark> 71 and mark <=81):
    print(" Your Grade is B+")
elif (mark> 61 and mark <=71):
    print(" Your Grade is B")
elif (mark> 51 and mark <=61):
    print(" Your Grade is C+")
elif (mark> 41 and mark <=51):
    print(" Your Grade is C")
elif (mark> 33 and mark <=41):
    print(" Your Grade is D")
elif (mark>=0 and mark <=33):
    print(" Your Grade is F")
else:
    print(" Invalid Mark")
