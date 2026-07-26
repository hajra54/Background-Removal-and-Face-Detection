# pip install rembg opencv-python numpy pillow

import cv2
from rembg import remove
from tkinter import Tk, filedialog, Canvas, Frame, Label, Button, simpledialog, Scrollbar, messagebox, Toplevel, Entry, StringVar
from PIL import Image, ImageTk, ImageDraw, ImageFont
import numpy as np

# Face detector
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

img_cv = None
processed_images = {}
image_labels = {}
backup_images = {}

# ================ Functions ================

def upload_image():
    global img_cv
    path = filedialog.askopenfilename(filetypes=[("Image files","*.jpg *.jpeg *.png")])
    if not path: return
    img_cv = cv2.imread(path)
    if img_cv is None: return
    process_all()

def save_image(title):
    if title in processed_images:
        img = processed_images[title]
        path = filedialog.asksaveasfilename(defaultextension=".png", initialfile=title, filetypes=[("PNG files","*.png")])
        if path:
            cv2.imwrite(path, cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR))

def crop_image(title):
    if title not in processed_images:
        return
    
    img = processed_images[title]
    
    # Create crop window
    crop_win = Toplevel()
    crop_win.title(f"Crop - {title}")
    crop_win.configure(bg="#F0F2F5")
    
    # Display image with coordinates
    canvas_crop = Canvas(crop_win, bg="white", highlightthickness=1, highlightbackground="#333")
    canvas_crop.pack(padx=10, pady=10)
    
    # Show image
    img_display = ImageTk.PhotoImage(img)
    canvas_crop.create_image(0, 0, anchor="nw", image=img_display)
    canvas_crop.config(width=img.width, height=img.height)
    
    # Coordinate display
    coord_label = Label(crop_win, text="Move mouse to see coordinates", bg="#F0F2F5", font=("Helvetica", 10))
    coord_label.pack(pady=5)
    
    # Entry fields
    entry_frame = Frame(crop_win, bg="#F0F2F5")
    entry_frame.pack(pady=10)
    
    Label(entry_frame, text="x1 (left):", bg="#F0F2F5", font=("Helvetica", 10)).grid(row=0, column=0, padx=5, sticky="e")
    x1_entry = Entry(entry_frame, width=10)
    x1_entry.grid(row=0, column=1, padx=5)
    
    Label(entry_frame, text="y1 (top):", bg="#F0F2F5", font=("Helvetica", 10)).grid(row=0, column=2, padx=5, sticky="e")
    y1_entry = Entry(entry_frame, width=10)
    y1_entry.grid(row=0, column=3, padx=5)
    
    Label(entry_frame, text="x2 (right):", bg="#F0F2F5", font=("Helvetica", 10)).grid(row=1, column=0, padx=5, sticky="e")
    x2_entry = Entry(entry_frame, width=10)
    x2_entry.grid(row=1, column=1, padx=5)
    
    Label(entry_frame, text="y2 (bottom):", bg="#F0F2F5", font=("Helvetica", 10)).grid(row=1, column=2, padx=5, sticky="e")
    y2_entry = Entry(entry_frame, width=10)
    y2_entry.grid(row=1, column=3, padx=5)
    
    # Selection rectangle
    rect_id = [None]
    start_x = [0]
    start_y = [0]
    
    # Mouse handlers
    def show_coords(event):
        coord_label.config(text=f"x: {event.x}, y: {event.y}")
    
    def on_press(event):
        start_x[0] = event.x
        start_y[0] = event.y
        if rect_id[0]:
            canvas_crop.delete(rect_id[0])
    
    def on_drag(event):
        if rect_id[0]:
            canvas_crop.delete(rect_id[0])
        rect_id[0] = canvas_crop.create_rectangle(start_x[0], start_y[0], event.x, event.y, 
                                                   outline="red", width=2)
    
    def on_release(event):
        x1 = min(start_x[0], event.x)
        y1 = min(start_y[0], event.y)
        x2 = max(start_x[0], event.x)
        y2 = max(start_y[0], event.y)
        
        x1_entry.delete(0, "end")
        x1_entry.insert(0, str(x1))
        y1_entry.delete(0, "end")
        y1_entry.insert(0, str(y1))
        x2_entry.delete(0, "end")
        x2_entry.insert(0, str(x2))
        y2_entry.delete(0, "end")
        y2_entry.insert(0, str(y2))
    
    canvas_crop.bind("<Motion>", show_coords)
    canvas_crop.bind("<Button-1>", on_press)
    canvas_crop.bind("<B1-Motion>", on_drag)
    canvas_crop.bind("<ButtonRelease-1>", on_release)
    
    # Crop button
    def do_crop():
        try:
            x1, y1 = int(x1_entry.get()), int(y1_entry.get())
            x2, y2 = int(x2_entry.get()), int(y2_entry.get())
            backup_images[title] = img.copy()  # Backup yahan store karo
            cropped = img.crop((x1, y1, x2, y2))
            processed_images[title] = cropped
            display_image(image_labels[title], ImageTk.PhotoImage(cropped))
            crop_win.destroy()
        except:
            messagebox.showerror("Error", "Invalid coordinates!")
    
    Button(crop_win, text="Crop Image", command=do_crop, bg="black", fg="white", padx=20, pady=8).pack(pady=10)
    
    crop_win.mainloop()

