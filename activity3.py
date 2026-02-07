def OnSquareTime(n):
    iteration=0
    for i in range(0,n):
        for j in range(0,n):
            print("+",end="")
            iteration+=1
        print("")
    print("\n When n is ",n,"Iterations =",iteration,"\n")

OnSquareTime(5)
OnSquareTime(4)
OnSquareTime(3)

print("\n With every 'n' the time takane equals n^2")
print("O(n^2)")