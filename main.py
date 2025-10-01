import tkinter as tk
from tkinter import filedialog
import customtkinter as ctk
import ttkbootstrap as ttk
from PIL import Image, ImageTk, ImageOps, ImageEnhance, ImageFilter
from tkinter.messagebox import *


class App(ttk.Window):
	def __init__(self):
		super().__init__(self, themename= "darkly")
		self.geometry("650x800")
		self.minsize(650,800)
		self.place_window_center()
		
		self.rowconfigure(0, weight=1, uniform="a")
		self.rowconfigure(1,weight=2, uniform="a")
		self.columnconfigure(0, weight=1, uniform="a")
		self.title = ctk.CTkLabel(self , text = "ImageCut\nStart New Project", font=('arail', 40), corner_radius = 50, fg_color = "black", text_color = "white")
		self.title.grid(row=0, column=0, sticky="news", padx=10, pady=10)
		
		self.import_button = ctk.CTkButton(self , text= "+ New Project", font=("arial", 20), corner_radius=70, command=self.import_image,border_color="#2c457d", border_width=5, fg_color="black",hover_color="#2e2d2d", text_color="white",width=30, height=35)
		self.import_button.grid(row=1, column= 0, padx=10, pady= 10,)
		
		self.rotation_var = tk.IntVar(value = 0)
		self.zoom_var = tk.IntVar(value=0)
		self.rotation_var.trace("w", self.manipulate_image)
		self.zoom_var.trace("w", self.manipulate_image)
		self.FLIP_OPTIONS = ["None", "X", "Y", "Both"]
		self.values = ["None","Emboss","Find Edges", "Contour","Edge Enhance"]
		self.flip_var = tk.StringVar(value=self.FLIP_OPTIONS[0])
		self.flip_var.trace("w", self.manipulate_image)
		self.brightness_var = tk.IntVar(value=0)
		self.vibrance_var = tk.IntVar(value=0)
		self.brightness_var.trace("w", self.manipulate_image)
		self.vibrance_var.trace("w", self.manipulate_image)
		self.grayscale_var = tk.BooleanVar()
		self.invert_var = tk.BooleanVar()
		self.grayscale_var.trace("w", self.manipulate_image)
		self.invert_var.trace("w", self.manipulate_image)
		self.blur_var = tk.IntVar(value=0)
		self.contrast_var = tk.IntVar(value=0)
		self.effect_var = tk.StringVar(value=self.values[0])
		self.effect_var.trace("w", self.manipulate_image)
		
		self.blur_var.trace("w", self.manipulate_image)
		self.contrast_var.trace("w", self.manipulate_image)
		self.menu = None
		self.close_button= None
		
		self.mainloop()
	
	def import_image(self):
		try:
			path = filedialog.askopenfile(filetypes=[("Image files", "*.jpg *.jpeg *.png *.gif *.bmp")]).name
		except (AttributeError , OSError, UnboundLocalError):
			return
		self.original_image = Image.open(path)
		self.image = self.original_image
		self.image_ratio = self.image.size[0]/self.image.size[1]
		self.image_tk = ImageTk.PhotoImage(self.image)
		
		self.import_button.grid_forget()
		self.title.grid_forget()
		self.image_output = ImageOutput(self, self.resize_image)
		
	def resize_image(self, event):
		self.image_width = 0
		self.image_height = 0
		self.canvas_width = 0
		self.canvas_height = 0
		canvas_ratio = event.width / event.height
		
		self.canvas_width = event.width
		self.canvas_height = event.height
		
		if canvas_ratio > self.image_ratio:
			self.image_height = int(event.height)
			self.image_width = int(self.image_height * self.image_ratio)
		else:
			self.image_width = int(event.width)
			self.image_height = int(self.image_width / self.image_ratio)
			
		image = self.place_image(self.image_width, self.image_height)
		self.image_output.create_image(self.canvas_width/2,self.canvas_height/2 ,image=image)
		if self.menu == None:
			self.menu = Menu(self, self.FLIP_OPTIONS, self.flip_var, self.brightness_var,  self.vibrance_var, self.grayscale_var,  self.invert_var, self.blur_var,  self.contrast_var, self.effect_var, self.values, self.rotation_var , self.zoom_var, self.save_image)
		if self.close_button is None:
			self.close_button = CloseImageButton(self, self.image_output ,self.import_button, self.menu, self.title)
		
	def place_image(self, image_width , image_height):
		self.image_output.delete("all")
		resized_image = self.image.resize((image_width,image_height))
		self.image_tk = ImageTk.PhotoImage(resized_image)
		return self.image_tk
	
	def manipulate_image(self, *args):
		self.image = self.original_image
		
		if self.rotation_var.get() > 0:
			self.image = self.image.rotate(self.rotation_var.get(), resample = Image.BICUBIC)
		
		if self.zoom_var.get() > 0:
			self.image = ImageOps.crop(self.image ,self.zoom_var.get())
		if self.flip_var.get() != "None":
			if self.flip_var.get() == "X":
				self.image = ImageOps.mirror(self.image)
			elif self.flip_var.get() == "Y":
				self.image = ImageOps.flip(self.image)
			elif self.flip_var.get() == "Both":
				self.image = ImageOps.mirror(self.image)
				self.image = ImageOps.flip(self.image)
		
		if self.brightness_var.get() > 0:
			brightness_enhancer = ImageEnhance.Brightness(self.image)
			self.image = brightness_enhancer.enhance(self.brightness_var.get())
		if self.vibrance_var.get() > 0:
			vibrance_enhancer = ImageEnhance.Color(self.image)
			self.image = vibrance_enhancer.enhance(self.vibrance_var.get())
		
		if self.grayscale_var.get() == True:
			self.image = ImageOps.grayscale(self.image)
		elif self.invert_var.get() == True:
			try:
				self.image = ImageOps.invert(self.image)
			except OSError:
				pass
		
		if self.blur_var.get() > 0:
			self.image = self.image.filter(ImageFilter.GaussianBlur(self.blur_var.get()))
		if self.contrast_var.get() > 0:
			self.image = self.image.filter(ImageFilter.UnsharpMask(self.contrast_var.get()))
		
		if self.effect_var.get() != "None":
			if self.effect_var.get() == "Emboss":
				self.image = self.image.filter(ImageFilter.EMBOSS)
			elif self.effect_var.get() == "Find Edges":
				self.image = self.image.filter(ImageFilter.FIND_EDGES)
			elif self.effect_var.get() == "Contour":
				self.image = self.image.filter(ImageFilter.CONTOUR)
			elif self.effect_var.get() == "Edge Enhance":
				self.image = self.image.filter(ImageFilter.EDGE_ENHANCE_MORE)
		
		final_image = self.place_image(self.image_width,self.image_height)
		self.image_output.create_image(self.canvas_width/2,self.canvas_height/2 ,image=final_image)
		
	def save_image(self, name_string, file_string, path_string):
		self.name_string = name_string
		self.file_string = file_string
		self.path_string = path_string

		if self.name_string.get() and self.path_string.get() and self.file_string.get():
			image_path = f"{self.path_string.get()}/{self.name_string.get()}.{self.file_string.get()}"
			self.image.save(image_path)
			showinfo("Info", "Your Image has been saved")
		else:
			showerror("Error", "Please fill all the fields")
	
