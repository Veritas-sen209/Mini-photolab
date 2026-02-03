import tkinter as tk #create buttons and open windows#
from tkinter import filedialog, StringVar #show chosen file#
from PIL import Image, ImageTk #show image in the window#
import cv2
import numpy as np#helps with math for images#


original_img = None
processed_img = None
tk_img = None


def show_image(img):
   
    global tk_img
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img_pil = Image.fromarray(img_rgb)#turn it to something tkinter will understand#
    img_pil = img_pil.resize((500, 400))
    tk_img = ImageTk.PhotoImage(img_pil)#put the image into the white box
    image_label.config(image=tk_img)

def load_image():
   
    global original_img, processed_img
    path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.png *.jpeg")])# it selects files with this type
    if path:
        original_img = cv2.imread(path)
        processed_img = original_img.copy()
        show_image(original_img)

def show_original():
   
    if original_img is not None:
        show_image(original_img)

def save_image():
   
    global processed_img
    if processed_img is not None:
        path = filedialog.asksaveasfilename(defaultextension=".jpg")
        if path:
            cv2.imwrite(path, processed_img)

def apply_filter(*args):
    global processed_img
    if original_img is None:
        return

    selected = filter_var.get()#which filter did the  user use
    
  
    brightness_label.pack_forget()
    brightness_slider.pack_forget()
    contrast_label.pack_forget()
    contrast_slider.pack_forget()
    blur_label.pack_forget()
    blur_slider.pack_forget()
    
    if selected == "Grayscale":
        gray = cv2.cvtColor(original_img, cv2.COLOR_BGR2GRAY)# for the grayscale effect#
        processed_img = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        show_image(processed_img)
    
    elif selected == "Sharpen":
        kernel = np.array([[0, -1, 0],#magic maths square that sharpens the image
                           [-1, 5, -1],
                           [0, -1, 0]])
        processed_img = cv2.filter2D(original_img, -1, kernel)# it applies the sharpening
        show_image(processed_img)
    
    elif selected == "Edge Detection":
        gray = cv2.cvtColor(original_img, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 100, 200)
        processed_img = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        show_image(processed_img)
    
    elif selected == "Blur":
       
        blur_label.pack(side="left", padx=5)
        blur_slider.pack(side="left", padx=5)
        apply_blur()
    
    elif selected == "Brightness/Contrast":
      
        brightness_label.pack(side="left", padx=5)
        brightness_slider.pack(side="left", padx=5)
        contrast_label.pack(side="left", padx=5)
        contrast_slider.pack(side="left", padx=5)
        adjust_bc()

def adjust_bc(*args):
    """Adjust brightness and contrast"""
    global processed_img
    if original_img is None:# brightness adjustment#
        return
    brightness = brightness_slider.get()
    contrast = contrast_slider.get()
    processed_img = cv2.convertScaleAbs(original_img, alpha=contrast/10, beta=brightness)
    show_image(processed_img)

def apply_blur(*args):
    """Apply Gaussian blur with selected intensity"""
    global processed_img
    if original_img is None:
        return
    ksize = blur_slider.get()
    if ksize % 2 == 0: 
        ksize += 1
    processed_img = cv2.GaussianBlur(original_img, (ksize, ksize), 0)#show how strong the blur is
    show_image(processed_img)


root = tk.Tk()#make a window
root.title("Mini Photoshop")
root.geometry("950x700")#window size
root.configure(bg="#d2b48c") 


image_frame = tk.Frame(root, bg="white", width=500, height=400, relief="solid", bd=2)
image_frame.pack(pady=20)
image_frame.pack_propagate(False)

image_label = tk.Label(image_frame, bg="white")
image_label.pack(expand=True)


top_buttons_frame = tk.Frame(root, bg="#d2b48c")
top_buttons_frame.pack(pady=10)

button_style = {"bg": "white", "fg": "black", "font": ("Arial", 10, "bold"), "width": 18}

tk.Button(top_buttons_frame, text="Select Image", command=load_image, **button_style).grid(row=0, column=0, padx=5)
tk.Button(top_buttons_frame, text="Original Image", command=show_original, **button_style).grid(row=0, column=1, padx=5)
tk.Button(top_buttons_frame, text="Save Image", command=save_image, **button_style).grid(row=0, column=2, padx=5)


filter_frame = tk.Frame(root, bg="#d2b48c")
filter_frame.pack(pady=10)

filter_var = StringVar()#the dropdown effect
filter_var.set("Select Filter")

filters = ["Grayscale", "Sharpen", "Edge Detection", "Blur", "Brightness/Contrast"]
filter_menu = tk.OptionMenu(filter_frame, filter_var, *filters, command=apply_filter)
filter_menu.config(bg="white", fg="black", font=("Arial", 10, "bold"), width=25)
filter_menu.pack()


slider_frame = tk.Frame(root, bg="#d2b48c")
slider_frame.pack(pady=10)


brightness_label = tk.Label(slider_frame, text="Brightness", bg="#d2b48c", font=("Arial", 10))
brightness_slider = tk.Scale(slider_frame, from_=-100, to=100, orient="horizontal", command=adjust_bc)
contrast_label = tk.Label(slider_frame, text="Contrast", bg="#d2b48c", font=("Arial", 10))
contrast_slider = tk.Scale(slider_frame, from_=1, to=30, orient="horizontal", command=adjust_bc)


blur_label = tk.Label(slider_frame, text="Blur Intensity", bg="#d2b48c", font=("Arial", 10))
blur_slider = tk.Scale(slider_frame, from_=1, to=51, orient="horizontal", command=apply_blur)


brightness_label.pack_forget()
brightness_slider.pack_forget()
contrast_label.pack_forget()
contrast_slider.pack_forget()
blur_label.pack_forget()
blur_slider.pack_forget()


root.mainloop()# listen to the buttons clicked#
