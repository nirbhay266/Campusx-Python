for num in range(1,1001):
    temp=num
    count=0
    total=0
    while temp>0:
        count+=1
        temp//=10

    temo=num
    while temo>0:
        digit=temo%10
        total+=digit**count
        temo//=10

    if total==num:
        print("Armstrong number:",num)
  