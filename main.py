from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

# Create the main window
window = Tk()
window.title("My Photo Album")
window.geometry("460x300")

# Title label
title = Label(window, text="My Photo Album", fg="white", bg="purple", width=60)
title.pack(pady=10)

# Load image (replace with your image filename)
img_file = Image.open("image.png")  # Example: "photo.jpg"
img_file = img_file.resize((300, 100))
photo = ImageTk.PhotoImage(img_file)

# Display image
pic = Label(window, image=photo)
pic.pack(pady=5)

# Function to show message
def view_message():
    messagebox.showinfo("Great!", "You clicked the photo")

# Button to react
img_btn = Button(
    window,
    text="Click to React",
    bg="red",
    fg="black",
    command=view_message
)
img_btn.pack(pady=5)

# Function to show details
def show_details():
    top = Toplevel(window)
    top.title("Photo Details")
    top.geometry("200x120")

    info = Label(top, text="Taken On: 3 July 2025")
    info.pack(pady=10)

    place = Label(top, text="Location: In my Garden")
    place.pack()

# Details button
details_btn = Button(
    window,
    text="See Details",
    bg="green",
    fg="white",
    command=show_details
)
details_btn.pack(pady=5)

# Run the application
window.mainloop()