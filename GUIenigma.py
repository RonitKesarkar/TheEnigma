import tkinter as tk
from tkinter import ttk

def click_button1():
    refer=['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    alpha=['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    rotor1=['U', 'J', 'X', 'A', 'T', 'D', 'B', 'P', 'Q', 'C', 'S', 'I', 'Y', 'E', 'N', 'H', 'R', 'M', 'Z', 'F', 'W', 'G', 'L', 'V', 'K', 'O']
    rotor2=['P', 'A', 'Q', 'O', 'Y', 'N', 'R', 'B', 'M', 'S', 'D', 'L', 'C', 'K', 'T', 'E', 'J', 'U', 'Z', 'X', 'F', 'G', 'V', 'H', 'I', 'W']
    rotor3=['M', 'O', 'U', 'E', 'W', 'L', 'N', 'Q', 'A', 'B', 'P', 'C', 'K', 'Y', 'J', 'Z', 'R', 'D', 'I', 'X', 'S', 'H', 'V', 'F', 'T', 'G']
    rotor4=['H', 'M', 'O', 'G', 'Q', 'S', 'I', 'W', 'Y', 'Z', 'F', 'V', 'E', 'X', 'J', 'U', 'D', 'T', 'R', 'C', 'K', 'P', 'N', 'B', 'L', 'A']
    rotor5=['F', 'Y', 'N', 'J', 'X', 'C', 'Z', 'I', 'W', 'D', 'B', 'T', 'H', 'U', 'K', 'V', 'A', 'R', 'G', 'S', 'L', 'Q', 'P', 'O', 'M', 'E']
    ref1=['I', 'Z', 'P', 'A', 'U', 'F', 'L', 'C', 'X', 'S', 'V', 'E', 'M']
    ref2=['Q', 'G', 'O', 'H', 'Y', 'N', 'B', 'T', 'K', 'W', 'D', 'J', 'R']
    count1=0
    count2=0
    rotors=[rotor1,rotor2,rotor3,rotor4,rotor5]

    pairs=[]
    pairs.append(pair1.get())
    pairs.append(pair2.get())
    pairs.append(pair3.get())
    pairs.append(pair4.get())
    pairs.append(pair5.get())
    pairs.append(pair6.get())
    pairs.append(pair7.get())
    pairs.append(pair8.get())
    pairs.append(pair9.get())
    pairs.append(pair10.get())

    for pair in pairs:
        if pair=="":
            continue
        else:
            exc=pair.upper()
            exclist=[str(i) for i in (exc)]
            for i in range(26):
                if alpha[i]==exclist[0]:
                    for j in range(26):
                        if alpha[j]==exclist[1]:
                            temp=alpha[i]
                            alpha[i]=alpha[j]
                            alpha[j]=temp
                            break
                    break
    
    temp=int(combo1.get())
    temp=temp-1
    for i in range(5):
        if temp==i:
            r1=rotors[i]
            break
    temp=int(combo2.get())
    temp=temp-1
    for i in range(5):
        if temp==i:
            r2=rotors[i]
            break
    temp=int(combo3.get())
    temp=temp-1
    for i in range(5):
        if temp==i:
            r3=rotors[i]
            break

    c1=int(set1.get())
    c1=c1-1
    for i in range(c1):
        temp=r1[0]
        for i in range(25):
            r1[i]=r1[i+1]
        r1[25]=temp
    c2=int(set2.get())
    c2=c2-1
    for i in range(c2):
        temp=r2[0]
        for i in range(25):
            r2[i]=r2[i+1]
        r2[25]=temp
    c3=int(set3.get())
    c3=c3-1
    for i in range(c3):
        temp=r3[0]
        for i in range(25):
            r3[i]=r3[i+1]
        r3[25]=temp

    text=message.get()
    text=text.upper()
    text=[str(i) for i in (text)]

    for j in range(len(text)):
        for i in range(26):
            if text[j]==alpha[i]:
                text[j]=refer[i]
                break

    for j in range(len(text)):
        letter=text[j]
        
        count1=count1+1
        temp=r1[0]
        for i in range(25):
            r1[i]=r1[i+1]
        r1[25]=temp
        if count1%26==0:
            count2=count2+1
            temp=r2[0]
            for i in range(25):
                r2[i]=r2[i+1]
            r2[25]=temp
            if count2%26==0:
                temp=r3[0]
                for i in range(25):
                    r3[i]=r3[i+1]
                r3[25]=temp
                
        for i in range(26):
            if letter==refer[i]:
                letter=r1[i]
                break
        for i in range(26):
            if letter==refer[i]:
                letter=r2[i]
                break
        for i in range(26):
            if letter==refer[i]:
                letter=r3[i]
                break
        
        if letter in ref1:
            for i in range(13):
                if letter==ref1[i]:
                    letter=ref2[i]
                    break
        else:
            for i in range(13):
                if letter==ref2[i]:
                    letter=ref1[i]
                    break

        for i in range(26):
            if letter==r3[i]:
                letter=refer[i]
                break
        for i in range(26):
            if letter==r2[i]:
                letter=refer[i]
                break
        for i in range(26):
            if letter==r1[i]:
                letter=refer[i]
                break
        text[j]=letter

    for j in range(len(text)):
        for i in range(26):
            if text[j]==refer[i]:
                text[j]=alpha[i]
                break

    str1=""
    for i in text:
        str1=str1+i
        
    code.set(str1)
        
def click_button2():
    message.set("")
    code.set("")

root = tk.Tk()
root.title("Enigma Secure Messenger")
root.geometry("950x700")
root.configure(bg="#1b1f24")

# Center container
frame = tk.Frame(root, bg="#1b1f24")
frame.place(relx=0.5, rely=0.5, anchor="center")

# Title
tk.Label(
    frame,
    text="ENIGMA MACHINE",
    font=("Consolas", 20, "bold"),
    bg="#1b1f24",
    fg="#00ff88"
).pack(pady=(0, 25))

# ============================
# ROTOR SECTION
# ============================
tk.Label(
    frame,
    text="Choose Rotors",
    font=("Arial", 10, "bold"),
    bg="#1b1f24",
    fg="white"
).pack()

rotorCombo = tk.Frame(frame, bg="#1b1f24")
rotorCombo.pack(pady=8)

combo1 = tk.StringVar()
combo2 = tk.StringVar()
combo3 = tk.StringVar()

ttk.Combobox(rotorCombo, textvariable=combo1, values=(1,2,3,4,5), width=4).grid(row=0, column=0, padx=8)
ttk.Combobox(rotorCombo, textvariable=combo2, values=(1,2,3,4,5), width=4).grid(row=0, column=1, padx=8)
ttk.Combobox(rotorCombo, textvariable=combo3, values=(1,2,3,4,5), width=4).grid(row=0, column=2, padx=8)

# ============================
# POSITION SECTION
# ============================
tk.Label(
    frame,
    text="Rotor Positions",
    font=("Arial", 10, "bold"),
    bg="#1b1f24",
    fg="white"
).pack(pady=(12,0))

rotorSet = tk.Frame(frame, bg="#1b1f24")
rotorSet.pack(pady=8)

set1 = tk.StringVar()
set2 = tk.StringVar()
set3 = tk.StringVar()

positions = tuple(range(1,27))

ttk.Combobox(rotorSet, textvariable=set1, values=positions, width=4).grid(row=0, column=0, padx=8)
ttk.Combobox(rotorSet, textvariable=set2, values=positions, width=4).grid(row=0, column=1, padx=8)
ttk.Combobox(rotorSet, textvariable=set3, values=positions, width=4).grid(row=0, column=2, padx=8)

# ============================
# PLUGBOARD
# ============================
tk.Label(
    frame,
    text="Plugboard Pairs",
    font=("Arial", 10, "bold"),
    bg="#1b1f24",
    fg="white"
).pack(pady=(15,0))

switches = tk.Frame(frame, bg="#1b1f24")
switches.pack(pady=8)

pair_vars = []

for i in range(10):
    var = tk.StringVar()
    pair_vars.append(var)

    tk.Entry(
        switches,
        width=4,
        textvariable=var,
        justify="center",
        font=("Consolas", 9),
        bg="#101418",
        fg="#00ff88",
        insertbackground="white"
    ).grid(
        row=i//5,
        column=i%5,
        padx=4,
        pady=4
    )

pair1, pair2, pair3, pair4, pair5, pair6, pair7, pair8, pair9, pair10 = pair_vars

# ============================
# BUTTONS
# ============================
buttonFrame = tk.Frame(frame, bg="#1b1f24")
buttonFrame.pack(pady=20)

tk.Button(
    buttonFrame,
    text="Encrypt / Decrypt",
    command=click_button1,
    bg="#00aa66",
    fg="white",
    width=16
).grid(row=0, column=0, padx=8)

tk.Button(
    buttonFrame,
    text="Clear",
    command=click_button2,
    bg="#aa3333",
    fg="white",
    width=10
).grid(row=0, column=1, padx=8)

# ============================
# MESSAGE
# ============================
tk.Label(
    frame,
    text="Message",
    font=("Arial", 10, "bold"),
    bg="#1b1f24",
    fg="white"
).pack()

message = tk.StringVar()

tk.Entry(
    frame,
    width=70,
    textvariable=message,
    font=("Consolas", 11),
    bg="#101418",
    fg="#00ff88",
    insertbackground="white"
).pack(pady=8)

# ============================
# OUTPUT
# ============================
tk.Label(
    frame,
    text="Encrypted Message",
    font=("Arial", 10, "bold"),
    bg="#1b1f24",
    fg="white"
).pack()

code = tk.StringVar()

tk.Entry(
    frame,
    width=70,
    textvariable=code,
    state="readonly",
    font=("Consolas", 11),
    readonlybackground="#101418",
    fg="#ffd166"
).pack(pady=8)

root.mainloop()