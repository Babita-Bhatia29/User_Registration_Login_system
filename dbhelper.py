import mysql.connector
class DBhelper:
    def __init__(self):
        try:
            self.conn=mysql.connector.connect(host="localhost",
                                user="root",
                                password=""
                                ,database="hit-db-demo")
            self.mycursor=self.conn.cursor()
        except :
            print("some error ocured coundn't connect to database")

        else:
            print(" Connected to Database")

    def register(self, name, email, password):
        try:
            self.mycursor.execute("""
                                  INSERT INTO user (id, name, email, password)
                                  VALUES (NULL, %s, %s, %s)
                                  """, (name, email, password))

            self.conn.commit()
            return 1

        except Exception as e:
            print("Database Error:", e)
            return -1

    def search(self,email,password):
        self.mycursor.execute("""
                              SELECT * FROM user WHERE email LIKE '{}' AND password LIKE '{}'"""
                              .format(email,password))
        data = self.mycursor.fetchall()

        return data

