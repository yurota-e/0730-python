import tkinter
#產生按摩反應
import random
def click_button():
    label["text"]=random.choice([" 大吉"," 中吉" ," 小吉","凶"])
    label.update()
root =tkinter.Tk()
root.title("抽籤遊戲")
root.resizable(False,False)
canvas =tkinter.Canvas(root,width=800,height=600)
canvas.pack()
gazou = tkinter.PhotoImage(file="robot.png")

#顯示圖片
canvas.create_image(400,300,image = gazou)
#配置GUI
label=tkinter.Label(root,text="??", font=("times new roman",120),bg="yellow")
label.place(x=380,y=60)
button=tkinter.Button(root,text="抽抽籤",font=("times new roman",36),command=click_button,fg="blue")
button.place(x=360,y=400)

root.mainloop()