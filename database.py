import psycopg2
import re


class Database_connectivity():

    def __init__(self):
      self.x = psycopg2.connect(
      host=("localhost"),
      database=("student_management"),
      user=("postgres"),
      password=("pathan0712269"),
      port=("5432")
      )

      print("Database connected successfully!")


    def close(self):
        self.x.close()




class student_info(Database_connectivity):

    def __init__(self):
        super().__init__()

    def inserting_info_of_student(self,name, age, mob, address):

        y=self.x.cursor()

        y.execute("""CREATE TABLE IF NOT EXISTS student_info( name VARCHAR(50),age INT,mob VARCHAR(15) ,address VARCHAR(50))""")
                 

        y.execute (""" INSERT INTO student_info (name, age, mob , address) VALUES(%s,%s,%s,%s)""",(name,age,mob,address))

        self.x.commit()
        y.close()
        self.x.close()



try:
    name=input("enter name:")
    age=int(input("enter age(in digit only eg:11,12,15 etc):"))
    mob=input("enter mob(10 digit only not more than or less than that):")
    address=input("enter address(not more than 50 words) :")

    if len(mob)==10 and re.fullmatch(r"^[6-9][0-9]{9}$",mob) :
           s1=student_info()
           s1.inserting_info_of_student(name,age,mob,address)
           s1.close()
    else:
             print("10 digit indian no only accepted!")

except ValueError:
    print("apni detail dobara bhare")

finally:
    print("badahi ho!")




z=input("would you like to veiw inserted data??if yes just press enter otherwise leave it")



class fetching_data(Database_connectivity):
    def __init__(self):
        super().__init__()
    def veiw_data(self):
        cur = self.x.cursor()
        cur.execute("SELECT * FROM student_info")
        data=cur.fetchall()

        for i in data:
            print(i)
        cur.close()
        self.close()#closes database connection


class specific_data(Database_connectivity):
    def __init__(self):
        super().__init__()
    def data(self,w):
        cur = self.x.cursor()
        cur.execute("SELECT * FROM student_info WHERE name=%s",(w,))
        data=cur.fetchall()
        for i in data:
            print(i)
        cur.close()
        self.close()



if z == "":
     s2 = fetching_data()
     s2.veiw_data()

w=input("enter name that you want to fetch detail ")
s3=specific_data()
s3.data(w)




