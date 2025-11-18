import customtkinter as ctk
import messagebox as msg
import DataBaseCode
import Home_Page


class See_User:
    def __init__(self, page, db):
        self.db = db
        self.page = page

        self.AppSettings()
        self.Labels()
        self.Entris()
        self.Buttons()
        self.TextBoxes()

    def AppSettings(self):
        self.page.geometry("700x500")
        self.page.resizable(False, False)
        self.page.title("See User Page")

    def Labels(self):
        self.lbl1 = ctk.CTkLabel(master=self.page, text="First Name:")
        self.lbl1.place(x=0, y=0)

        self.lbl2 = ctk.CTkLabel(master=self.page, text="Last Name:")
        self.lbl2.place(x=0, y=30)

        self.lbl3 = ctk.CTkLabel(master=self.page, text="User ID:")
        self.lbl3.place(x=0, y=60)

    def Entris(self):
        self.ent1 = ctk.CTkEntry(master=self.page)
        self.ent1.place(x=70, y=0)

        self.ent2 = ctk.CTkEntry(master=self.page)
        self.ent2.place(x=70, y=30)

        self.ent3 = ctk.CTkEntry(master=self.page)
        self.ent3.place(x=70, y=60)

    def Buttons(self):
        self.btn1 = ctk.CTkButton(master=self.page, text="See Selected User", width=210, height=40,
                                  command=self.see_selected_user)
        self.btn1.place(x=0, y=370)

        self.btn2 = ctk.CTkButton(master=self.page, text="See All Users", width=210, height=40,
                                  command=self.see_all_users)
        self.btn2.place(x=0, y=415)

        self.btn3 = ctk.CTkButton(master=self.page, text="<< Back To The Home Page", width=210, height=40,
                                  command=self.back)
        self.btn3.place(x=0, y=460)

    def TextBoxes(self):
        self.txt = ctk.CTkTextbox(master=self.page, width=495, height=2000)
        self.txt.place(x=211, y=0)

    def see_selected_user(self):
        u_first_name = self.ent1.get()
        u_last_name = self.ent2.get()
        u_id = self.ent3.get()

        if not u_first_name or not u_last_name or not u_id:
            self.txt.delete("0.0", "end")
            self.txt.insert("0.0", "Please Fill All Fields")
            return

        data = self.db.see_selected(u_first_name, u_last_name, u_id)

        self.txt.delete("0.0", "end")

        if data:
            for x in data:
                self.txt.insert("0.0",
                                f"No: {x[0]}\nName: {x[1]} {x[2]}\nUser ID: {x[3]}\nPhone: {x[4]}\n-----------------------------------\n")
        else:
            self.txt.insert("0.0", "Please Enter A Valid Data")

    def see_all_users(self):
        data = self.db.see_all()
        self.txt.delete("1.0", "end")
        for x in data:
            self.txt.insert("end",
                            f"No: {x[0]}\nName: {x[1]} {x[2]}\nUser ID: {x[3]}\nPhone: {x[5]}\n-----------------------------------\n")

    def back(self):
        dtbs = DataBaseCode.DataBase("DataBase.db")
        new_h_page = ctk.CTk()
        new_home_page = Home_Page.Home(page=new_h_page, db=dtbs)
        self.page.destroy()
        new_h_page.mainloop()


if __name__ == '__main__':
    db = DataBaseCode.DataBase("DataBase.db")
    see_us = ctk.CTk()
    see_us_page = See_User(page=see_us, db=db)
    see_us.mainloop()
    db.close_connection()
