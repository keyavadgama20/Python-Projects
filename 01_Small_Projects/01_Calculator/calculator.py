# this is going to be our graphical interface library
import tkinter

# setting up our calculator

button_values=[
    ["AC","+/-","%","/"],
    ["7","8","9","x"],
    ["4","5","6","-"],
    ["1","2","3","+"],
    ["0",".","Sqrt","="]
]
right_symbols=["/","x","-","+"]
top_symbols=["AC","+/-","%"]
bottom_symbols=["Sqrt"]

row_count=len(button_values) #5
column_count=len(button_values[0]) #4

#color palate (pastel:Lavender #DCC6F2 Main background, 
#Cotton Candy Pink #FFD6E7 Number buttons
#Baby Blue #C9E7F8 Operator buttons
#Mint Green #D2EFCB Equals button
#Butter Yellow #FFF0C2 Accent buttons)

color_lavender="#DCC6F2"
color_cotton_candy_pink="#FFD6E7"
color_baby_blue="#C9E7F8"
color_mint_green="#D2EFCB"
color_butter_yellow="#FFF0C2"
color_dark_grey="#505050"

#Window Setuppppp !!!

window = tkinter.Tk() #Creats the window
window.title("Pastel Calculator")#title of the window 
window.resizable(False, False) #width and height

# adding the frames

frame=tkinter.Frame(window, width=400, height=600, bg=color_lavender)
label=tkinter.Label(frame, text="0", anchor="e", bg=color_lavender, fg=color_dark_grey, font=("Arial", 30),width=18)

label.grid(row=0,column=0,columnspan=column_count, sticky="ew")

#creating the buttons of the calc
for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]

        # select buttom color
        if value in right_symbols:
            bg_color = color_baby_blue
        elif value in top_symbols:
            bg_color = color_butter_yellow
        elif value == "=":
            bg_color = color_mint_green
        else:
            bg_color = color_cotton_candy_pink

        button = tkinter.Button(frame, text=value,height=1, width=3, font=("Arial", 20),bg=bg_color,fg=color_dark_grey,
                                command=lambda value=value: button_clicked(value))
        button.grid(row=row+1, column=column, sticky="nsew")


frame.pack()

#a and b are oprand values, operator is the operation to be performed
a="0"
operator=None
b=None

def button_clicked(value):
    global right_symbols, top_symbols, a, b, operator, bottom_symbols

    if value in right_symbols:
        if operator is None:
            a=label["text"]
            operator=value
            label["text"]="0"
        else:
            b=label["text"]
            if operator == "/":
                if float(b) == 0:
                    label["text"] = "Error"
                    a = "0"
                    b = None
                    operator = None
                    return
                else:
                    label["text"] = str(float(a) / float(b))
            elif operator=="x":
                label["text"]=str(float(a)*float(b))
            elif operator=="-":
                label["text"]=str(float(a)-float(b))
            elif operator=="+":
                label["text"]=str(float(a)+float(b))
            a = label["text"]
            operator = value
            label["text"] = "0"
    elif value == "=":
        if operator is None:
            a=label["text"]
            operator=value
            label["text"]="0"
        else:
            b=label["text"]
            if operator == "/":
                if float(b) == 0:
                    label["text"] = "Error"
                    a = "0"
                    b = None
                    operator = None
                    return
                else:
                    label["text"] = str(float(a) / float(b))
            elif operator=="x":
                label["text"]=str(float(a)*float(b))
            elif operator=="-":
                label["text"]=str(float(a)-float(b))
            elif operator=="+":
                label["text"]=str(float(a)+float(b))
    elif value in top_symbols:
        if value=="AC":
            label["text"]="0"
            a="0"
            b=None
            operator=None
        elif value=="+/-":
            if label["text"]!="0":
                if label["text"].startswith("-"):
                    label["text"]=label["text"][1:] # remove the negative sign
                else:
                    label["text"]="-"+label["text"]
            else:
                label["text"]="0"
        else: # precentage
            if label["text"]!="0":
                label["text"]=str(float(label["text"])/100)
    elif value in bottom_symbols:
        if value=="Sqrt":
            if label["text"]!="0":
                label["text"]=str(float(label["text"])**0.5)
    else: #digits or decimal point
        if value==".":
            if value not in label["text"]:
                label["text"]+=value
        elif value in "0123456789":
            if label["text"]=="0":
                label["text"]=value# replace 0
            else:
                label["text"]+=value# append digit to the current number

#center the window
window.update() #update window with the new size dimensions
window_width=window.winfo_width()
window_height=window.winfo_height()
screen_width=window.winfo_screenwidth()
screen_height=window.winfo_screenheight()

# Calculate the x and y coordinates to center the window
window_x=int((screen_width/2) - (window_width/2))
window_y=int((screen_height/2) - (window_height/2))

#fromat "(w)*(h)+(x)+(y)"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop()
