import customtkinter as ctk
import messagebox as msg
import Home_Page
import DataBaseCode


class Edit_User:
    def __init__(self, page, db):
        self.page = page
        self.db = db

        self.app_settings()
        self.labels()
        self.entries()
        self.buttons()

    def app_settings(self):
        self.page.geometry('500x250')
        self.page.title('Edit User Page')
        self.page.resizable(False, False)

    def labels(self):
        self.lbl1 = ctk.CTkLabel(master=self.page, text="Enter User ID:")
        self.lbl1.place(x=5, y=5)

        self.lbl2 = ctk.CTkLabel(master=self.page,
                                 text="--------------------------------------------------------------------------------------------------------------------------------------------------------------")
        self.lbl2.place(x=0, y=40)

        self.lbl_fname = ctk.CTkLabel(master=self.page, text="First Name:")
        self.lbl_fname.place(x=5, y=60)

        self.lbl_lname = ctk.CTkLabel(master=self.page, text="Last Name:")
        self.lbl_lname.place(x=5, y=110)

        self.lbl_phone = ctk.CTkLabel(master=self.page, text="Phone:")
        self.lbl_phone.place(x=5, y=160)

    def entries(self):
        self.ent1 = ctk.CTkEntry(master=self.page, width=60)
        self.ent1.place(x=100, y=5)

        self.ent_fname = ctk.CTkEntry(master=self.page)
        self.ent_fname.place(x=100, y=60)

        self.ent_lname = ctk.CTkEntry(master=self.page)
        self.ent_lname.place(x=100, y=110)

        self.ent_phone = ctk.CTkEntry(master=self.page)
        self.ent_phone.place(x=100, y=160)

    def buttons(self):
        self.btn1 = ctk.CTkButton(master=self.page, text="Check ID", command=self.check_id)
        self.btn1.place(x=200, y=5)

        self.btn2 = ctk.CTkButton(master=self.page, text="Confirm", command=self.edit_u_data)
        self.btn2.place(x=300, y=90)

        self.btn3 = ctk.CTkButton(master=self.page, text="<<< Back", command=self.back)
        self.btn3.place(x=300, y=140)

    def u_id_confirm(self):
        data1 = self.ent1.get()
        data2 = self.db.id_confirm()
        if data1 in data2:
            return True
        else:
            return False

    def check_id(self):
        data1 = self.ent1.get()
        data2 = self.db.id_confirm()
        if data1 in data2:
            msg.showinfo("Correct", "User ID is Correct")
        else:
            msg.showerror("Wrong", "User ID is Incorrect")

    def edit_u_data(self):
        # self.u_id_confirm()
        get_confirm = self.u_id_confirm()
        new_first_name = self.ent_fname.get()
        new_last_name = self.ent_lname.get()
        new_phone = self.ent_phone.get()
        conf_user_id = self.ent1.get()

        if get_confirm == True:
            self.db.edit_data(first_name=new_first_name, last_name=new_last_name, phone=new_phone, user_id=conf_user_id)
            msg.showinfo("Success", "User Information Has Been Updated")
        else:
            msg.showerror("Error", "Please Enter A Valid User ID")

    def back(self):
        dtbs = DataBaseCode.DataBase("DataBase.db")
        new_h_page = ctk.CTk()
        new_home_page = Home_Page.Home(new_h_page, dtbs)
        self.page.destroy()
        new_h_page.mainloop()


if __name__ == '__main__':
    db = DataBaseCode.DataBase("DataBase.db")
    edit_us = ctk.CTk()
    edit_us_page = Edit_User(page=edit_us, db=db)
    edit_us.mainloop()
    db.close_connection()
