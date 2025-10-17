from tkinter import *
root=Tk()
root.title("planet Encyclopedia")
root.geometry("500x500")
root.configure(background="lightblue")

lable_planet=Label(root, text="Planet : ", bg="lightblue")
lable_planet_name=Label(root,font=("courier",18,"bold"),bg="lightblue")
lable_planet_image=Label(root,bg="gold2",highlightthickness=5,borderwidth=2,relief=SOLID)
lable_planet_gravity_radius=Label(root,font=("courier",10,"bold"),bg="lightblue")
lable_planet_info=Label(root,font=("courier",10,"bold"),bg="lightblue",wraplength=500)

def PlanetInfo():
    print("hi")

btn=Button(root,text="Show Planet Info", command=PlanetInfo)
btn.place(relx=0.5,rely=0.18, anchor=CENTER)

lable_planet.place(relx=0.2,rely=0.1, anchor=CENTER)
lable_planet_name.place(relx=0.5,rely=0.25,anchor=CENTER)
lable_planet_image.place(relx=0.5,rely=0.5,anchor=CENTER)
lable_planet_gravity_radius.place(relx=0.5, rely=0.8, anchor=CENTER)
lable_planet_info.place(relx=0.5, rely=0.9, anchor=CENTER)

root.mainloop()
