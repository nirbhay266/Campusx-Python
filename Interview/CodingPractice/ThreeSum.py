param_1 = [2,7,11,15,5,6,7,8,9,10]
param_2 = 35
def three_sum(param_1,param_2):
    for i in range(len(param_1)-2):
        for j in range(i+1,len(param_1)-1):
            for k in range(j+1,len(param_1)):
                if param_1[i]+param_1[j]+param_1[k]==param_2:
                    print(param_1[i],param_1[j],param_1[k],"==> ",param_2)


three_sum(param_1,param_2)