def add_text(title):
    if title not in processed_images:
        return
    
    img = processed_images[title]
    backup_images[title] = img.copy()
    
    text = simpledialog.askstring("Text", "Enter text:")
    if not text:
        return
    
    # Create text window
    text_win = Toplevel()
    text_win.title(f"Add Text - {title}")
    text_win.configure(bg="#F0F2F5")
    
    canvas_text = Canvas(text_win, bg="white", highlightthickness=1, highlightbackground="#333")
    canvas_text.pack(padx=10, pady=10)
    
    # Display image
    img_copy = img.copy()
    img_display = ImageTk.PhotoImage(img_copy)
    canvas_text.create_image(0, 0, anchor="nw", image=img_display)
    canvas_text.config(width=img.width, height=img.height)
    
    # Text position
    text_x = [10]
    text_y = [10]
    text_id = [None]
    
    def draw_text():
        if text_id[0]:
            canvas_text.delete(text_id[0])
        text_id[0] = canvas_text.create_text(text_x[0], text_y[0], text=text, fill="red", 
                                             font=("Helvetica", 12), anchor="nw")
    
    draw_text()
    
    # Drag handlers
    def on_press(event):
        text_x[0] = event.x
        text_y[0] = event.y
        draw_text()
    
    def on_drag(event):
        text_x[0] = event.x
        text_y[0] = event.y
        draw_text()
    
    canvas_text.bind("<Button-1>", on_press)
    canvas_text.bind("<B1-Motion>", on_drag)
    
    # Save button
    def save_text():
        draw = ImageDraw.Draw(img_copy)
        font = ImageFont.load_default()
        draw.text((text_x[0], text_y[0]), text, fill="red", font=font)
        processed_images[title] = img_copy
        display_image(image_labels[title], ImageTk.PhotoImage(img_copy))
        text_win.destroy()
    
    Button(text_win, text="Save Text", command=save_text, bg="black", fg="white", padx=20, pady=8).pack(pady=10)
    
    text_win.mainloop()

def undo_changes(title):
    if title in backup_images:
        processed_images[title] = backup_images[title].copy()
        display_image(image_labels[title], ImageTk.PhotoImage(processed_images[title]))
        messagebox.showinfo("Undo", "Last change undone!")
    else:
        messagebox.showinfo("Undo", "No changes to undo!")

def invert_colors(title):
    if title in processed_images:
        img = processed_images[title]
        backup_images[title] = img.copy()
        inverted = Image.fromarray(255 - np.array(img))
        processed_images[title] = inverted
        display_image(image_labels[title], ImageTk.PhotoImage(inverted))

def reset_image():
    if img_cv is not None:
        backup_images.clear()
        process_all()

