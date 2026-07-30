import tkinter
def click_btn():
    button["text"]="push button"

root = tkinter.Tk()
root.title("first one buttom")
root.geometry("800x600")
button =tkinter.Button(root,text="字串THIS HELLO button ",
                       font= ("system",24), command=click_btn)
button.place(x=200,y=100)
root.mainloop()