class ImageOutput(tk.Canvas):
	def __init__(self, parent,  resize_image):
		super().__init__(parent, background="red")
		self.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
		
		self.bind("<Configure>", resize_image)

class CloseImageButton(ctk.CTkButton):
	def __init__(self, parent, output , import_button, menu_tab, title):
		super().__init__(parent, text="X", font=("arial",20),fg_color="#6e1414", corner_radius=70, width=20,command=self.remove_image)
		
		self.grid(row=0, column=0, sticky="ne", padx=3)
		
		self.image_output = output
		self.import_button = import_button
		self.menu = menu_tab
		self.title = title
	
	def remove_image(self):
		self.image_output.grid_forget()
		if self.menu:
			self.menu.grid_forget()
		self.import_button.grid(row=1, column= 0)
		self.title.grid(row=0, column=0, sticky="news", pady= 10, padx = 10)
		self.grid_forget()
		
class Menu(ttk.Notebook):
	def __init__(self , parent,flip_options, flip_var, brightness_var, vibrance_var,  grayscale_var , invert_var,  blur_var , contrast_var,  effect_var, values, rotation_var, zoom_var, save_image):
		super().__init__(parent, padding= 10)
		
		position_tab = Position(self,  flip_options, flip_var, rotation_var, zoom_var)
		self.add(position_tab , text ="Position")
		color_tab = Color(self,brightness_var , vibrance_var, grayscale_var, invert_var)
		self.add(color_tab, text="Color")
		effect_tab = Effect(self, blur_var , contrast_var, effect_var, values)
		self.add(effect_tab, text = "Effects")
		export_tab = Export(self, save_image)
		self.add(export_tab, text = "Export")
		
		self.grid(row=1, column=0, pady=5, sticky="nsew")
		
