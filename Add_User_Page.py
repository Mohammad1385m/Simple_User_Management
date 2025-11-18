import customtkinter as ctk
import messagebox as msg
import Home_Page
import DataBaseCode


class Add_User:
    def __init__(self, page, db):
        self.db = db
        self.page = page

        self.app_settings()
        self.buttons()
        self.labels()
        self.entries()

    def app_settings(self):
        # self.page.geometry("300x200")
        self.page.title("Add User Page")
        self.page.resizable(False, False)

    def buttons(self):
        self.btn_back = ctk.CTkButton(master=self.page, text="<", width=5, command=self.back)
        self.btn_back.grid(row=0, column=0, pady=(0, 0), padx=(0, 0), sticky="w")

        self.page.grid_columnconfigure(0, weight=0)

        self.btn = ctk.CTkButton(master=self.page, text="Add User", command=self.add_user)
        self.btn.grid(row=6, column=0, pady=(15, 10), padx=(20, 20), sticky="ew", columnspan=2)
        self.page.grid_rowconfigure((1, 4), weight=1)

    def labels(self):
        self.lbl1 = ctk.CTkLabel(master=self.page, text="First Name:")
        self.lbl1.grid(row=1, column=0, pady=(0, 5), padx=(20, 0))

        self.lbl2 = ctk.CTkLabel(master=self.page, text="Last Name:")
        self.lbl2.grid(row=2, column=0, pady=5, padx=(20, 0))

        self.lbl3 = ctk.CTkLabel(master=self.page, text="User ID:")
        self.lbl3.grid(row=3, column=0, pady=(5, 5), padx=(20, 0))

        self.lbl4 = ctk.CTkLabel(master=self.page, text="Password:")
        self.lbl4.grid(row=4, column=0, pady=(5, 5), padx=(20, 0))

        self.lbl5 = ctk.CTkLabel(master=self.page, text="Phone:")
        self.lbl5.grid(row=5, column=0, pady=(5, 0), padx=(20, 0))

    def entries(self):
        self.ent1 = ctk.CTkEntry(master=self.page)
        self.ent1.grid(row=1, column=1, pady=(0, 5), padx=(0, 20))

        self.ent2 = ctk.CTkEntry(master=self.page)
        self.ent2.grid(row=2, column=1, pady=5, padx=(0, 20))

        self.ent3 = ctk.CTkEntry(master=self.page)
        self.ent3.grid(row=3, column=1, pady=5, padx=(0, 20))

        self.ent4 = ctk.CTkEntry(master=self.page)
        self.ent4.grid(row=4, column=1, pady=(0, 5), padx=(0, 20))

        self.ent5 = ctk.CTkEntry(master=self.page)
        self.ent5.grid(row=5, column=1, pady=5, padx=(0, 20))

    def add_user(self):
        first_name = self.ent1.get()
        last_name = self.ent2.get()
        user_id = self.ent3.get()
        password = self.ent4.get()
        phone = self.ent5.get()
        self.db.add_table(first_name, last_name, user_id, password, phone)
        msg.showinfo("Success", "User added successfully")

    def back(self):
        dtbs = DataBaseCode.DataBase("DataBase.db")
        new_h_page = ctk.CTk()
        new_home_page = Home_Page.Home(new_h_page, dtbs)
        self.page.destroy()
        new_h_page.mainloop()


if __name__ == '__main__':
    db = DataBaseCode.DataBase("DataBase.db")
    ad_us = ctk.CTk()
    add_us_page = Add_User(page=ad_us, db=db)
    ad_us.mainloop()
    db.close_connection()
