import random
pl_pos = 1  #玩家位置變數1
com_pos=1 #電腦位置變數

def banmen():
    print(" ●"*(pl_pos-1) + "p" + "● " *(30-pl_pos)+"goal")
    print(" ●"*(com_pos-1)+ "c" + "●" *(30-com_pos)+"goal")
    banmen()
    print("大富翁開始!")#判斷是否抵達終點-3
    
while True: #利用 while true推進-2
    
  #banmen()
 input("plass enter forward")  
 pl_pos=pl_pos+random.randint(1,6)
 if pl_pos > 30:
    pl_pos = 30
 banmen()
 if pl_pos == 30 :
  print("you win !")
  break
 input("plass enter comput forward")

 com_pos= com_pos+random.randint(1,6)
 if com_pos > 30 :
  com_pos = 30
  banmen()
  if com_pos== 30:
    print("comput win")
    break
 
  