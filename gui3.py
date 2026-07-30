#輸出評估

import tkinter
kekka=[
 "1喜歡高處"
    "2看到球就想玩"
    "3喜歡高處"
    "4 喜歡高處 "
    "5 喜歡高處   "
    "6 喜歡高處 "
    "7  喜歡高處  "
]



def cleck_btn():
   pts =0
   for i in range(7):
      if bvar[i].get()==True:
         pts=pts+1
   nekodo=int(100*pts/7)      
   text.delete("1.0",tkinter.END)
   text.insert("1.0","<診斷結果>\n貓咪相似度是"+str(nekodo) +"喲。\n")


root=tkinter.Tk()
root.title("貓咪相似度診斷程式")    
root.resizable(False,False)
canvas=tkinter.Canvas(root,width=800,height=600)
canvas.pack()
gazou=tkinter.PhotoImage(file="robot.png")
canvas.create_image(400,300,image=gazou)
button=tkinter.Button(text="診斷",font=("Times New Roman",32),bg="lightgreen",command=cleck_btn)
button.place(x=400,y=480)
text=tkinter.Text(width=40,height=5,font=("Times New Roman",16))
text.place(x=320,y=30)
#配置多個勾選按鈕
bvar=[None]*7
cbtn =[None]*7
ITEM=[
    "1喜歡高處"
    "2看到球就想玩"
    "3喜歡高處"
    "4 喜歡高處 "
    "5 喜歡高處   "
    "6 喜歡高處 "
    "7  喜歡高處  "
]
for i in range(7):
   bvar[i]=tkinter.BooleanVar()
   bvar[i].set(False)
   cbtn[i]=tkinter.Checkbutton(text=ITEM,font=("Times New Roman",12),variable=bvar[i],bg="#dfe")
   cbtn[i].place(x=400,y=160+40*i)


root.mainloop()