class Position(tk.Frame):
	def __init__(self , parent, flip_options, flip_var, rotation_var, zoom_var):
		super().__init__(parent)
		
		SliderPanel(self,  "Rotation", 360,rotation_var,  zoom_var)
		OrientationPanel(self ,flip_options,  flip_var)
		RevertButton(self, (rotation_var, 0) ,(zoom_var, 0) ,(flip_var, "None"))
		self.pack(expand=True)

class Color(tk.Frame):
	def __init__(self , parent,brightness_var , vibrance_var, grayscale_var , invert_var):
		super().__init__(parent)
		
		SwitchPanel(self , grayscale_var,  invert_var)
		ColorPanel(self, brightness_var , vibrance_var)
		RevertButton(self, (grayscale_var, False), (invert_var, False), (brightness_var, 0), (vibrance_var,  0))
		self.pack(expand=True)

class Effect(tk.Frame):
	def __init__(self , parent, blur_var , contrast_var, effect_var, values):
		super().__init__(parent)
		
		DropDown(self, effect_var, values)
		EffectPanel(self, blur_var,contrast_var)
		RevertButton(self, (blur_var, 0), (contrast_var,  0),(effect_var,  "None"))
		self.pack(expand = True)

class Export(tk.Frame):
	def __init__(self , parent, save_image):
		super().__init__(parent)
		
		self.name_string = tk.StringVar()
		self.file_string = tk.StringVar(value="jpg")
		self.path_string = tk.StringVar()
		
		ExportPanel(self, self.name_string, self.file_string)
		FilePathPanel(self , self.path_string)
		SaveButton(self ,save_image, self.name_string, self.file_string, self.path_string)
		self.pack(expand=True)

class Panel(ctk.CTkFrame):
	def __init__(self, parent):
		super().__init__(parent , fg_color="#4d4c4c")
		
		self.rowconfigure((0,1, 2,3), weight=1, uniform="a")
		self.columnconfigure((0,1,2,3),weight= 1, uniform="a")
		self.pack( fill="x", padx = 10, pady=10)


class ExportPanel(Panel):
	def __init__(self , parent, name_string , file_string):
		super().__init__(parent)
		
		self.file_string = file_string
		self.name_string = name_string
		self.name_string.trace("w", self.update_text)
		self.file_string.trace("w", self.update_text)
		
		self.file_name_entry = ctk.CTkEntry(self , font=("arial",20), textvariable=self.name_string, fg_color="#4a4a4a", text_color="white")
		self.file_name_entry.pack(pady= 10, fill="x", padx=100)
		
		frame = ctk.CTkFrame(self , fg_color ="transparent")
		self.png_box = ctk.CTkCheckBox(frame, text="PNG", font=("arial",20), text_color="white", checkbox_width=30, checkbox_height=30, border_color="white", variable=self.file_string, onvalue="png", offvalue="jpg")
		self.png_box.pack(side="left",padx = 20)
		self.jpg_box = ctk.CTkCheckBox(frame, text="JPG", font=("arial",20), text_color="white", checkbox_width=30, checkbox_height=30, border_color="white",  variable=self.file_string, onvalue="jpg", offvalue="png")
		self.jpg_box.pack(side="right", padx= 20)
		frame.pack()
		
		self.preview_label = ctk.CTkLabel(self , text="", font=("arial",20), text_color="white")
		self.preview_label.pack(pady = 10)
	
	def update_text(self , *args):
		if self.name_string.get():
			text = self.name_string.get()
			file_text = text.replace(" ", "_")
			
			if self.file_string.get() == "png":
				self.preview_label.configure(text=f"{file_text}.png")
			else:
				self.preview_label.configure(text=f"{file_text}.jpg")