def process_all():
    global img_cv, processed_images
    if img_cv is None: return

    original = img_cv.copy()
    img_rgba = cv2.cvtColor(img_cv, cv2.COLOR_BGR2BGRA)
    bg_removed = remove(img_rgba)
    alpha = bg_removed[:,:,3]/255.0

    # Foreground
    background_only = img_cv.copy()
    for c in range(3):
        background_only[:,:,c] = background_only[:,:,c]*(1-alpha)
    fg = cv2.cvtColor(background_only, cv2.COLOR_BGR2BGRA)
    fg[:,:,3] = (1-alpha)*255

    # Foreground Inverted
    fg_inv = cv2.bitwise_not(background_only)
    fg_inv = cv2.cvtColor(fg_inv, cv2.COLOR_BGR2BGRA)
    fg_inv[:,:,3] = (1-alpha)*255

    # Background B/W
    background = img_cv.copy()
    gray = cv2.cvtColor(background, cv2.COLOR_BGR2GRAY)
    background[:,:,0]=gray; background[:,:,1]=gray; background[:,:,2]=gray

    # Face detection
    detected = img_cv.copy()
    gray_face = cv2.cvtColor(detected, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray_face,1.1,4)
    for (x,y,w,h) in faces:
        cv2.rectangle(detected,(x,y),(x+w,y+h),(0,0,255),2)

    # Resize
    max_size=250
    def resize(img):
        h,w=img.shape[:2]
        scale=min(max_size/w,max_size/h,1)
        return cv2.resize(img,(int(w*scale),int(h*scale)),interpolation=cv2.INTER_AREA)

    images={
        "Original":resize(original),
        "Background Removed":resize(bg_removed),
        "Foreground":resize(fg),
        "Foreground Inverted":resize(fg_inv),
        "Background B/W":resize(background),
        "Face Detection":resize(detected)
    }

    processed_images={}
    for key,img in images.items():
        if img.shape[2]==4:
            pil_img = Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGRA2RGBA))
        else:
            pil_img = Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGB))
        processed_images[key]=pil_img

    for key in processed_images:
        display_image(image_labels[key], ImageTk.PhotoImage(processed_images[key]))

def display_image(label,img):
    label.config(image=img)
    label.image=img

# Hover effect
def on_enter(e):
    e.widget.config(bg="#333333", fg="white")
def on_leave(e, color, fgcolor):
    e.widget.config(bg=color, fg=fgcolor)

# ================= GUI =================
root = Tk()
root.title("Minimalist Modern Image Processor")
root.geometry("1850x600")
root.configure(bg="#F0F2F5")

# Top buttons
top_frame = Frame(root,bg="#F0F2F5")
top_frame.pack(pady=10)
btn_upload = Button(top_frame,text="Upload Image",command=upload_image,bg="black",fg="white",bd=0,padx=12,pady=6)
btn_upload.pack(side="left",padx=5)
btn_upload.bind("<Enter>",on_enter)
btn_upload.bind("<Leave>",lambda e:on_leave(e,"black","white"))

btn_reset = Button(top_frame,text="Reset",command=reset_image,bg="black",fg="white",bd=0,padx=12,pady=6)
btn_reset.pack(side="left",padx=5)
btn_reset.bind("<Enter>",on_enter)
btn_reset.bind("<Leave>",lambda e:on_leave(e,"black","white"))

# Scrollable canvas
canvas = Canvas(root,bg="#F0F2F5",height=400,highlightthickness=0)
scrollbar = Scrollbar(root,orient="horizontal",command=canvas.xview)
canvas.configure(xscrollcommand=scrollbar.set)
scrollbar.pack(side="bottom",fill="x")
canvas.pack(fill="both",expand=True)

card_frame = Frame(canvas,bg="#F0F2F5")
canvas.create_window((0,0),window=card_frame,anchor="nw")

# Create card with row-wise buttons
def create_card(parent,title):
    card = Frame(parent,bg="#FFFFFF",bd=0)
    card.pack(side="left",padx=15,pady=10)
    Label(card,text=title,font=("Helvetica",12,"bold"),bg="#FFFFFF",fg="#333333").pack(pady=5)
    label = Label(card,bg="#FFFFFF")
    label.pack(padx=5,pady=5)

    # Button row frame
    btn_row = Frame(card,bg="#FFFFFF")
    btn_row.pack(pady=5)
    btn_colors = {"Save":"black","Crop":"black","Text":"black","Invert":"black","Undo":"#555555"}
    btn_funcs = {"Save":save_image,"Crop":crop_image,"Text":add_text,"Invert":invert_colors,"Undo":undo_changes}
    
    for bname in ["Save","Crop","Text","Invert","Undo"]:
        b = Button(btn_row,text=bname,command=lambda n=bname,t=title: btn_funcs[n](t),
                   bg=btn_colors[bname],fg="white",bd=0,padx=12,pady=6)
        b.pack(side="left",padx=4)
        b.bind("<Enter>",on_enter)
        b.bind("<Leave>",lambda e,c=btn_colors[bname]: on_leave(e,c,"white"))
    
    image_labels[title] = label
    return label

for name in ["Original","Background Removed","Foreground","Foreground Inverted","Background B/W","Face Detection"]:
    create_card(card_frame,name)

card_frame.update_idletasks()
canvas.config(scrollregion=canvas.bbox("all"))

root.mainloop()