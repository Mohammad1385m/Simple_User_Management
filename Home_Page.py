import customtkinter as ctk
import Add_User_Page
import DataBaseCode
import See_User_Page
import Edit_User_Page


class Home:
    def __init__(self, page, db):
        self.db = db
        self.page = page

        self.app_settings()
        self.buttons()

    def app_settings(self):
        self.page.geometry("300x300")
        self.page.resizable(False, False)
        self.page.title("Home Page")

    def buttons(self):
        self.btn1 = ctk.CTkButton(master=self.page, text="See Users", command=self.see_page)
        self.btn1.grid(row=0, column=0, pady=(50, 5), padx=0)

        self.btn2 = ctk.CTkButton(master=self.page, text="Add Users", command=self.add_page)
        self.btn2.grid(row=1, column=0, pady=10, padx=0)

        self.btn3 = ctk.CTkButton(master=self.page, text="Edit Users", command=self.edit_page)
        self.btn3.grid(row=2, column=0, pady=(5, 50), padx=0)

        self.page.grid_columnconfigure(0, weight=1)

    def see_page(self):
        new_su_page = ctk.CTk()
        dtbs = DataBaseCode.DataBase("DataBase.db")
        new_see_page = See_User_Page.See_User(page=new_su_page, db=dtbs)
        self.page.destroy()
        new_su_page.mainloop()

    def add_page(self):
        new_au_page = ctk.CTk()
        dtbs = DataBaseCode.DataBase("DataBase.db")
        new_add_page = Add_User_Page.Add_User(page=new_au_page, db=dtbs)
        self.page.destroy()
        new_au_page.mainloop()

    def edit_page(self):
        new_eu_page = ctk.CTk()
        dtbs = DataBaseCode.DataBase("DataBase.db")
        new_edit_page = Edit_User_Page.Edit_User(page=new_eu_page, db=dtbs)
        self.page.destroy()
        new_eu_page.mainloop()


if __name__ == '__main__':
    db = DataBaseCode.DataBase("DataBase.db")
    home = ctk.CTk()
    app1 = Home(page=home, db=db)
    home.mainloop()
    db.close_connection()
