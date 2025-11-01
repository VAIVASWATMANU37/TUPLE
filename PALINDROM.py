def GTR(NISMO):
    VR38_DETT= len(NISMO)-1
    HICASxATTTESA=0
    while (HICASxATTTESA>VR38_DETT):
        if (NISMO[HICASxATTTESA]!=NISMO[VR38_DETT]):
            return False
        HICASxATTTESA+=1
        VR38_DETT-=1
    return True
NISMO =(3,9,22,6,3)
if (GTR(NISMO)):
    print("IT'S A PALINDROM!!!")
else:
    print("IT'S NOT A PALINDROM!!!")