class FilePathPanel(Panel):
	def __init__(self, parent, path_string):
		super().__init__(parent)
		
		self.path_string = path_string
		
		self.dialog = ctk.CTkButton(self ,text= "Open Folder", font=("arial", 20), corner_radius=20, command=self.choose_folder)
		self.dialog.pack(pady= 10)
		
		self.file_path_entry = ctk.CTkEntry(self , font=("arial",20), textvariable=self.path_string, fg_color="#4a4a4a", text_color="white")
		self.file_path_entry.pack(pady=10, fill="x", padx=80)
		
	def choose_folder(self):
		folder_path = filedialog.askdirectory()
		self.path_string.set(folder_path)

class SaveButton(ctk.CTkButton):
	def __init__(self, parent, save_image, name_string, file_string, path_string):
		super().__init__(parent , text = "Save", font=("arial",20), corner_radius=20, command = self.setup_export)
		self.pack(pady= 10, side = "bottom", padx=150, fill="x")
		
		self.save_image = save_image
		self.name_string = name_string
		self.file_string = file_string
		self.path_string = path_string
	
	def setup_export(self):
		self.save_image(self.name_string, self.file_string, self.path_string)		

class RevertButton(ctk.CTkButton):
	def __init__(self, parent, *args):
		super().__init__(parent, text= "Revert", font=("arial", 20), corner_radius=20, command=self.revert_image)
		self.pack(pady=10,side="bottom", fill="x",padx=30)
		self.args = args
		
	def revert_image(self):
		for x in self.args:
			x[0].set(x[1])

class ColorPanel(Panel):

	def __init__(self, parent , brightness_var,  vibrance_var):
		super().__init__(parent)
		
		self.label_1 = ctk.CTkLabel(self ,text = "Brightness", fg_color="#4a4a4a",  font=("arial",20), text_color="white")
		self.label_1.grid(row=0, column= 0, sticky="nw", ipadx=10, columnspan=4)
		
		self.magnitude_1 = ctk.CTkLabel(self ,textvariable =brightness_var ,fg_color="#4a4a4a",  font=("arial",20), text_color="white")
		self.magnitude_1.grid(row=0, column= 4, sticky="ne", ipadx=10)
		
		self.slider1 = ctk.CTkSlider(self ,orientation= "horizontal", variable=brightness_var,  from_=1, to=10, width=500, fg_color="#b3b3b3", progress_color="#013e7a")
		self.slider1.grid(row=1, column=0,columnspan=4, ipadx = 10)
		
		self.label_2 = ctk.CTkLabel(self ,text = "Vibrance", fg_color="#4a4a4a",  font=("arial",20), text_color="white")
		self.label_2.grid(row=2, column= 0, sticky="nw", ipadx=10, columnspan=4)

		self.magnitude_2 = ctk.CTkLabel(self ,textvariable =vibrance_var ,fg_color="#4a4a4a",  font=("arial",20), text_color="white")
		self.magnitude_2.grid(row=2, column= 4, sticky="ne", ipadx=10)
		
		self.slider2 = ctk.CTkSlider(self ,orientation= "horizontal", variable=vibrance_var,  from_=1, to=5, width=500, fg_color="#b3b3b3", progress_color="#013e7a")
		self.slider2.grid(row=3, column=0,columnspan=4, ipadx = 20)

class EffectPanel(Panel):

	def __init__(self, parent , blur_var , contrast_var):
		super().__init__(parent)
		
		self.label_1 = ctk.CTkLabel(self ,text = "Blurr", fg_color="#4a4a4a",  font=("arial",20), text_color="white")
		self.label_1.grid(row=0, column= 0, sticky="nw", ipadx=10, columnspan=4)

		self.magnitude_1 = ctk.CTkLabel(self ,textvariable =blur_var ,fg_color="#4a4a4a",  font=("arial",20), text_color="white")
		self.magnitude_1.grid(row=0, column= 4, sticky="ne", ipadx=10)
		
		self.slider1 = ctk.CTkSlider(self ,orientation= "horizontal", variable=blur_var,  from_=1, to=10, width=500, fg_color="#b3b3b3", progress_color="#013e7a")
		self.slider1.grid(row=1, column=0,columnspan=4, ipadx = 20)
		
		self.label_2 = ctk.CTkLabel(self ,text = "Contrast", fg_color="#4a4a4a",  font=("arial",20), text_color="white")
		self.label_2.grid(row=2, column= 0, sticky="nw", ipadx=10, columnspan=4)
		
		self.magnitude_2 = ctk.CTkLabel(self ,textvariable =contrast_var ,fg_color="#4a4a4a",  font=("arial",20), text_color="white")
		self.magnitude_2.grid(row=2, column= 4, sticky="ne", ipadx=10)
		
		self.slider2 = ctk.CTkSlider(self ,orientation= "horizontal", variable=contrast_var,  from_=1, to=10, width=500, fg_color="#b3b3b3", progress_color="#013e7a")
		self.slider2.grid(row=3, column=0,columnspan=4, ipadx = 20)

