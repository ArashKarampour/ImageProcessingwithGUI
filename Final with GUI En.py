from tkinter import *
from tkinter.filedialog import * #for opening the file
import tkinter.messagebox
def phase1():
    global f2
    global a
    global n
    n = a.get()
    import numpy as np
    from PIL import Image
    m0 = Image.open(f2)#.convert('L')
    m1 = np.asarray(m0)
    #phase 1
    a = int(n/2)
    b = int(n/2)+1
    h = m1.shape[0]
    w = m1.shape[1]
    fil0 = np.ones((n,n))/(n*n)
    m2 = np.empty((h,w))
    for i in range(n-2,h-(n-2)):
        for j in range(n-2,w-(n-2)):
            k = m1[i-a:i+b , j-a:j+b,0]
            m2[i,j] = np.sum(k*fil0)
    #end of the phase 1
    out = Image.fromarray(m2)
    out.show()
    m0.show()
def phase2():
    global f2
    global a
    global n
    n = a.get()   
    import numpy as np
    from PIL import Image
    m0 = Image.open(f2)
    m1 = np.asarray(m0)
    #phase 2
    a = int(n/2)
    b = int(n/2)+1
    h = m1.shape[0]
    w = m1.shape[1]
    fil0 = np.ones((n,n))/(n*n)
    m2 = np.empty((h,w,3))
    for i in range(n-2,h-(n-2)):
        for j in range(n-2,w-(n-2)):
            R = m1[i-a:i+b , j-a:j+b,0]
            m2[i,j,0] = np.sum(R*fil0)
            G = m1[i-a:i+b , j-a:j+b,1]
            m2[i,j,1] = np.sum(G*fil0)
            B = m1[i-a:i+b , j-a:j+b,2]
            m2[i,j,2] = np.sum(B*fil0)
    #end of the phase 2
    out = Image.fromarray(m2.astype('uint8'))
    out.show()
    m0.show()
def phase3():
    global f2
    global a
    global n
    n = a.get()
    import numpy as np
    from PIL import Image
    m0 = Image.open(f2)#.convert('L')
    m1 = np.asarray(m0)
    #phase 3
    h = m1.shape[0]
    w = m1.shape[1]
    m2 = np.empty((n*h,n*w))
    for i in range(0,h):
        for j in range(0,w):
            m2[n*i:(n*i)+n,n*j:(n*j)+n]=m1[i,j,0]
            #m2[n*i:(n*i)+n,n*j:(n*j)+n,1]=m1[i,j,1]
            #m2[n*i:(n*i)+n,n*j:(n*j)+n,2]=m1[i,j,2]
    #end of the phase 3
    out = Image.fromarray(m2.astype('uint8'))
    out.show()
    m0.show()
def phase4():
    global f2
    #Rotating picture's codes
    import numpy as np
    from PIL import Image
    m0 = Image.open(f2)#.convert('L')
    m1 = np.asarray(m0)
    h = m1.shape[0]
    w = m1.shape[1]
    m2 = np.empty((h,w))
    m3=np.empty((2*h,2*w))

    for i in range(h,2*h):
        for j in range(0,w):
            m3[i,j]=m1[i-h,j,0]

    #1
    for i in range(h-1,-1,-1):
        for j in range(0,w):
            m2[(h-1)-i,j]=m1[i,j,0]
    b=m2
    #
    for i in range(0,h):
        for j in range(0,w):
            m3[i,j]=b[i,j]

    #2     
    for i in range(0,h):
        for j in range(w-1,-1,-1):
            m2[i,(w-1)-j]=m1[i,j,0]
    c=m2
    #
    for i in range(h,2*h):
        for j in range(w,2*w):
            m3[i,j]=c[i-h,j-w]

    #3
    for i in range(h-1,-1,-1):
        for j in range(w-1,-1,-1):
            m2[(h-1)-i,(w-1)-j]=m1[i,j,0]
    d=m2
    #
    for i in range(0,h):
        for j in range(w,2*w):
            m3[i,j]=d[i,j-w]
    out=Image.fromarray(m3)
    out.show()
    m0.show()
