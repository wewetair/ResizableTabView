import customtkinter as ctk
from TabView import ResizableTabView

def create_tab_content(parent, tab_name: str, tab_manager):
        if tab_name == "Main":
            parent.configure(fg_color="transparent")  

            label = ctk.CTkLabel(parent,text="Tsis is main tab",font=ctk.CTkFont(family="Segoe UI", size=28, weight="bold"),text_color="#1f6aa5" )
            label.pack(pady=(30, 10))

            btn = ctk.CTkButton(parent,text="Create new tab",command=tab_manager.new_tab,width=220,height=40,font=ctk.CTkFont(size=16, weight="bold"))
            btn.pack(pady=30)
        else:
            label = ctk.CTkLabel(parent,text="This is not main tab",font=ctk.CTkFont(family="Segoe UI", size=18),justify="center",wraplength=700)
            label.pack(pady=8)

ctk.set_appearance_mode("Dark")
app = ctk.CTk()
app.title("TabViews")
app.geometry("850x600")

tabs = ResizableTabView(app, create_tab_content, max_tabs=10)
tabs.pack(fill="both", expand=True, padx=10, pady=10)

tabs.new_tab("Main")

app.mainloop()