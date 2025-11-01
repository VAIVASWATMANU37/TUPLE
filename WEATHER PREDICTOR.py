WANKEL=(0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,1,0,0)
SR20_VTECH=0
RB26DETT=0
for i in range(0,17):
    if(WANKEL [i]) == 0:
        RB26DETT+=1
    else:
        SR20_VTECH+=1
if (SR20_VTECH > RB26DETT):
    print("IT WILL BE SUNNY!!!")
else:
    print("IT WILL BE RAINY!!!")