def phase5():
    global f2
    import numpy as np
    from PIL import Image
    m0 = Image.open(f2)
    m1 = np.asarray(m0)
    m2=m1[:,:,0]*(0.299) + m1[:,:,1]*(0.587) +m1[:,:,2]*(0.114)
    out = Image.fromarray(m2)
    out.show()
    m0.show()   
#new window
def newwin1():
    global win
    global a
    global n
    win = Tk()
    win.geometry('200x100')
    a = IntVar(win)
    entry = Entry(win,textvariable = a)
    entry.pack()
    but = Button(win,text='Apply',command=phase1).pack()
    win.mainloop()
def newwin2():
    global win
    global a
    global n
    win = Tk()
    win.geometry('200x100')
    a = IntVar(win)
    entry = Entry(win,textvariable = a)
    entry.pack()
    but = Button(win,text='Apply',command=phase2).pack()
    win.mainloop()
def newwin3():
    global win
    global a
    global n
    win = Tk()
    win.geometry('200x100')
    a = IntVar(win)
    entry = Entry(win,textvariable = a)
    entry.pack()
    but = Button(win,text='Apply',command=phase3).pack()
    win.mainloop()
###########
root = Tk()
root.title('Image Project')
root.configure(background='green')
root.geometry('550x350')
B = BooleanVar()
B.set(0)
A = B.get()
def warn():
    if A == False:
        tkinter.messagebox.showerror('warning','please first select open file\n and choose your Image')
def fopen():
    global f2
    f1 = askopenfile()
    f2 = f1.name
    B.set(1)
    A = B.get()
    if A == True:
        but1 = Button(root,text="phase1",command=newwin1).place(x=70,y=250)
        but2 = Button(root,text="phase2",command=newwin2).place(x=160,y=250)
        but3 = Button(root,text="phase3",command=newwin3).place(x=250,y=250)
        but4 = Button(root,text="phase4",command=phase4).place(x=340,y=250)
        but5 = Button(root,text="phase5",command=phase5).place(x=430,y=250)    
#Text Labels
L1 = Label(
    root,
    text="Hello\nNotes:\n"
         "1) In the first phase, we blur a black-and-white image.\n"
         "To do this, you must enter an odd number greater than or equal to 3,\n"
         "for example: 3, 5, or 7.",
    bg='lightgreen',
    fg='blue',
    justify=LEFT,
    anchor=NW,
    font='Arial 9 bold'
)
L1.pack(fill=X)

L2 = Label(
    root,
    text="2) In this phase, similar to the first phase, the user enters an odd number,\n"
         "but here the image will be blurred in color.\n"
         "3) In the third phase, we zoom the image (scale it up),\n"
         "and the user must enter 2 or a larger number.",
    bg='lightgreen',
    fg='blue',
    justify=LEFT,
    anchor=NW,
    font='Arial 9 bold'
)
L2.pack(fill=X)

L3 = Label(
    root,
    text="4) In this phase, we apply the Kaleidoscope (dream pipe) filter\n"
         "to a black-and-white image.\n"
         "5) In this phase, a color image will be converted to black and white\n"
         "without using any library.",
    bg='lightgreen',
    fg='blue',
    justify=LEFT,
    anchor=NW,
    font='Arial 9 bold'
)
L3.pack(fill=X)

#End of Text Labels
but0 = Button(text='open file',command=fopen).pack()
but1 = Button(root,text="phase1",command=warn).place(x=70,y=250)
but2 = Button(root,text="phase2",command=warn).place(x=160,y=250)
but3 = Button(root,text="phase3",command=warn).place(x=250,y=250)
but4 = Button(root,text="phase4",command=warn).place(x=340,y=250)
but5 = Button(root,text="phase5",command=warn).place(x=430,y=250)
root.mainloop()






