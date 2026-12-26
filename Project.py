li=[1,2,3,4,5,6,7,8,9]
wins=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
Player='X'
flag=0
count=0
while True:
    print("\t\n TIC TOC TOE")
    print(f"\t\n{li[0]}|{li[1]}|{li[2]}")
    print("\t\n-----------------------")
    print(f"\t\n{li[3]}|{li[4]}|{li[5]}")
    print("\t\n-----------------------")
    print(f"\t\n{li[6]}|{li[7]}|{li[8]}")
    if flag==1:
        break
    if count==9:
        print("\t\n Match Ties")
        break
    ch=int(input(f"\n Enter the {Player} Trun:"))
    if ch in li:
        li[ch-1]=Player
        count=count+1
        for a,b,c in wins:
            if li[a]==li[b]==li[c]:
                print(f"Player {Player} Wins the match")
                flag=1
        if Player=='X':
            Player='O'
        else:
             Player='X'
    else:
        print("\n No cheating")
