import tkinter as tk
from tkinter import scrolledtext
import pytesseract
import pyautogui
from PIL import Image
import cv2
import numpy as np

# OPTIONAL: set your tesseract path if needed
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def capture_and_ocr():
    root.withdraw()  # hide GUI during capture

    # Let user select region manually
    print("Drag to select game area...")
    screenshot = pyautogui.screenshot()
    screenshot = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)

    r = cv2.selectROI("Select Game Area (drag + Enter)", screenshot, False, False)
    cv2.destroyAllWindows()

    if r != (0, 0, 0, 0):
        x, y, w, h = r
        cropped = screenshot[int(y):int(y+h), int(x):int(x+w)]
        cropped_image = Image.fromarray(cv2.cvtColor(cropped, cv2.COLOR_BGR2RGB))

        # OCR
        text = pytesseract.image_to_string(cropped_image)

        # Show in GUI
        text_box.delete(1.0, tk.END)
        text_box.insert(tk.END, text)

    root.deiconify()  # show GUI again

# Create GUI
root = tk.Tk()
root.title("Steam Game Stat Reader")

capture_btn = tk.Button(root, text="Capture Game Screen", command=capture_and_ocr, font=('Arial', 14))
capture_btn.pack(pady=10)

text_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=60, height=20, font=('Courier', 12))
text_box.pack(padx=10, pady=10)

root.mainloop()
