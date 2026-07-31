import customtkinter as ctk
from calculator import calculate_bmi
class BMIApp(ctk.CTk):
    def __init__(self) :
         super().__init__()
         self.title("BMI Calculator")
         self.geometry("500x650")
         self.resizable(False, False)

         ctk.set_appearance_mode("dark")
         ctk.set_default_color_theme("blue")

         self.mainframe= ctk.CTkFrame(self,fg_color="transparent")
         self.mainframe.pack(expand=True,fill="both",padx=20,pady=10)

         self.title_label = ctk.CTkLabel(
            self.mainframe,
            text="BMI Calculator",
            font=("Segoe UI", 30, "bold"))
         self.title_label.pack(padx=30,pady=15)

         self.card = ctk.CTkFrame(
            self,
            width=400,
            height=500,
            corner_radius=20)
         self.card.pack()
         self.card.pack_propagate(False)

         self.content = ctk.CTkFrame(self.card,fg_color="transparent")
         self.content.pack(fill="both", expand=True, padx=40, pady=15)
       
         self.weight_label = ctk.CTkLabel(
              self.content,
              text="Weight(kg):",
                font=("Segoe UI", 18, "bold"))
         self.weight_label.pack(pady=(5,5))

         self.weight_entry = ctk.CTkEntry(
              self.content,
              width=280,
              height=40,
              placeholder_text="Enter your weight",
              font=("Segoe UI", 16))
         
         self.weight_entry.pack()

         self.height_label = ctk.CTkLabel(
              self.content,
              text="Height (cm):",
              font=("Segoe UI", 18, "bold"))
         self.height_label.pack(pady=(18,5))

         self.height_entry = ctk.CTkEntry(
              self.content,
              width=280,
              height=40,
              placeholder_text="Enter your height",
              font=("Segoe UI", 16))
         self.height_entry.pack()

         self.calculate_button = ctk.CTkButton(
              self.content, text="Calculate BMI",
              width=220, height=45,corner_radius=12, font=("Segoe UI", 16, "bold"), command=self.on_calculate)
         self.calculate_button.pack(pady=(20, 15))

         self.result_card = ctk.CTkFrame(self.content, width=280, height=85, corner_radius=15)
         self.result_card.pack()
         self.result_card.grid_propagate(False)

         self.result_label = ctk.CTkLabel(self.result_card,
                                          text="BMI Result",
                                          font=("Segoe UI", 17, "bold"),
                                          text_color="Cornflower Blue",
                                          justify="center")
         self.result_label.place(relx=0.5, rely=0.5, anchor="center")

         self.bmi_progress = ctk.CTkProgressBar(self.content,width=280,height=12)
         self.bmi_progress.pack(pady=(12,3))
         self.bmi_progress.set(0)

         self.scale_label = ctk.CTkLabel(self.content,text="BMI Scale",font=("Segoe UI",11),text_color="gray")
         self.scale_label.pack(pady=(0,8))

         self.scale_frame = ctk.CTkFrame(self.content, width=280,height=65,fg_color="transparent")

         self.scale_frame.pack(pady=5)

         self.scale_frame.pack_propagate(False)

         self.scale_bar_frame = ctk.CTkFrame(self.scale_frame,width=280,height=14,fg_color="transparent")
         self.scale_bar_frame.place(relx=0.5,rely=0.25,anchor="center")
     # Underweight
         self.underweight_bar = ctk.CTkFrame(self.scale_bar_frame,width=60,height=14,fg_color="#3498DB",corner_radius=6)
         self.underweight_bar.place(x=0,y=0,  relwidth=0.4625, relheight=1)
     # Normal
         self.normal_bar = ctk.CTkFrame(self.scale_bar_frame,height=14,fg_color="#2ECC71",corner_radius=0)
         self.normal_bar.place(relx=0.4625,rely=0, relwidth=0.1625, relheight=1)
     # Overweight
         self.overweight_bar = ctk.CTkFrame(self.scale_bar_frame,height=14,fg_color="#F39C12",corner_radius=0)
         self.overweight_bar.place(relx=0.625,rely=0, relwidth=0.125, relheight=1)
     # Obese
         self.obese_bar = ctk.CTkFrame(self.scale_bar_frame,height=14,fg_color="#E74C3C",corner_radius=6)
         self.obese_bar.place(relx=0.75,rely=0, relwidth=0.25, relheight=1)

         self.scale_indicator = ctk.CTkLabel(self.scale_frame,text="▼",font=("Segoe UI",15),text_color="white")
         self.scale_indicator.place(relx=0.02 ,rely=0.25,anchor="center")

         self.underweight_label = ctk.CTkLabel(self.scale_frame,text="Under",font=("Segoe UI",10))
         self.underweight_label.place(relx=0.12,rely=0.75,anchor="center")
         self.normal_label = ctk.CTkLabel(
         self.scale_frame,text="Normal",font=("Segoe UI", 10))
         self.normal_label.place(relx=0.40,rely=0.75,anchor="center")
         self.overweight_label = ctk.CTkLabel(
         self.scale_frame,text="Over",font=("Segoe UI", 10))

         self.overweight_label.place(relx=0.67,rely=0.75,anchor="center")
         self.obese_label = ctk.CTkLabel(self.scale_frame,text="Obese",font=("Segoe UI", 10))

         self.obese_label.place(relx=0.88,rely=0.75,anchor="center")


         self.reset_button = ctk.CTkButton(self.content,text="Reset",width=110,height=35, corner_radius=9,
                                                             fg_color="transparent",border_width=1,font=("Segoe UI", 12),command=self.reset)
         self.reset_button.pack(pady=(0,5))

    def on_calculate(self):
       try:
          weight = float(self.weight_entry.get())
          height = float(self.height_entry.get())
          if weight <= 0 or height <= 0:
             self.result_label.configure(text="Weight and height must be positive!",
                                         text_color="#E74C3C")
             self.bmi_progress.set(0)
             return
          bmi, category = calculate_bmi(weight, height)

          indicator_position = min(max(bmi / 40, 0.02), 0.98)
          self.scale_indicator.place(relx=indicator_position,rely=0.25,anchor="center")
          self.scale_indicator.place(relx=indicator_position,rely=0.25,anchor="center")
          progress = min(bmi / 40, 1)
          self.bmi_progress.set(progress)

          if category == "Underweight":
            color = "#3498DB"
          elif category == "Normal Weight":
            color = "#2ECC71"
          elif category == "Overweight":
            color = "#F39C12"
          else:
            color = "#E74C3C"

          self.result_label.configure(text=f"BMI = {bmi:.2f}\n{category}", text_color= color)
       except ValueError:
        self.result_label.configure(
            text="Please enter valid numbers!",
            text_color="red")
        
    def reset(self):
       self.weight_entry.delete(0, "end")
       self.height_entry.delete(0, "end")
       self.result_label.configure(
        text="BMI Result",
        text_color="cornflower blue")
       self.bmi_progress.set(0)
       self.scale_indicator.place(relx=0.02,rely=0.25,anchor="center")


    




         