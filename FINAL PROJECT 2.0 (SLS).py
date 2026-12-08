import os
from tkinter import *
from tkinter import messagebox

hotel = "sls_stays.txt"

# ---------------- BOOK ROOM ----------------
def book_gui():
    name = e_name.get()
    room_no = e_room.get()
    rtype = e_type.get()
    stay = e_days.get()

    if name == "" or room_no == "" or rtype == "" or stay == "":
        messagebox.showerror("Error", "All fields are required")
        return

    try:
        stay = int(stay)
    except:
        messagebox.showerror("Error", "Days must be a number")
        return

    if rtype.upper() == "SINGLE":
        rate = 599
    elif rtype.upper() == "DOUBLE":
        rate = 1299
    elif rtype.upper() == "DELUXE":
        rate = 1999
    elif rtype.upper() == "SUITE":
        rate = 2999
    else:
        messagebox.showerror("Error", "Invalid Room Type")
        return

    amount = rate * stay

    f = open(hotel, "a")
    f.write(name + "," + room_no + "," + rtype + "," + str(stay) + "," + str(amount) + "\n")
    f.close()

    messagebox.showinfo("Success", f"Room Booked!\nTotal Bill: ₹{amount}")

    e_name.delete(0, END)
    e_room.delete(0, END)
    e_type.delete(0, END)
    e_days.delete(0, END)


# ---------------- VIEW BOOKINGS ----------------
def check_gui():
    if not os.path.exists(hotel):
        messagebox.showinfo("Bookings", "No bookings available")
        return

    f = open(hotel, "r")
    lines = f.readlines()
    f.close()

    data = ""
    for i in lines:
        if i.strip():
            name, room, rtype, days, bill = i.strip().split(",")
            data += f"Name: {name} | Room: {room} | Type: {rtype} | Days: {days} | Bill: ₹{bill}\n"

    if data == "":
        messagebox.showinfo("Bookings", "No bookings available")
    else:
        messagebox.showinfo("All Bookings", data)


# ---------------- CANCEL BOOKING ----------------
def cancel_gui():
    room_no = e_cancel.get().strip()

    if room_no == "":
        messagebox.showerror("Error", "Enter room number")
        return

    if not os.path.exists(hotel):
        messagebox.showinfo("Cancel", "No bookings available")
        return

    f = open(hotel, "r")
    lines = f.readlines()
    f.close()

    found = False
    f = open(hotel, "w")
    for i in lines:
        if i.strip():
            d = i.strip().split(",")
            if d[1] == room_no:
                found = True
            else:
                f.write(i)
    f.close()

    if found:
        messagebox.showinfo("Cancel", "Booking cancelled successfully")
    else:
        messagebox.showinfo("Cancel", "Booking not found")

    e_cancel.delete(0, END)


# ---------------- GUI WINDOW ----------------
root = Tk()
root.title("SLS Stays - Hotel Management System")
root.geometry("450x500")
root.resizable(False, False)

Label(root, text="SLS STAYS HOTEL", font=("Arial", 18, "bold")).pack(pady=10)

frame = Frame(root)
frame.pack(pady=10)

Label(frame, text="Customer Name").grid(row=0, column=0, sticky=W)
e_name = Entry(frame, width=30)
e_name.grid(row=0, column=1)

Label(frame, text="Room Number").grid(row=1, column=0, sticky=W)
e_room = Entry(frame, width=30)
e_room.grid(row=1, column=1)

Label(frame, text="Room Type").grid(row=2, column=0, sticky=W)
e_type = Entry(frame, width=30)
e_type.grid(row=2, column=1)

Label(frame, text="Stay Days").grid(row=3, column=0, sticky=W)
e_days = Entry(frame, width=30)
e_days.grid(row=3, column=1)

Button(root, text="Book Room", width=25, command=book_gui).pack(pady=5)
Button(root, text="View Bookings", width=25, command=check_gui).pack(pady=5)

Label(root, text="Cancel Booking (Enter Room No)").pack(pady=5)
e_cancel = Entry(root, width=30)
e_cancel.pack()

Button(root, text="Cancel Booking", width=25, command=cancel_gui).pack(pady=5)
Button(root, text="Exit", width=25, command=root.destroy).pack(pady=10)

root.mainloop()
