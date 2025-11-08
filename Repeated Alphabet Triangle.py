print("_Repeated Alphabet Triangle_")
ch = 65
for i in range(1,6):
    for j in range(i):
        print(chr(ch),end=" ")
    print()
    ch+=1
