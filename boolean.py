#配置勾選按鈕
import tkinter

def check():
    if cval.get()==True:
        print("已勾 選")
    else:
        print("  未勾 選")

root =tkinter.Tk()
root.title("使用勾選按鈕")
root.geometry("400x200")
cval=tkinter.BooleanVar()
cval.set(False)

cbtn =tkinter.Checkbutton(text="勾選按鈕",variable=cval,command=check)
cbtn.pack()
root.mainloop()