class SwitchPanel(Panel):
	def __init__(self , parent ,grayscale_var,  invert_var):
		super().__init__(parent)
		
		self.switch_1 = ctk.CTkSwitch(self , text ="B/W",height=50, switch_height = 25, switch_width=50, font=("arial",20),text_color="#ffffff",variable=grayscale_var)
		self.switch_1.grid(row=0,rowspan=4, column =0,columnspan=2,padx=10,)
		self.switch_2 = ctk.CTkSwitch(self , text ="Invert",height=50, switch_height = 25, switch_width=50, font=("arial",20),text_color="#ffffff",variable=invert_var)
		self.switch_2.grid(row=0,rowspan=4, column =3,columnspan=2,padx=10,)

class DropDown(ctk.CTkOptionMenu):
	def __init__(self, parent, effect_var, values):
		
		super().__init__(parent, values=values,variable=effect_var,width=100, height=40,fg_color="#4a4a4a", font=("Helvetica",20), dropdown_fg_color="#4a4a4a", dropdown_font=("Helvetica", 10),dropdown_text_color="white",corner_radius=25)
		self.pack(fill="x", padx= 20,pady=10)		

class SliderPanel(Panel):
	def __init__(self , parent , text, to_value, rotation_var,  zoom_var):
		super().__init__(parent)

		self.label_1 = ctk.CTkLabel(self ,text = text, fg_color="#4a4a4a",  font=("arial",20), text_color="white")
		self.label_1.grid(row=0, column= 0, sticky="nw", ipadx=10, columnspan=4)

		self.magnitude_1 = ctk.CTkLabel(self ,textvariable =rotation_var ,fg_color="#4a4a4a",  font=("arial",20), text_color="white")
		self.magnitude_1.grid(row=0, column= 4, sticky="ne", ipadx=10)
		
		self.slider1 = ctk.CTkSlider(self ,orientation= "horizontal", variable=rotation_var,  from_=0, to=to_value, width=500, fg_color="#b3b3b3", progress_color="#013e7a")
		self.slider1.grid(row=1, column=0,columnspan=4, ipadx = 10)
		
		self.label_2 = ctk.CTkLabel(self ,text = "Zoom", fg_color="#4a4a4a",  font=("arial",20), text_color="white")
		self.label_2.grid(row=2, column= 0, sticky="nw", ipadx=10, columnspan=4)
		
		self.magnitude_2 = ctk.CTkLabel(self ,textvariable =zoom_var ,fg_color="#4a4a4a",  font=("arial",20), text_color="white")
		self.magnitude_2.grid(row=2, column= 4, sticky="ne", ipadx=10)
		
		self.slider2 = ctk.CTkSlider(self ,orientation= "horizontal", variable=zoom_var,  from_=0, to=100, width=500, fg_color="#b3b3b3", progress_color="#013e7a")
		self.slider2.grid(row=3, column=0,columnspan=4, ipadx =10)

class OrientationPanel(Panel):
	def __init__(self , parent ,flip_options,  flip_var):
		super().__init__(parent)
		
		ctk.CTkLabel(self , text = "Invert", fg_color="transparent",text_color="white", font=("arial",20)).grid(row=0, column=0, columnspan=4)
		
		self.segment_button = ctk.CTkSegmentedButton(self ,height=30, values = flip_options,font=("arial", 20),corner_radius=20,fg_color="#4a4a4a",  text_color = "black",variable=flip_var ,)
		
		self.segment_button.grid(row=1,column =0, columnspan =4, sticky="ew", rowspan=2)


App()