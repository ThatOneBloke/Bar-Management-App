from tkinter import *
from tkinter import messagebox
from tkinter.filedialog import *
window = Tk()
window.geometry("800x600")
window.title("address book")
window.config(bg = "grey")

AddressBook = {}

def add():
    value1 = NameEntry.get()
    value2 = PhoneEntry.get()
    value3 = DrinkAmountEntry.get()
    value4 = DrinkTypeEntry.get()
    AddressBook[value1] = (value2, value3, value4)
    List.insert(END, value1)
    NameEntry.delete(0, END)
    PhoneEntry.delete(0, END)
    DrinkAmountEntry.delete(0, END)
    DrinkTypeEntry.delete(0, END)
    messagebox.showinfo("success", "item has been added to list!")

def delete():
    selectedPortion = List.curselection()
    for i in selectedPortion[::-1]:
        List.delete(i)
    
def edit():
    SelectedEntry = List.get(List.curselection())
    ContactInfo = AddressBook[SelectedEntry]
    NameEntry.insert(0, SelectedEntry)
    PhoneEntry.insert(0, ContactInfo[0])
    DrinkAmountEntry.insert(0, ContactInfo[1])
    DrinkTypeEntry.insert(0, ContactInfo[2])

def Save():
    FileOne = asksaveasfile(defaultextension = ".txt")
    for i in List.get(0, END):
        print(i, file = FileOne)
        List.delete(0, END)
    
def open():
    FileOne = askopenfile(title = "open")
    List.delete(0, END)
    items = FileOne.readlines()
    for i in items:
        List.insert(END, i)

def TotalCalculation():
    SelectedEntry = List.get(List.curselection())
    ContactInfo = AddressBook[SelectedEntry]
    Amount = ContactInfo[1]
    Type = ContactInfo[2]
    if Type == "martini":
        Total = int(Amount) * 12.50
    elif Type == "wine":
        Total = int(Amount) * 15.00
    elif Type == "beer":
        Total = int(Amount) * 10.00
    TotalCost.configure(text = "The total of the order is " + str(Total))

heading = Label(window, text = "Bar Management App", bg = "black", fg = "white", font = ("Ariel", 30))
Name = Label(window, text = "Name: ", bg = "black", fg = "white", font = ("Ariel", 10))
Phone = Label(window, text = "Phone Number: ", bg = "black", fg = "white", font = ("Ariel", 10))
DrinkAmount = Label(window, text = "Drink Amount: ", bg = "black", fg = "white", font = ("Ariel", 10))
DrinkType = Label(window, text = "Drink Type: ", bg = "black", fg = "white", font = ("Ariel", 10))
TotalCost = Label(window, text = "", bg = "grey", fg = "black", font = ("Ariel", 10))
NameEntry = Entry(window, width = 30, fg = "red")
PhoneEntry = Entry(window, width = 30, fg = "red")
DrinkAmountEntry = Entry(window, width = 30, fg = "red")
DrinkTypeEntry = Entry(window, width = 30, fg = "red")
AddButton = Button(window, text = "add", bg = "grey", fg = "white", command = add)
EditButton = Button(window, text = "edit", bg = "grey", fg = "white", command = edit)
DeleteButton = Button(window, text = "delete", bg = "grey", fg = "white", command = delete)
TotalButton = Button(window, text = "total cost", bg = "grey", fg = "white", command = TotalCalculation)
SaveButton = Button(window, text = "save", bg = "grey", fg = "white", command = Save)
OpenButton = Button(window, text = "open", bg = "grey", fg = "white", command = open)

List = Listbox(window, width = 50, height = 20)
heading.place(x = 50, y = 10)
Name.place(x = 360, y = 70)
Phone.place(x = 360, y = 140)
DrinkAmount.place(x = 360, y = 210)
DrinkType.place(x = 360, y = 280)
TotalCost.place(x = 50, y = 465)
NameEntry.place(x = 480, y = 71)
PhoneEntry.place(x = 480, y = 141)
DrinkAmountEntry.place(x = 480, y = 211)
DrinkTypeEntry.place(x = 480, y = 282)
List.place(x = 50, y = 70)
AddButton.place(x = 460, y = 415)
EditButton.place(x = 500, y = 415)
DeleteButton.place(x = 50, y = 415)
TotalButton.place(x = 50, y = 445)
SaveButton.place(x = 180, y = 415)
OpenButton.place(x = 318, y = 415)

window.mainloop()