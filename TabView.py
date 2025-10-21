import customtkinter as ctk
from CTkMessagebox import CTkMessagebox


class ResizableTabView(ctk.CTkFrame):
    def __init__(self, master, tab_content_factory, max_tabs=10, *args, **kwargs):
        super().__init__(master, *args, **kwargs)
        
        self.tab_content_factory = tab_content_factory
        self.max_tabs = max_tabs
        self.tabs = {}
        self.current_tab = None

        self.tabs_bar = ctk.CTkFrame(self, height=40, fg_color="transparent")
        self.tabs_bar.pack(side="top", fill="x", padx=5, pady=(5, 0))
        self.tabs_bar.configure(width=1) 

        self.content_area = ctk.CTkFrame(self, fg_color="transparent")
        self.content_area.pack(fill="both", expand=True, padx=5, pady=5)

        self.add_btn = ctk.CTkButton(
            self.tabs_bar,
            text="+",
            width=30,
            command=self.new_tab
        )
        self.add_btn.pack(side="right", padx=(5, 0))

    def new_tab(self, initial_name: str = None):
        if len(self.tabs) >= self.max_tabs:
            CTkMessagebox(title="Max tabs", message=f"Max {self.max_tabs} tabs.", icon="warning")
            return

        tab_name = initial_name or f"Tab {len(self.tabs)}"

        header_frame = ctk.CTkFrame(self.tabs_bar, fg_color="transparent", width=120, height=30)
        header_frame.pack_propagate(False) 

        header_frame.bind("<Button-1>", lambda e, name=tab_name: self.switch_to_tab(name))
        header_frame.configure(cursor="hand2")

        label = ctk.CTkLabel(header_frame, text=tab_name)
        label.pack(side="left", padx=(8, 0))
        label.bind("<Button-1>", lambda e, name=tab_name: self.switch_to_tab(name))
        
        close_btn = ctk.CTkButton(
            header_frame,
            text="×",
            width=22,
            height=22,
            corner_radius=11,
            fg_color="gray40",
            hover_color="red",
            command=lambda name=tab_name: self.close_tab(name)
        )
        close_btn.pack(side="right", padx=(0, 8))
        content_frame = ctk.CTkFrame(self.content_area)
        self.tab_content_factory(content_frame, tab_name, self)

        self.tabs[tab_name] = {
            "header_frame": header_frame,
            "content_frame": content_frame,
            "label": label,
            "close_btn": close_btn
        }

        self.switch_to_tab(tab_name)
        self._adjust_tab_widths()

    def switch_to_tab(self, tab_name: str):
        if tab_name not in self.tabs:
            return

        if self.current_tab and self.current_tab in self.tabs:
            self.tabs[self.current_tab]["content_frame"].pack_forget()

        self.tabs[tab_name]["content_frame"].pack(fill="both", expand=True)
        self.current_tab = tab_name

        for name, data in self.tabs.items():
            if name == tab_name:
                data["label"].configure(text_color="white")
                data["header_frame"].configure(fg_color="gray25")
            else:
                data["label"].configure(text_color="gray70")
                data["header_frame"].configure(fg_color="transparent")

    def close_tab(self, tab_name: str):
        if tab_name not in self.tabs:
            return
        if tab_name=="Main":
            CTkMessagebox(title="Tab", message=f"This tab cannot be deleted", icon="warning")
            return

        tab_names = list(self.tabs.keys())
        idx = tab_names.index(tab_name)
        next_tab = None

        if len(tab_names) > 1:
            if idx == 0:
                next_tab = tab_names[1]
            elif idx == len(tab_names) - 1:
                next_tab = tab_names[-2]
            else:
                next_tab = tab_names[idx + 1]

        self.tabs[tab_name]["header_frame"].destroy()
        self.tabs[tab_name]["content_frame"].destroy()
        del self.tabs[tab_name]

        if next_tab:
            self.switch_to_tab(next_tab)
        else:
            self.current_tab = None

        self._adjust_tab_widths()

    def rename_current_tab(self, new_name: str):
        if not new_name.strip():
            CTkMessagebox(title="Error", message="The name cannot be empty.", icon="cancel")
            return
        if self.current_tab is None:
            return
        if new_name in self.tabs:
            CTkMessagebox(title="Error", message="A tab with this name already exists.", icon="cancel")
            return
        if self.current_tab == new_name:
            return

        old_name = self.current_tab
        data = self.tabs.pop(old_name)
        self.tabs[new_name] = data
        self.current_tab = new_name

        data["label"].configure(text=new_name)

        data["header_frame"].unbind("<Button-1>")
        data["header_frame"].bind("<Button-1>", lambda e, name=new_name: self.switch_to_tab(name))
        data["label"].unbind("<Button-1>")
        data["label"].bind("<Button-1>", lambda e, name=new_name: self.switch_to_tab(name))
        data["close_btn"].configure(command=lambda name=new_name: self.close_tab(name))

    def _adjust_tab_widths(self):
        if not self.tabs:
            return

        self.update_idletasks() 
        total_width = self.tabs_bar.winfo_width()
        if total_width <= 100:
            self.after(50, self._adjust_tab_widths)
            return

        add_btn_width = 40
        available_width = total_width - add_btn_width - 30
        tab_count = len(self.tabs)
        min_width = 90
        ideal_width = max(min_width, available_width // tab_count)

        for data in self.tabs.values():
            data["header_frame"].pack_forget()
        for data in self.tabs.values():
            data["header_frame"].configure(width=ideal_width)
            data["header_frame"].pack(side="left", padx=(0, 5))
        self.add_btn.pack(side="right", padx=(5, 0))
        
        
