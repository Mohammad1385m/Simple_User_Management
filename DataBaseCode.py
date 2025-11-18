import sqlite3


class DataBase:
    def __init__(self, data_base):
        self.connection = sqlite3.connect(data_base)
        self.curser = self.connection.cursor()
        self.create_table()

    def create_table(self):
        self.curser.execute(
            "CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, first_name VARCHAR, last_name VARCHAR, user_id VARCHAR, password VARCHAR,phone VARCHAR);")
        self.connection.commit()

    def add_table(self, first_name, last_name, user_id, password, phone):
        self.curser.execute("INSERT INTO users values(NULL,?,?,?,?,?)",
                            (first_name, last_name, user_id, password, phone))
        self.connection.commit()

    def see_selected(self, first_name, last_name, user_id):
        self.curser.execute(
            "SELECT id , first_name , last_name , user_id , phone FROM users WHERE first_name=? AND last_name=? AND user_id=?"
            , (first_name, last_name, user_id))
        result = self.curser.fetchall()
        return result

    def id_confirm(self):
        self.curser.execute("SELECT user_id FROM users")
        result = self.curser.fetchall()
        return [row[0] for row in result]

    def see_all(self):
        self.curser.execute("SELECT * FROM users")
        result = self.curser.fetchall()
        return result

    def edit_data(self, first_name, last_name, phone, user_id):
        self.curser.execute("UPDATE users SET first_name=? , last_name=? , phone=? WHERE user_id=?",
                            (first_name, last_name, phone, user_id))
        self.connection.commit()

    def close_connection(self):
        self.connection.close()
