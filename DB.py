import sqlite3
import locale
import datetime
import op_sys.config as os
import tools.search_inText as sit
import ast

class Statistic():
    def __init__(self):
        self.number_pupil=0
        self.number_group=0
        self.number_dgroup=0
        self.number_pupil_group=0
        self.number_pupil_dgroup=0
        self.max_pay=0
        self.max_dpay=0
        self.max_pay_month=0
        self.max_dpay_month=0


class DB_OS:
    def main(self):
        con=sqlite3.connect(os.DB_PATH)
        return con

class DBwindows:
    def main(self):
        con=sqlite3.connect("D:\\Job\\programming\\MrRobBot\\MrRobBot_WebHook\\CherryPy\\db\\main.db")
        return con
        
class DBlinux:
    def main(self):
        con=sqlite3.connect("/var/www/html/MrRobBot/db/main.db")
        return con

class DB:
    def __init__(self):
        self.con=DBlinux()
        # self.con=DB_OS()
        # self.con=DBwindows()
        self.is_close=True
        self.open('pupil')
        self.close()
        self.open('my_group')
        self.close()
        self.open('date_group')
        self.close()
        self.open('presence_pupil')
        self.close()
        self.open('settings')
        self.close()  
        self.open('users')
        self.close()  
        self.open('teacher_group')
        self.close()
        self.open('pupil_group')
        self.close()
        self.open('workout_group')
        self.close()
        self.open('pupil_workout')
        self.close()
        self.open('teacher_workout')
        self.close()
        self.open('statistic')
        self.close()
        self.open('date_pay')
        self.close()
        self.open('notes')
        self.close()
    def open(self,table):
        if self.is_close==True:
            self.is_close=False
            if table=='pupil':
                self.bd=self.con.main()
                self.cur=self.bd.cursor()
                self.cur.execute("CREATE TABLE IF NOT EXISTS pupil(id INTEGER PRIMARY KEY AUTOINCREMENT,name_parent TEXT,name_pupil TEXT, age_pupil TEXT, phone TEXT, edit TEXT);")
            if table=='my_group':
                self.bd=self.con.main()
                self.cur=self.bd.cursor()
                self.cur.execute("CREATE TABLE IF NOT EXISTS my_group(id INTEGER PRIMARY KEY AUTOINCREMENT,name_group TEXT,day TEXT,time TEXT, duration TEXT, min_price TEXT, max_price TEXT, date_start TEXT, type TEXT, is_notify TEXT, edit TEXT);")
            if table=='date_group':
                self.bd=self.con.main()
                self.cur=self.bd.cursor()
                self.cur.execute("CREATE TABLE IF NOT EXISTS date_group(id_group TEXT,name_group TEXT, date TEXT, accomplished TEXT);")
            if table=='presence_pupil':
                self.bd=self.con.main()
                self.cur=self.bd.cursor()
                self.cur.execute("CREATE TABLE IF NOT EXISTS presence_pupil(id INTEGER PRIMARY KEY AUTOINCREMENT,date TEXT,time TEXT,id_pupil TEXT,name_pupil TEXT, id_group TEXT, name_group TEXT,presence TEXT, workout TEXT, must_pay TEXT, indeed_pay TEXT, date_pay TEXT, budget TEXT);")
            if table=='settings':
                self.bd=self.con.main()
                self.cur=self.bd.cursor()
                self.cur.execute("CREATE TABLE IF NOT EXISTS settings(name TEXT, notify_groups TEXT,flag TEXT);")
            if table=='users':
                self.bd=self.con.main()
                self.cur=self.bd.cursor()
                self.cur.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT, chat_id TEXT, name TEXT, stage TEXT, ad_group TEXT);")
            if table=="teacher_group":
                self.bd=self.con.main()
                self.cur=self.bd.cursor()
                self.cur.execute("CREATE TABLE IF NOT EXISTS teacher_group(id INTEGER PRIMARY KEY AUTOINCREMENT, teacher TEXT, id_group TEXT, study_group TEXT);")
            if table=="pupil_group":
                self.bd=self.con.main()
                self.cur=self.bd.cursor()
                self.cur.execute("CREATE TABLE IF NOT EXISTS pupil_group(id INTEGER PRIMARY KEY AUTOINCREMENT,id_pupil TEXT, name_pupil TEXT, id_group TEXT, name_group TEXT, budget TEXT, price TEXT);")
            if table=="workout_group":
                self.bd=self.con.main()
                self.cur=self.bd.cursor()
                self.cur.execute("CREATE TABLE IF NOT EXISTS workout_group(id INTEGER PRIMARY KEY AUTOINCREMENT, date TEXT, time TEXT, duration TEXT, edit TEXT);")
            if table == "pupil_workout":
                self.bd = self.con.main()
                self.cur = self.bd.cursor()
                self.cur.execute("CREATE TABLE IF NOT EXISTS pupil_workout(id INTEGER PRIMARY KEY AUTOINCREMENT, date_w TEXT, date_ex TEXT,id_pupil TEXT, pupil TEXT,presence TEXT);")
            if table == "teacher_workout":
                self.bd = self.con.main()
                self.cur = self.bd.cursor()
                self.cur.execute(
                    "CREATE TABLE IF NOT EXISTS teacher_workout(id INTEGER PRIMARY KEY AUTOINCREMENT, teacher TEXT, date_w TEXT);")
            if table == "statistic":
                self.bd = self.con.main()
                self.cur = self.bd.cursor()
                self.cur.execute(
                    "CREATE TABLE IF NOT EXISTS statistic(id INTEGER PRIMARY KEY AUTOINCREMENT, date TEXT, day TEXT, pre_pay TEXT, after_pay TEXT, must_number_p TEXT, is_number_p TEXT);")
            if table == "date_pay":
                self.bd = self.con.main()
                self.cur = self.bd.cursor()
                self.cur.execute(
                    "CREATE TABLE IF NOT EXISTS date_pay(id INTEGER PRIMARY KEY AUTOINCREMENT, date_p TEXT, date_ex TEXT,id_pupil TEXT, name_pupil TEXT, id_group TEXT, name_group TEXT, pay TEXT);")
            if table == "notes":
                self.bd = self.con.main()
                self.cur = self.bd.cursor()
                self.cur.execute(
                    "CREATE TABLE IF NOT EXISTS notes(type TEXT, data TEXT, date TEXT, id_pupil TEXT, id_group TEXT);")
            
    def close(self):
        if self.is_close==False:
            self.bd.commit()
            self.cur.close()
            self.bd.close()   
            self.is_close=True

    def add_row(self,table):
        self.open(table)
        self.cur.execute(f"INSERT INTO {table} (edit) VALUES ('1');")
        id=self.cur.execute(f"SELECT id FROM {table} ORDER BY id DESC LIMIT 1;")
        id=id.fetchone()[0]
        self.close()
        return id
    
  
    
    def delete_unsave_rows(self,table):
        self.open(table)
        self.cur.execute(f"DELETE FROM {table} WHERE edit='1';")
        self.close()
    
    def delete_pupil(self,id_pupil):
        self.open('pupil')
        self.cur.execute(f"DELETE FROM pupil WHERE id='{id_pupil}';")
        self.cur.execute(f"DELETE FROM pupil_group WHERE id_pupil='{id_pupil}';")
        self.cur.execute(f"DELETE FROM pupil_workout WHERE id_pupil='{id_pupil}';")
        self.cur.execute(f"DELETE FROM date_pay WHERE id_pupil='{id_pupil}';")
        self.cur.execute(f"DELETE FROM presence_pupil WHERE id_pupil='{id_pupil}';") 
        self.close()
    
    def delete_group(self,id_group):
        self.open('my_group')
        self.cur.execute(f"DELETE FROM my_group WHERE id='{id_group}';")
        
        self.cur.execute(f"DELETE FROM teacher_group WHERE id_group='{id_group}';")
        
        name_pupils=self.cur.execute(f"SELECT name_pupil FROM pupil_group WHERE id_group='{id_group}';")
        name_pupils=name_pupils.fetchall()
        for np in name_pupils:
            np=np[0]
            
            ex=self.cur.execute(f"SELECT id_group FROM pupil_group WHERE name_pupil='{np}';")
            id_groups=ex.fetchall()
            # if len(id_groups)>1:
            self.cur.execute(f"DELETE FROM pupil_group WHERE id_group='{id_group}' AND name_pupil='{np}';")
            # else:        
                # self.cur.execute(f"UPDATE pupil_group SET name_group='нет группы' WHERE name_pupil='{np}';")
        self.close()

    def delete_workout_group(self,name_group,time):
        self.open("workout_group")
        self.cur.execute(f"DELETE FROM workout_group WHERE date='{name_group}' AND time='{time}';")
        self.close()

    def delete_pupil_workout(self,name_group):
        self.open("pupil_workout")
        self.cur.execute(f"DELETE FROM pupil_workout WHERE date_w='{name_group}';")
        self.close()
    
    def delete_teacher_workout(self,name_group):
        self.open("teacher_workout")
        self.cur.execute(f"DELETE FROM teacher_workout WHERE date_w='{name_group}';")
        self.close()

    def delete_presence_pupil_note(self,date,id_np,id_group):
        self.open("presence_pupil")
        self.cur.execute(f"DELETE FROM presence_pupil WHERE date='{date}' AND id_pupil='{id_np}' AND id_group='{id_group}';")
        self.close()
    
    def update_pupil_byId(self,column,value,id):
        self.open('pupil')
        self.cur.execute(f"UPDATE pupil SET {column}='{value}' WHERE id='{id}';")
        self.close()
    
    
    def update_pupil_byName(self,column,value,name):
        self.open('pupil')
        self.cur.execute(f"UPDATE pupil SET {column}='{value}' WHERE id_pupil='{name}';")
        self.close()

    # def update_pupil_group(self, keyb_in, name_pupil):
        # ki = keyb_in['inline_keyboard']
        # self.open('pupil_group')
        # for i in range(len(ki)):
            # row = ki[i]
            # if len(row) > 1:
                # presence = row[1]['text']
                # if presence == self.emoji("yes"):
                    # presence = 1
                # elif presence == self.emoji("no"):
                    # presence = 0
                # name_group = row[1]['callback_data']
                
                
                # id = self.cur.execute(
                    # f"SELECT id FROM pupil_group WHERE name_group='{name_group}' AND name_pupil='{name_pupil}';")
                # id = id.fetchone()
                # if id == None and presence == 1:
                    # self.cur.execute(
                        # f"INSERT INTO pupil_group (name_pupil,name_group,budget,price) VALUES ('{name_pupil}','{name_group}','0','0');")
                # elif id != None and presence == 0:
                    # self.cur.execute(
                        # f"DELETE FROM pupil_group WHERE name_pupil='{name_pupil}' AND name_group='{name_group}';")
        # self.close()
    
    def update_pupil_group(self, keyb_in, id_pupil):
        ki = keyb_in['inline_keyboard']
        name_pupil=self.get_data_pupil("name_pupil",id_pupil)
        
        for i in range(len(ki)):
            row = ki[i]
            if len(row) > 1:
                presence = row[1]['text']
                if presence == self.emoji("yes"):
                    presence = 1
                elif presence == self.emoji("no"):
                    presence = 0
                id_group = row[1]['callback_data']
                name_group=self.get_data_group2("name_group",id_group,False)
                
                id = self.cur.execute(
                    f"SELECT id FROM pupil_group WHERE id_group='{id_group}' AND id_pupil='{id_pupil}';")
                id = id.fetchone()
                if id == None and presence == 1:
                    self.cur.execute(
                        f"INSERT INTO pupil_group (id_pupil,name_pupil,id_group,name_group,budget,price) VALUES ('{id_pupil}','{name_pupil}','{id_group}','{name_group}','0','0');")
                elif id != None and presence == 0:
                    self.cur.execute(
                        f"DELETE FROM pupil_group WHERE id_pupil='{id_pupil}' AND id_group='{id_group}';")
        self.close()

    def update_pupil_group2(self, column, value, id_pupil, id_group):
        self.open('pupil_group')
        if id_group==None:
            self.cur.execute(
                f"UPDATE pupil_group SET {column}='{value}' WHERE id_pupil='{id_pupil}';")
        else:
            self.cur.execute(
                f"UPDATE pupil_group SET {column}='{value}' WHERE id_pupil='{id_pupil}' AND id_group='{id_group}';")
        self.close()

    # def update_price_pupil(self,pupil,name_group,budget):
        # if budget.isdigit():
            # min_price = int(self.price_group("min_price", name_group))
            # max_price = int(self.price_group("max_price", name_group))
            # budget=int(budget)
            # if budget/min_price>=2:
                # t=50
                # while budget/min_price>=2:
                    # if budget%min_price==0:
                        # self.update_pupil_group2('price',min_price,pupil,name_group)
                        # break
                    # budget-=t
            # else:
                # self.update_pupil_group2('price',max_price,pupil,name_group)

    def update_group(self,column,value,id):
        self.open('my_group')
        self.cur.execute(f"UPDATE my_group SET {column}='{value}' WHERE id='{id}';")
        self.close()
    def update_group_byName(self,column,value,name):
        self.open('my_group')
        id=self.cur.execute(f"SELECT id FROM my_group WHERE name_group=='{value}';")
        id=id.fetchone()
        if id==None:
            self.cur.execute(f"UPDATE my_group SET {column}='{value}' WHERE name_group='{name}';")
            self.close()
            return True
        else:
            self.close()
            return False
    def update_group_byId(self,column,value,id_group):
        self.open('my_group')
        if column=="name_group":    
            id=self.cur.execute(f"SELECT id FROM my_group WHERE name_group=='{value}';")
            id=id.fetchone()
            if id==None:
                self.cur.execute(f"UPDATE my_group SET {column}='{value}' WHERE id='{id_group}';")
                self.close()
                return True
            else:
                self.close()
                return False
        else:
            self.cur.execute(f"UPDATE my_group SET {column}='{value}' WHERE id='{id_group}';")
            self.close()
            return True

    # def update_workoutGroup_byName(self,column,value,date,time):
        # self.open('workout_group')
        # id = self.cur.execute(f"SELECT id FROM workout_group WHERE date=='{value}';")
        # id = id.fetchone()
        # if id==None:
            # self.cur.execute(f"UPDATE workout_group SET {column}='{value}' WHERE date='{date}' AND time='{time}';")
            # self.close()
            # return True
        # else:
            # self.close()
            # return False

    def update_workout_groups(self, mode, data, id):
        self.open("workout_group")
        flag=False
        if mode=='date':
            mdate=sit.searchWord(data," ")
            date=mdate[0]
            time=mdate[1]
            date_w=data
            ex = self.cur.execute(f"SELECT id FROM workout_group WHERE date='{date}' AND time='{time}';")
            new_id=ex.fetchone()
            if new_id==None:
                self.cur.execute(f"UPDATE workout_group SET date='{date}' WHERE id='{id}';"); 
                self.cur.execute(f"UPDATE workout_group SET time='{time}' WHERE id='{id}';"); 
                flag=True
        else:
            self.cur.execute(f"UPDATE workout_group SET '{mode}'='{data}' WHERE id='{id}';");
            flag=True
        self.close()
        return flag
        


    def update_pupil_workout(self, keyb_in, date_w, mode,time_w=None):
        ki = keyb_in['inline_keyboard']
        date_w+=" "+time_w
        self.open('pupil_workout')
        for i in range(len(ki)):
            row = ki[i]
            if len(row) > 2:
                last_index=len(row)-1
                presence = row[last_index]['text']
                if presence == self.emoji("yes"):
                    presence = 1
                elif presence == self.emoji("no"):
                    presence = 0
                id_pupil = row[0]['callback_data']
                date_ex = row[last_index]['callback_data']
                date_ex=sit.searchWord(date_ex,"()")
                date_ex = date_ex[0][:-1]
                
                mas_date=sit.searchWord(date_ex," ")
                mdate=mas_date[0]
                mtime=mas_date[1]
                id = self.cur.execute(
                    f"SELECT id FROM pupil_workout WHERE id_pupil='{id_pupil}' AND date_w='{date_w}' AND date_ex='{date_ex}';")
                id = id.fetchone()
                
                name_pupil=self.get_data_pupil("name_pupil",id_pupil,False)
                if mode == "insert":
                    if id == None and presence == 1:
                        self.cur.execute(
                            f"INSERT INTO pupil_workout (date_w,time_w,date_ex,id_pupil,pupil,presence) VALUES ('{date_w}','{time_w}','{date_ex}','{id_pupil}','{name_pupil}','0');")
                    elif id != None and presence == 0:
                        self.cur.execute(f"DELETE FROM pupil_workout WHERE id='{id[0]}';")
                elif mode == "update":
                    if id != None:
                        # получаем дату занятия которого отрабатываем у ученика
                        date_ex = self.cur.execute(
                            f"SELECT date_ex FROM pupil_workout WHERE id_pupil='{id_pupil}' AND id='{id[0]}';")
                        date_ex = date_ex.fetchone()[0]
                        # смотрим есть ли этот ученик с этой датой занятия в других отработках
                        id_exs = self.cur.execute(
                            f"SELECT id FROM pupil_workout WHERE id_pupil='{id_pupil}' AND date_ex='{date_ex}';")
                        id_exs = id_exs.fetchall()

                        if presence == 1:
                            # отмечаем отработку занятия ученика
                            self.cur.execute(f"UPDATE pupil_workout SET presence='1' WHERE id='{id[0]}';")
                            # удаляем ученика из всех возможных отработок, так как занятие уже отметили
                            for id_ex in id_exs:
                                if id[0] != id_ex[0]:
                                    self.cur.execute(f"DELETE FROM pupil_workout WHERE id='{id_ex[0]}';")
                            # отмечаем отработку занятия в presence_pupil
                            # теперь ученик не будет отображаться в списке предложений на отработку этого занятия
                            self.cur.execute(
                                f"UPDATE presence_pupil SET workout='0' WHERE id_pupil='{id_pupil}' AND date='{mdate}' AND time='{mtime}';")
                        elif presence == 0:
                            self.cur.execute(f"UPDATE pupil_workout SET presence='0' WHERE id='{id[0]}';")
                            self.cur.execute(
                                f"UPDATE presence_pupil SET workout='1' WHERE id_pupil='{id_pupil}' AND date='{mdate}' AND time='{mtime}';")
        self.close()
    def update_pupil_workout2(self, column, value, id_pupil, name_group):
        self.open('pupil_workout')
        if name_group==None:
            self.cur.execute(
                f"UPDATE pupil_workout SET {column}='{value}' WHERE id_pupil='{id_pupil}';")
        else:
            self.cur.execute(
                f"UPDATE pupil_workout SET {column}='{value}' WHERE id_pupil='{id_pupil}' AND date_w='{name_group}';")
        self.close()
    def update_pupil_workout3(self,mode,data,id):
        self.open('pupil_workout')
        if mode=="time_w":
            self.cur.execute(
                f"UPDATE pupil_workout SET time_w='{data}' WHERE id='{id}';")
        self.close()
        
    def update_date_pay(self,mode,id_pupil,new_name,id_group):
        self.open('date_pay')
        if mode=='name_pupil':
            ex=self.cur.execute(f"SELECT id FROM date_pay WHERE id_pupil='{id_pupil}' and id_group='{id_group}';")
            ids=ex.fetchall()
            if ids!=[]:
                for id in ids:
                    id=id[0]
                    self.cur.execute(f"UPDATE date_pay SET name_pupil='{new_name}' WHERE id='{id}';")
        elif mode=='name_group':
            ex=self.cur.execute(f"SELECT id FROM date_pay WHERE id_pupil='{id_pupil}' and id_group='{id_group}';")
            ids=ex.fetchall()
            if ids!=[]:
                for id in ids:
                    id=id[0]
                    self.cur.execute(f"UPDATE date_pay SET name_pupil='{new_name}' WHERE id='{id}';")
        self.close()

    def update_date_w(self, new_date_w, old_date_w):
        
        mas_pupil=self.get_pupil_workoutGroup(old_date_w)
        self.open('pupil_workout')
        if mas_pupil != None:
            for i in range(len(mas_pupil)):
                # mas - двумерный массив
                # mas[i][0] - имя ученика
                # mas[i][1] - дата занятия
                id_pupil = mas_pupil[i][0]
                date_ex = mas_pupil[i][1]
                self.cur.execute(
                    f"UPDATE pupil_workout SET date_w='{new_date_w}' WHERE date_w='{old_date_w}' AND id_pupil='{id_pupil}' AND date_ex='{date_ex}';")
        self.close()
        mas_teacher=self.get_teacher_workoutGroup(old_date_w)
        self.open('pupil_workout')
        if mas_teacher!=None:
            for name_teacher in mas_teacher:
                self.cur.execute(
                    f"UPDATE teacher_workout SET date_w='{new_date_w}' WHERE date_w='{old_date_w}' AND teacher='{name_teacher}';")
        self.close()

    def update_date_ex(self, keyb_in, id_pupil, date_w):
        ki = keyb_in['inline_keyboard']
        self.open('pupil_workout')
        for i in range(len(ki)):
            row = ki[i]
            if len(row) > 1:
                presence = row[1]['text']
                if presence == self.emoji("yes"):
                    presence = 1
                elif presence == self.emoji("no"):
                    presence = 0
                date_ex = row[1]['callback_data']
                if presence == 1:
                
                    id = self.cur.execute(
                        f"SELECT id FROM pupil_workout WHERE id_pupil='{id_pupil}' AND date_w='{date_w}' AND date_ex='{date_ex}';")
                    id = id.fetchone()
                    pupil=self.get_data_pupil("name_pupil",id_pupil,False)
                    
                    if id == None:
                        self.cur.execute(
                            f"INSERT INTO pupil_workout (date_w,date_ex,id_pupil,pupil,presence) VALUES ('{date_w}','{date_ex}','{id_pupil}','{name_pupil}','0');")
                elif presence == 0:
                    id = self.cur.execute(
                        f"SELECT id FROM pupil_workout WHERE id_pupil='{id_pupil}' AND date_w='{date_w}' AND date_ex='{date_ex}';")
                    id = id.fetchone()
                    if id != None:
                        self.cur.execute(f"DELETE FROM pupil_workout WHERE id='{id[0]}';")
        self.close()
    
    def check_is_accomp(self,keyb_in):
        ki = keyb_in['inline_keyboard']
        # проверяем можно ли отметить группу:
        accomp=False
        num_pupil = 0
        no_presence = 0
        for i in range(len(ki)):
            row = ki[i]
            if len(row) > 1:
                num_pupil += 1
                presence = row[1]['text']
                if presence == self.emoji("no"):
                    no_presence += 1
        # если не все дети отсутствовали
        if num_pupil > no_presence:
            # группу можно провести
            accomp=True
        return accomp
    
    def check_is_accomp2(self,id_group,mdate):
        self.open("date_group")
        ex = self.cur.execute(
                        f"SELECT accomplished FROM date_group WHERE id_group='{id_group}' AND date='{mdate}';")
        accomp = ex.fetchone()
        self.close()
        if accomp!=None:
            accomp=accomp[0]
            if accomp=="1":
                return True
            else:
                return False
        else:
            mas_date=sit.searchWord(mdate," ")
            mdate=mas_date[0]
            mtime=mas_date[1] #-cкорее всего просто буква t
            self.open("presence_pupil")
            # не нашли accomp либо потому что платим за дату и не знаем время занятия
            # либо потому что действительно нет информации о состоявшейся группе
            ex = self.cur.execute(
                        f"SELECT time FROM presence_pupil WHERE id_group='{id_group}' AND date='{mdate}';")
            mtime = ex.fetchone()
            # проверяем потеряли ли время
            self.close()
            if mtime!=None:
                # если сюда зашли, точно потеряли время и сейчас его нашли
                if len(mtime)==1:
                    mtime=mtime[0]
                    mdate=mdate+" "+mtime
                    self.open("date_group")
                    ex = self.cur.execute(
                        f"SELECT accomplished FROM date_group WHERE id_group='{id_group}' AND date='{mdate}';")
                    accomp = ex.fetchone()
                    self.close()
                    if accomp!=None:
                        accomp=accomp[0]
                        if accomp=="1":
                            return True
                        else:
                            return False
                    else:
                        return False
                else:
                    return False
            else:
                return False
    
    def delete_date_in_group(self,id_group,mdate):
        self.open("date_group")
        ex = self.cur.execute(
                        f"DELETE FROM date_group WHERE id_group='{id_group}' AND date='{mdate}';")
        mdate2=sit.searchWord(mdate," ")
        mtime=mdate2[1]
        new_mdate=mdate2[0]
        ex = self.cur.execute(
                        f"DELETE FROM presence_pupil WHERE id_group='{id_group}' AND date='{new_mdate}' AND time='{mtime}';")
        ex = self.cur.execute(
                        f"DELETE FROM notes WHERE id_group='{id_group}' AND date='{mdate}';")
        
        
        self.close()
    
    def update_presence_pupil(self,keyb_in,mtype,my_date,id_group,accomp):
        mas_date=sit.searchWord(my_date," ")
        mdate=mas_date[0]
        mtime=mas_date[1]
    
        ki = keyb_in['inline_keyboard']

        if accomp==True:
            self.open("presence_pupil")
            for i in range(len(ki)):
                row = ki[i]
                if len(row) > 1:
                    presence = row[1]['text']
                    workout=0
                    if presence == self.emoji("yes"):
                        presence = 1
                    elif presence == self.emoji("no"):
                        presence = 0
                        
                        # if mtype=="Дисконт":
                            # workout=0
                        # else:
                            # workout = 1
                    id_pupil = row[1]['callback_data']
                    name_pupil=self.get_data_pupil("name_pupil",id_pupil,False)
                    id = self.cur.execute(
                        f"SELECT id FROM presence_pupil WHERE id_pupil='{id_pupil}' AND date='{mdate}' AND time='{mtime}' AND id_group='{id_group}';")
                    id = id.fetchone()
                    if id == None:
                        name_group=self.get_data_group2("name_group",id_group,False)
                        self.cur.execute(
                            f"INSERT INTO presence_pupil (date,time,id_pupil,name_pupil,id_group,name_group,presence,workout) VALUES ('{mdate}', '{mtime}','{id_pupil}','{name_pupil}','{id_group}','{name_group}','{presence}','{workout}');")
                        # self.equal_budget(name_group,name_pupil)
                    elif my_date != None:
                        self.cur.execute(
                            f"UPDATE presence_pupil SET presence='{presence}',workout='{workout}' WHERE id='{id[0]}';")
            self.close()
        self.set_accomplished_group(my_date, id_group, accomp)
            
   
    
    def update_workout(self,id_np,id_group,my_date):
        mas_date=sit.searchWord(my_date," ")
        mdate=mas_date[0]
        mtime=mas_date[1]
        self.open("presence_pupil")
        ex = self.cur.execute(
                        f"SELECT must_pay FROM presence_pupil WHERE id_pupil='{id_np}' AND date='{mdate}' AND time='{mtime}' AND id_group='{id_group}';")
        mp = ex.fetchone()
        mp=int(mp[0])
        ex = self.cur.execute(
                        f"SELECT presence FROM presence_pupil WHERE id_pupil='{id_np}' AND date='{mdate}' AND time='{mtime}' AND id_group='{id_group}';")
        presence = ex.fetchone()
        presence=int(presence[0])
        
        workout=0
        if presence==0:
            if mp>0:
                workout=1
                self.cur.execute(
                            f"UPDATE presence_pupil SET workout='{workout}' WHERE id_pupil='{id_np}' AND date='{mdate}' AND time='{mtime}' AND id_group='{id_group}';")
            
        self.close()
    
    def set_date_in_group(self,id_group,date,number):
        name_group=self.get_data_group2("name_group",id_group)
        self.open("date_group")
        mdate=sit.searchWord(date," ")
        ntime=mdate[1]
        ndate=mdate[0]
        number=int(number)
        mas_date=[]
        
        for i in range(number):
            ndate_constr=datetime.datetime.strptime(ndate,"%Y-%m-%d")
            next_date=(ndate_constr+datetime.timedelta(days=7*i)).strftime("%Y-%m-%d")
            mas_date.append(next_date)
            
        for date in mas_date: 
            mdate=date+" "+ntime
            ex = self.cur.execute(
                        f"SELECT id_group FROM date_group WHERE id_group='{id_group}' AND date='{mdate}'")
            id = ex.fetchone()
            if id!=None:
                self.close()
                return False
        for date in mas_date:
            mdate=date+" "+ntime
            self.cur.execute(f"INSERT INTO date_group (id_group,name_group,date,accomplished) VALUES ('{id_group}','{name_group}','{mdate}','0');")  
        self.close()
        return True
        
    
    def set_accomplished_group(self,date,id_group,accomp):
        mas_date=sit.searchWord(date," ")
        mdate=mas_date[0]
        mtime=mas_date[1]
        
        if accomp==True:
            accomp=1
        elif accomp==False:
            accomp=0
        name_group=self.get_data_group2("name_group",id_group)
        self.open("date_group")
        id=self.cur.execute(f"SELECT id_group FROM date_group WHERE date='{date}' AND id_group='{id_group}';")
        id=id.fetchone()
        if id==None:
            self.cur.execute(f"INSERT INTO date_group (id_group,date,name_group,accomplished) VALUES ('{id_group}','{date}','{name_group}','{accomp}');")
        else:
            self.cur.execute(f"UPDATE date_group SET accomplished='{accomp}' WHERE id_group='{id[0]}';")
        # если группа отмечена как отсутствующая
        # if accomp==0 and mode!=None:
        if accomp==0:
            ex=self.cur.execute(f"SELECT id_pupil FROM pupil_group WHERE id_group='{id_group}';")
            id_nps=ex.fetchall()
            if id_nps!=[]:
                for id_np in id_nps:
                    id_np=id_np[0]
                    id=self.cur.execute(f"SELECT id FROM presence_pupil WHERE date='{mdate}' AND time='{mtime}' AND id_pupil='{id_np}' AND id_group='{id_group}';")
                    id=id.fetchone()
                    np=self.get_data_pupil("name_pupil",id_np,False)
                    if id==None:
                        self.cur.execute(f"INSERT INTO presence_pupil (date,time,id_pupil,name_pupil,id_group,name_group,presence,workout,must_pay,indeed_pay) VALUES ('{mdate}','{mtime}','{id_np}','{np}','{id_group}','{name_group}','-1','0','0','0');")
                    else:
                        self.cur.execute(f"UPDATE presence_pupil SET presence='-1', workout='0',must_pay='0',indeed_pay='0' WHERE id='{id[0]}';")
        self.close()

    def update_budget(self,mtype,id_group,date,accomp):
        mas_date=sit.searchWord(date," ")
        mdate=mas_date[0]
        mtime=mas_date[1]
    
        if accomp==True:
            accomp=1
        elif accomp==False:
            accomp=0
        
        self.open("pupil_group")
        ex = self.cur.execute(f"SELECT id_pupil FROM pupil_group WHERE id_group='{id_group}';")
        id_nps = ex.fetchall()
        self.close()
        for id_np in id_nps:
            id_np=id_np[0]
            self.transfer_datePay(id_np,id_group,date,accomp)
            # if accomp==1:
            self.update_mustPayEx(id_np,id_group,date)
            self.update_indeedPayEx(id_np,id_group,date)
            self.update_workout(id_np,id_group,date)
            self.calculate_budget(id_np,id_group)
            
    def update_presence_pupil2(self, column, value, id_pupil, name_group):
        self.open('presence_pupil')
        if name_group == None:
            self.cur.execute(
                f"UPDATE presence_pupil SET {column}='{value}' WHERE id_pupil='{id_pupil}';")
        else:
            self.cur.execute(
                f"UPDATE presence_pupil SET {column}='{value}' WHERE id_pupil='{id_pupil}' AND name_group='{name_group}';")
        self.close()
    

    def update_settings(self, weekday):
        self.open("settings")
        id = self.cur.execute(f"SELECT weekday FROM settings")
        id = id.fetchone()
        if id == None:
            self.cur.execute(f"INSERT INTO settings (weekday) VALUES ('{weekday}');")
        else:
            self.cur.execute(f"UPDATE settings SET weekday='{weekday}';")
        self.close()

    def updateUser_byChatId(self, field, value, chat_id):
        self.open("users")
        self.cur.execute(f"UPDATE users SET '{field}'='{value}' WHERE chat_id='{chat_id}';")
        self.close()


    def getUser_byChatId(self, value, chat_id):
        self.open("users")
        ex = self.cur.execute(f"SELECT {value} FROM users WHERE chat_id='{chat_id}';")
        ex = ex.fetchone()
        if ex!=None:
            ex = ex[0]
        self.close()
        return ex


    def update_teacher_group(self, keyb_in, id_group):
        ki = keyb_in['inline_keyboard']
        self.open('teacher_group')
        for i in range(len(ki)):
            row = ki[i]
            if len(row) > 1:
                presence = row[1]['text']
                if presence == self.emoji("yes"):
                    presence = 1
                elif presence == self.emoji("no"):
                    presence = 0
                name_teacher = row[1]['callback_data']

                id = self.cur.execute(
                    f"SELECT id FROM teacher_group WHERE id_group='{id_group}' AND teacher='{name_teacher}';")
                id = id.fetchone()
                if id == None and presence == 1:
                    name_group=self.get_data_group2("name_group",id_group,False)
                    ex = self.cur.execute(
                        f"INSERT INTO teacher_group (teacher,study_group,id_group) VALUES ('{name_teacher}','{name_group}','{id_group}');")
                elif id != None and presence == 0:
                    self.cur.execute(
                        f"DELETE FROM teacher_group WHERE id_group='{id_group}' AND teacher='{name_teacher}';")
        self.close()

    def update_teacher_group2(self, column, id_group, new_name, teacher):
        self.open('teacher_group')
        self.cur.execute(
            f"UPDATE teacher_group SET {column}='{new_name}' WHERE teacher='{teacher}' AND id_group='{id_group}';")
        self.close()

    def update_teacher_workout(self, keyb_in, date_w):
        ki = keyb_in['inline_keyboard']
        self.open('teacher_workout')
        for i in range(len(ki)):
            row = ki[i]
            if len(row) > 1:
                presence = row[1]['text']
                if presence == self.emoji("yes"):
                    presence = 1
                elif presence == self.emoji("no"):
                    presence = 0
                name_teacher = row[1]['callback_data']

                id = self.cur.execute(
                    f"SELECT id FROM teacher_workout WHERE date_w='{date_w}' AND teacher='{name_teacher}';")
                id = id.fetchone()
                if id == None and presence == 1:
                    ex = self.cur.execute(
                        f"INSERT INTO teacher_workout (teacher,date_w) VALUES ('{name_teacher}','{date_w}');")
                elif id != None and presence == 0:
                    self.cur.execute(
                        f"DELETE FROM teacher_workout WHERE date_w='{date_w}' AND teacher='{name_teacher}';")
        self.close()

    def get_name_pupil(self,id):
        self.open('pupil')
        ex=self.cur.execute(f"SELECT name_pupil FROM pupil WHERE id='{id}';")
        b=ex.fetchone()
        self.close()
        return b[0]
    
    def get_withoutPayPupil(self,ng):
        self.open('pupil_group')
        ex=self.cur.execute(f"SELECT name_pupil FROM pupil_group WHERE name_group='{ng}';")
        nps=ex.fetchall()
        mas=[]
        if nps!=None:
            for np in nps:
                np=np[0]
                ex=self.cur.execute(f"SELECT budget FROM pupil_group WHERE name_pupil='{np}' AND name_group='{ng}';")
                ab=ex.fetchone()
                if ab!=None:
                    ab=ab[0]
                    if int(ab)<=0:
                        mas.append(np)
        self.close()
        if mas!=[]:
            nps=mas
            return nps
        
    def get_notify(self,ng):
        self.open('my_group')
        ex=self.cur.execute(f"SELECT is_notify FROM my_group WHERE name_group='{name_group}';")
        b=ex.fetchone()
        self.close()
        return b[0]
    
    def get_common_statistic(self):
        self.open("pupil_group")
        
        stat=Statistic()
        
        ex=self.cur.execute(f"SELECT id FROM pupil_group;")
        mid=ex.fetchall()
        stat.number_pupil=len(mid)
        
        ex=self.cur.execute(f"SELECT name_group FROM my_group WHERE type IS NULL OR type='Обычная';")
        ngs=ex.fetchall()
        stat.number_group=len(ngs)
        
        ex=self.cur.execute(f"SELECT name_group FROM my_group WHERE type='Дисконт';")
        dngs=ex.fetchall()
        stat.number_dgroup=len(dngs)
        
        stat.number_pupil_group=0
        for ng in ngs:
            ex=self.cur.execute(f"SELECT id FROM pupil_group WHERE name_group='{ng[0]}';")
            mid=ex.fetchall()
            # сколько учеников ходит в обычные группы
            stat.number_pupil_group+=len(mid)
        
        stat.number_pupil_dgroup=0
        for dng in dngs:
            ex=self.cur.execute(f"SELECT id FROM pupil_group WHERE name_group='{dng[0]}';")
            mid=ex.fetchall()
            # сколько учеников ходит в дисконтные группы
            stat.number_pupil_dgroup+=len(mid)  
        
        # сколько получаем максимум от обычных групп в неделю
        stat.max_pay=stat.number_pupil_group*600
         # сколько получаем максимум от дисконтных групп в неделю
        stat.max_dpay=stat.number_pupil_dgroup*300
        
        # сколько получаем максимум от обычных групп в месяц
        stat.max_pay_month=stat.max_pay*4
         # сколько получаем максимум от дисконтных групп в месяц
        stat.max_dpay_month=stat.max_dpay*4
       
        self.close()
        return stat
        
    def get_stat_income(self,st_date,fin_date):
        index1 = sit.searchIndex(st_date, "-")
        st_year=st_date[:4]
        st_month = st_date[5:index1[1]]
        st_day = st_date[index1[1] + 1:]
        
        index1 = sit.searchIndex(fin_date, "-")
        fin_year=fin_date[:4]
        fin_month = fin_date[5:index1[1]]
        fin_day = fin_date[index1[1] + 1:]
        
        st_date=datetime.date(int(st_year),int(st_month),int(st_day))
        fin_date=datetime.date(int(fin_year),int(fin_month),int(fin_day))
        delta=datetime.timedelta(days=1)

        curr=st_date
        mas_date=[]
        while curr<=fin_date:
            mas_date.append(curr)
            curr+=delta
           
        income=0
        self.open("presence_pupil")
        for md in mas_date:
            md=str(md)
            ex=self.cur.execute(f"SELECT id FROM presence_pupil WHERE date='{md}';")
            mids=ex.fetchall()
            if mids!=[]:
                for mid in mids:
                    mid=mid[0]
                    ex=self.cur.execute(f"SELECT pay FROM presence_pupil WHERE id='{mid}';")
                    pay=ex.fetchone()
                    if pay!=None:
                        pay=int(pay[0])
                        income+=pay
        self.close()
        return income
        
    def get_group_price(self,id_pupil):
        self.open("pupil_group")
        ex=self.cur.execute(f"SELECT id_group FROM pupil_group WHERE id_pupil='{id_pupil}';")
        ngs=ex.fetchall()
        
        m_prices=[]
        m_ngs=[]
        for ng in ngs:
            ng=ng[0]
            if ng!="нет группы":
                ex=self.cur.execute(f"SELECT price FROM pupil_group WHERE id_pupil='{id_pupil}' AND id_group='{ng}';")
                price=ex.fetchone()
                price=price[0]
                
                m_ngs.append(ng)
                m_prices.append(price)
        if m_ngs!=[]:
            return m_ngs,m_prices
        self.close()    
        
        # self.open("presence_pupil")
        # ids=self.cur.execute(f"SELECT id FROM pupil_group WHERE name_group='{ng[0]}';")
        
    # def update_stat_pay(self,name_group,date):
        # self.open('presence_pupil')
        # date=self.cur.execute(f"SELECT date FROM presence_pupil WHERE date='{date}' AND name_group='{name_group}';")
        # old_price=ex.fetchone()
        # word=sit.searchWord(date," ")
        # date=word[0]
        # self.open()
    
        # self.open("statistic")
        # price=int(price)
        
        
        # year,month,day = (int(x) for x in date.split('-'))
        # wday=datetime.datetime(year,month,day).strftime('%a')
        
        # ex=self.cur.execute(f"SELECT after_pay FROM statistic WHERE date='{date}';")
        # old_price=ex.fetchone()
        # if old_price==None:
            # self.cur.execute(f"INSERT INTO statistic (date,day,after_pay,pre_pay) VALUES ('{date}','{wday}','{price}','{0}');")
        # else:
            # old_price=old_price[0]
            # old_price=int(old_price)
            # price+=old_price
            # self.cur.execute(f"UPDATE statistic SET after_pay='{price}' WHERE date='{date}';")
        # self.close()
        
    # def equal_stat_pay(self,date):
        # word=sit.searchWord(date," ")
        # date=word[0]
    
        # self.open("statistic")
        # ex=self.cur.execute(f"SELECT after_pay FROM statistic WHERE date='{date}';")
        # after_pay=ex.fetchone()
        # if after_pay!=None:
            # after_pay=after_pay[0]
            # self.cur.execute(f"UPDATE statistic SET pre_pay='{after_pay}' WHERE date='{date}';")
            # self.close()
    
    # def reset_stat_pay(self,date):
        # word=sit.searchWord(date," ")
        # date=word[0]
        # self.open("statistic")
        # ex=self.cur.execute(f"SELECT pre_pay FROM statistic WHERE date='{date}';")
        # pre_pay=ex.fetchone()
        # if pre_pay!=None:
            # pre_pay=pre_pay[0]
            # self.cur.execute(f"UPDATE statistic SET after_pay='{pre_pay}' WHERE date='{date}';")
            # self.close()

    # рассчитывает сколько денег ученик ДЕЙСТВИТЕЛЬНО заплатил нам
    def update_indeedPayEx(self,id_np,id_group,date):
        mas_date=sit.searchWord(date," ")
        mdate=mas_date[0]
        mtime=mas_date[1]
        self.open('presence_pupil')
        ex=self.cur.execute(f"SELECT presence FROM presence_pupil WHERE id_group='{id_group}' AND id_pupil='{id_np}' AND date='{mdate}';")
        presence=ex.fetchone()
        if presence!=None:
            presence=presence[0]
            ex=self.cur.execute(f"SELECT price FROM pupil_group WHERE id_group='{id_group}' AND id_pupil='{id_np}';")
            price=ex.fetchone()[0]
            
            ex=self.cur.execute(f"SELECT type FROM my_group WHERE id='{id_group}';")
            mtype=ex.fetchone()[0]
            
            ex=self.cur.execute(f"SELECT id FROM date_pay WHERE id_group='{id_group}' AND id_pupil='{id_np}' AND date_ex='{mdate}';")
            id=ex.fetchone()
            
            if mtype!="Дисконт":
                if id!=None:
                    self.cur.execute(f"UPDATE presence_pupil SET indeed_pay='{price}' WHERE date='{mdate}' AND id_pupil='{id_np}' AND id_group='{id_group}';")
                else:
                    self.cur.execute(f"UPDATE presence_pupil SET indeed_pay='0' WHERE date='{mdate}' AND id_pupil='{id_np}' AND id_group='{id_group}';")
            else:
                if id!=None:
                    if int(presence)==1:
                        self.cur.execute(f"UPDATE presence_pupil SET indeed_pay='{price}' WHERE date='{mdate}' AND id_pupil='{id_np}' AND id_group='{id_group}';")
                    else:  
                        self.cur.execute(f"UPDATE presence_pupil SET indeed_pay='0' WHERE date='{mdate}' AND id_pupil='{id_np}' AND id_group='{id_group}';")
                else:
                    self.cur.execute(f"UPDATE presence_pupil SET indeed_pay='0' WHERE date='{mdate}' AND id_pupil='{id_np}' AND id_group='{id_group}';")
            self.close()
    # рассчитывает сколько денег ученик ДОЛЖЕН заплатить нам
    def update_mustPayEx(self,id_np,id_group,date):
        accomp=self.check_is_accomp2(id_group,date)
        mas_date=sit.searchWord(date," ")
        mdate=mas_date[0]
        mtime=mas_date[1]
        self.open('presence_pupil')
        ex=self.cur.execute(f"SELECT presence FROM presence_pupil WHERE id_group='{id_group}' AND id_pupil='{id_np}' AND date='{mdate}';")
        presence=ex.fetchone()
        
        if presence!=None:
            presence=presence[0]
            ex=self.cur.execute(f"SELECT price FROM pupil_group WHERE id_group='{id_group}' AND id_pupil='{id_np}';")
            price=ex.fetchone()[0]
            
            ex=self.cur.execute(f"SELECT type FROM my_group WHERE id='{id_group}';")
            mtype=ex.fetchone()[0]
            if mtype=="Обычная":
                if accomp==False:
                    self.cur.execute(f"UPDATE presence_pupil SET must_pay='0' WHERE date='{mdate}' AND id_pupil='{id_np}' AND id_group='{id_group}';")
                else:
                    ex=self.cur.execute(f"SELECT pay FROM date_pay WHERE id_group='{id_group}' AND id_pupil='{id_np}' AND date_ex='{mdate}';")
                    pay=ex.fetchone()
                        # нет оплаты и не пришел
                    if pay==None and int(presence)==0:
                        self.cur.execute(f"UPDATE presence_pupil SET must_pay='0' WHERE date='{mdate}' AND id_pupil='{id_np}' AND id_group='{id_group}';")
                    else:
                        # нет оплаты и пришел
                        # есть оплата и пришел
                        # есть оплата и не пришел
                        self.cur.execute(f"UPDATE presence_pupil SET must_pay='{price}' WHERE date='{mdate}' AND id_pupil='{id_np}' AND id_group='{id_group}';")
                    
            else:
                if int(presence)==1:
                    self.cur.execute(f"UPDATE presence_pupil SET must_pay='{price}' WHERE date='{mdate}' AND id_pupil='{id_np}' AND id_group='{id_group}';")
                else:  
                    self.cur.execute(f"UPDATE presence_pupil SET must_pay='0' WHERE date='{mdate}' AND id_pupil='{id_np}' AND id_group='{id_group}';")
    
    

#перенос оплаты в конец в случае отмены занятия
#перенос оплаты с конца в случае отсутствия оплаты в день занятия
    def transfer_datePay(self,id_np,id_group,date_ex,accomp):
        self.open("date_pay")
        
        date_ex=sit.searchWord(date_ex," ")
        time_ex=date_ex[1]
        date_ex0=date_ex[0]
        
        ex=self.cur.execute(f"SELECT id FROM date_pay WHERE id_pupil='{id_np}' and id_group='{id_group}' and date_ex='{date_ex0}';")
        id=ex.fetchone()
        
        ex=self.cur.execute(f"SELECT day FROM my_group WHERE id='{id_group}';")
        day=ex.fetchone()[0]
        if id!=None:
            #если оплата есть
            id=id[0]
            #проверяем состоялось ли занятие
            if accomp==0:
                #если не состоялось
                #находим дату последней оплаты
                ex=self.cur.execute(f"SELECT date_ex FROM date_pay WHERE id_group='{id_group}' AND id_pupil='{id_np}' ORDER BY date_ex DESC LIMIT 1;")
                de=ex.fetchone()
                if de!=None:
                    #если она есть
                    de=de[0]
                    j=1
                    date_obj = datetime.datetime.strptime(de, '%Y-%m-%d')
                    while True:
                        weekday=(date_obj+datetime.timedelta(days=j)).strftime('%a')
                        if day==weekday:
                            year1=(date_obj+ datetime.timedelta(days=j)).strftime('%Y')
                            month1=(date_obj+ datetime.timedelta(days=j)).strftime('%m')
                            day1=(date_obj+ datetime.timedelta(days=j)).strftime('%d')
                            d2 = datetime.date(int(year1),int(month1),int(day1))
                            new_date_ex=str(d2)
                            self.cur.execute(
                                            f"UPDATE date_pay SET date_ex='{new_date_ex}' WHERE date_ex='{date_ex0}' AND id_pupil='{id_np}' AND id_group='{id_group}';")
                                    
                            break
                        j+=1
            else:
                pass
                
        else:
            # если оплаты нет
            #проверяем состоялось ли занятие
            if accomp==1:
                # если состоялось, ищем последнюю оплату
                ex=self.cur.execute(f"SELECT date_ex FROM date_pay WHERE id_group='{id_group}' AND id_pupil='{id_np}' ORDER BY date_ex DESC LIMIT 1;")
                de=ex.fetchone()
                if de!=None:
                    #если она есть
                    de=de[0]
                    
                    #проверяем чтобы дата оплаты была позже даты занятия
                    date_pay = datetime.datetime.strptime(de, '%Y-%m-%d')
                    date_ex=datetime.datetime.strptime(date_ex0, '%Y-%m-%d')
                    delta = date_pay - date_ex
                    # если группа создана сегодня или раньше
                    if delta.days > 0:
                        self.cur.execute(
                                                f"UPDATE date_pay SET date_ex='{date_ex0}' WHERE date_ex='{de}' AND id_pupil='{id_np}' AND id_group='{id_group}';")
        self.close()                            
                    
                    
                
        #
    
        # self.open('date_pay')
        
        # mas_date=sit.searchWord(date," ")
        # mdate=mas_date[0]
        # mtime=mas_date[1]
        
        # ex=self.cur.execute(f"SELECT type FROM my_group WHERE name_group='{name_group}';")
        # type=ex.fetchone()[0]
        
        # ex=self.cur.execute(f"SELECT day FROM my_group WHERE name_group='{name_group}';")
        # day=ex.fetchone()[0]
        
        # ex=self.cur.execute(f"SELECT presence FROM presence_pupil WHERE name_group='{name_group}' AND name_pupil='{np}' AND date='{mdate}';")
        # presence=int(ex.fetchone()[0])
        
        # # айди записи оплаты в дату занятия
        # ex=self.cur.execute(f"SELECT id FROM date_pay WHERE name_group='{name_group}' AND name_pupil='{np}' AND date_ex='{mdate}';")
        # mid_ex=ex.fetchone()
        
        
        # if type=="Дисконт" and presence==0 and mid_ex!=None:
            # mid_ex=mid_ex[0]
            # ex=self.cur.execute(f"SELECT date_ex FROM date_pay WHERE name_group='{name_group}' AND name_pupil='{np}' ORDER BY date_ex DESC LIMIT 1;")
            # de=ex.fetchone()
            # if de!=None:
                # de=de[0]
                # j=0
                # date_start_obj = datetime.datetime.strptime(date_ex, '%Y-%m-%d')
                # while True:
                    # weekday=(date_start_obj+datetime.timedelta(days=j)).strftime('%a')
                    # if day==weekday:
                        # year1=(date_start_obj+ datetime.timedelta(days=j)).strftime('%Y')
                        # month1=(date_start_obj+ datetime.timedelta(days=j)).strftime('%m')
                        # day1=(date_start_obj+ datetime.timedelta(days=j)).strftime('%d')
                        # d2 = datetime.date(int(year1),int(month1),int(day1))
                        # new_date_ex=str(d2)
                        # self.cur.execute(
                                        # f"UPDATE date_pay SET date_ex='{mdate}' WHERE date_ex='{de}' AND name_pupil='{np}' AND name_group='{name_group}';")
                                
                        # self.cur.execute(f"INSERT INTO date_pay (date_p,date_ex,pay,name_pupil,name_group) VALUES ('{date_p}','{date_ex}','{min_price}','{name_pupil}','{name_group}');")
                        # break
                    # j+=1
                # print(de[0])
        
        # print(date)
       
        # ex=self.cur.execute(f"SELECT date_ex FROM date_pay WHERE name_group='{name_group}' AND name_pupil='{np}' ORDER BY date_ex DESC;")
        # des=ex.fetchall()
        # print(des)
        # if date_p!=None:
            # date_p=date_p[0]
            # ex=self.cur.execute(f"SELECT date_ex FROM date_pay WHERE name_group='{name_group}' AND name_pupil='{np}' AND date_p='{date_p}' ORDER BY date_ex DESC ;")
            # des=ex.fetchall()
            # print(des)
            
        
    
    def get_pay(self,date_ex,id_group,id_pupil):
        date_ex=sit.searchWord(date_ex," ")
        self.open("date_pay")          
        ex=self.cur.execute(f"SELECT id FROM date_pay WHERE id_group='{id_group}' AND id_pupil='{id_pupil}' AND date_ex='{date_ex[0]}';")
        id=ex.fetchone()
        
        if id==None:
            date_start_obj = datetime.datetime.strptime(date_ex[0], '%Y-%m-%d')
            ex=self.cur.execute(f"SELECT date_ex FROM date_pay WHERE id_pupil='{id_pupil}' AND id_group='{id_group}';")
            date_ex=ex.fetchall()
            if date_ex!=[]:
                for de in date_ex:
                    de=de[0]
                    # создаем объект даты
                    date_fin_obj = datetime.datetime.strptime(de, '%Y-%m-%d')
                    delta=date_fin_obj-date_start_obj
                    # смотрим есть ли оплаты далее
                    if delta.days>0:
                        # если есть
                        self.close()
                        return self.emoji("pay_exist") 
            self.close()
            return self.emoji("no_pay_exist")
        else:
            self.close()
            return self.emoji("pay_exist")
        
    def get_dateEx_fromDateP(self,name_group,name_pupil,date_p):
        self.open("date_pay")
        ex=self.cur.execute(f"SELECT date_ex FROM date_pay WHERE name_group='{name_group}' AND name_pupil='{name_pupil}' AND date_p='{date_p}';")
        date=ex.fetchall()
        if date!=[]:
            mas=[]
            for d in date:
                d=d[0]
                mas.append(d)
            date=mas
            return date
        self.close()
        return date
    
    # отображает даты оплаченных занятий по отдельности
    def get_datePay(self,id_group,id_pupil):
    
        self.open("date_pay")
        ex=self.cur.execute(f"SELECT date_p FROM date_pay WHERE id_group='{id_group}' AND id_pupil='{id_pupil}' ORDER BY date_ex ASC;")
        date_p=ex.fetchall()
        
        ex=self.cur.execute(f"SELECT date_ex FROM date_pay WHERE id_group='{id_group}' AND id_pupil='{id_pupil}' ORDER BY date_ex ASC;")
        date_ex=ex.fetchall()
        
        ex=self.cur.execute(f"SELECT pay FROM date_pay WHERE id_group='{id_group}' AND id_pupil='{id_pupil}' ORDER BY date_ex ASC;")
        pay_ex=ex.fetchall()
        
        # mas[i][0] - дата оплаты
        # mas[i][1] - дата оплаченного занятия
        # mas[i][2] - цена оплаченного занятия
        
        # mas_word[i][0] - дата оплаты для пользователя
        # mas_word[i][1] - дата оплаченного занятия для пользователя
        big_mas=[]
        mas=[]
        mas_raw=[]
        inner_mas=[]
        counter=0
        for i in range(len(date_p)):
            counter+=1
            inner_mas.append(date_p[i][0])
            inner_mas.append(date_ex[i][0])
            inner_mas.append(pay_ex[i][0])
            mas.append(inner_mas)
            mas_raw.append(inner_mas)
            inner_mas=[]
            if counter>10:
                big_mas.append(mas)
                mas=[]
                counter=0
            
        big_mas_w=[]
        mas_word=[]
        inner_mas_w=[]
        counter=0
        
        for m in mas_raw:
            counter+=1
            nm=sit.searchWord(m[0],'-')
            month=nm[1]
            day=nm[2]
            inner_mas_w.append(day+'.'+month)

            im=sit.searchWord(m[1],'-')
            month=im[1]
            day=im[2]
            inner_mas_w.append(day+'.'+month)
            
            mas_word.append(inner_mas_w)
            inner_mas_w=[]
            if counter>10:
                big_mas_w.append(mas_word)
                mas_word=[]
                counter=0
        self.close()
        big_mas.append(mas)
        big_mas_w.append(mas_word)
        return big_mas,big_mas_w
            
    # Позволяет получить списки оплаченных занятий
    # отсортированных по дате оплате
    # def get_datePay(self,name_group,name_pupil):
        # self.open("date_pay")
        # ex=self.cur.execute(f"SELECT date_p FROM date_pay WHERE name_group='{name_group}' AND name_pupil='{name_pupil}' ORDER BY date_ex ASC;")
        # date=ex.fetchall()
        # mas=[]
        # middle_mas=[]
        # inner_mas=[]
        # all_pay=0
        # flag=''
        # # убираем из списка date_p повторяшки
        # if date!=[]:
            # for date_p in date:
                # date_p=date_p[0]
                # if mas!=[]:
                    # for i in range(len(mas)):
                        # if date_p == mas[i][0]:
                            # flag='continue'
                # if flag=='continue':
                    # flag=''
                    # continue
                # middle_mas.append(date_p)
                # ex=self.cur.execute(f"SELECT date_ex FROM date_pay WHERE date_p='{date_p}' AND name_group='{name_group}' AND name_pupil='{name_pupil}' ORDER BY date_ex ASC;")
                # date_ex=ex.fetchall()
                # for de in date_ex:
                    # de=de[0]
                    # inner_mas.append(de)
                    # ex=self.cur.execute(f"SELECT pay FROM date_pay WHERE name_group='{name_group}' AND name_pupil='{name_pupil}' AND date_p='{date_p}' AND date_ex='{de}';")
                    # pay=int(ex.fetchone()[0])
                    # all_pay+=pay
                # middle_mas.append(inner_mas)
                # middle_mas.append(all_pay)
                # mas.append(middle_mas)
                
                # all_pay=0
                # inner_mas=[]
                # middle_mas=[]
            # # print(mas)
            # # return mas
        # self.close() 
        
        # mas_word=[]
        # middle_mas_w=[]
        # inner_mas_w=[]
        # for m in mas:
            # nm=sit.searchWord(m[0],'-')
            # month=nm[1]
            # day=nm[2]
            # middle_mas_w.append(day+'.'+month)
            # for im in m[1]:
                # im=sit.searchWord(im,'-')
                # month=im[1]
                # day=im[2]
                # inner_mas_w.append(day+'.'+month)
            # middle_mas_w.append(inner_mas_w)
            # mas_word.append(middle_mas_w)
            # inner_mas_w=[]
            # middle_mas_w=[]
        

        # return mas,mas_word
    
    # def get_datePay(self,name_group,name_pupil):
        # self.open("date_pay")
        # ex=self.cur.execute(f"SELECT date_ex FROM date_pay WHERE name_group='{name_group}' AND name_pupil='{name_pupil}' ORDER BY date_ex ASC;")
        # date=ex.fetchall()
        # mas=[]
        # middle_mas=[]
        # inner_mas=[]
        # all_pay=0
        # flag=''
        # # убираем из списка date_p повторяшки
        # if date!=[]:
            # for d in date:
                # d=d[0]
                # ex=self.cur.execute(f"SELECT date_p FROM date_pay WHERE date_ex='{d}' AND name_group='{name_group}' AND name_pupil='{name_pupil}';")
                # date_p=ex.fetchone()[0]
                # # if mas=[]:
                    # # if date_p in middle_mas:
                        # # break
                # # else:
                # if mas!=[]:
                    # for i in range(len(mas)):
                        # if date_p == mas[i][0]:
                            # flag='break'
                # if flag=='break':
                    # flag=''
                    # continue
                # middle_mas.append(date_p)
                # ex=self.cur.execute(f"SELECT date_ex FROM date_pay WHERE date_p='{date_p}' AND name_group='{name_group}' AND name_pupil='{name_pupil}' ORDER BY date_ex ASC;")
                # date_ex=ex.fetchall()
                # for de in date_ex:
                    # de=de[0]
                    # inner_mas.append(de)
                    # ex=self.cur.execute(f"SELECT pay FROM date_pay WHERE name_group='{name_group}' AND name_pupil='{name_pupil}' AND date_p='{date_p}' AND date_ex='{de}';")
                    # pay=int(ex.fetchone()[0])
                    # all_pay+=pay
                # middle_mas.append(inner_mas)
                # middle_mas.append(all_pay)
                # mas.append(middle_mas)
                
                # all_pay=0
                # inner_mas=[]
                # middle_mas=[]
            # # print(mas)
            # # return mas
        # self.close() 
        
        # mas_word=[]
        # middle_mas_w=[]
        # inner_mas_w=[]
        # for m in mas:
            # nm=sit.searchWord(m[0],'-')
            # month=nm[1]
            # day=nm[2]
            # middle_mas_w.append(day+'.'+month)
            # for im in m[1]:
                # im=sit.searchWord(im,'-')
                # month=im[1]
                # day=im[2]
                # inner_mas_w.append(day+'.'+month)
            # middle_mas_w.append(inner_mas_w)
            # mas_word.append(middle_mas_w)
            # inner_mas_w=[]
            # middle_mas_w=[]
        

        # return mas,mas_word
        
        
        # ex=self.cur.execute(f"SELECT pay FROM date_pay WHERE name_group='{name_group}' AND name_pupil='{name_pupil}' ORDER BY date_p ASC;")
        # pay=ex.fetchall()
        # self.close()
        # datePays=[]
        # if date!=[]:
            # for i in range(len(date)):
                # mas=[]
                # mas.append(date[i][0])
                # mas.append(pay[i][0])
                # datePays.append(mas)
            # return datePays
            
    def get_dateEx(self,id_group):
        locale.setlocale(locale.LC_ALL, 'ru_RU.UTF-8')
        self.open("my_group")
        ex=self.cur.execute(f"SELECT day FROM my_group WHERE id='{id_group}';")
        
        day=ex.fetchone()[0]
        ex=self.cur.execute(f"SELECT date_start FROM my_group WHERE id='{id_group}';")
        date_start=ex.fetchone()[0]
        
        td_year=datetime.date.today().strftime('%Y')
        td_month=datetime.date.today().strftime('%m')
        td_day=datetime.date.today().strftime('%d')
        
        date_st=sit.searchWord(date_start,"-")
        st_year=date_st[0]
        st_month=date_st[1]
        st_day=date_st[2]
        
        date_start_obj = datetime.datetime.strptime(date_start, '%Y-%m-%d')
        d0 = datetime.date(int(td_year),int(td_month),int(td_day))
        d1 = datetime.date(int(st_year),int(st_month),int(st_day))
        delta = d1-d0
        delta2=d0-d0
        if delta.days<=0: 
            i=0
            my_dates=[]
            flag=''
            while True:
                
                weekday=(date_start_obj+datetime.timedelta(days=i)).strftime('%a')
                if day==weekday:
                    
                    year1=(date_start_obj+ datetime.timedelta(days=i)).strftime('%Y')
                    month1=(date_start_obj+ datetime.timedelta(days=i)).strftime('%m')
                    day1=(date_start_obj+ datetime.timedelta(days=i)).strftime('%d')
                    d2 = datetime.date(int(year1),int(month1),int(day1))
                    
                    delta2=d2-d0
                    my_dates.append(str(d2))
                    if delta2.days>0: 
                        break
                i+=1       
            return my_dates

    def set_datePay(self,date_p,data,pay,id_pupil,id_group):
        name_group=self.get_data_group2("name_group",id_group)
        name_pupil=self.get_data_pupil("name_pupil",id_pupil)
        date_ex=data[0]
        number_days=int(data[1])
        pay=int(pay)
        self.open("my_group")
        ex=self.cur.execute(f"SELECT type FROM my_group WHERE id='{id_group}';")
        type=ex.fetchone()[0]
        ex=self.cur.execute(f"SELECT day FROM my_group WHERE id='{id_group}';")
        day=ex.fetchone()[0]
        flag=''
        mas=[]
        
        ex=self.cur.execute(f"SELECT price FROM pupil_group WHERE id_group='{id_group}' AND id_pupil='{id_pupil}';")
        my_price=int(ex.fetchone()[0])
        if number_days==1:
            if pay==my_price:
                flag='add_max_price'
            else:
                flag='no_add'
        elif number_days>1:
            if pay/number_days==my_price:
                flag='add_min_price'
            else:
                flag='no_add'
            
        if flag=='add_max_price':
            ex=self.cur.execute(f"SELECT id FROM date_pay WHERE date_ex='{date_ex}' AND id_pupil='{name_pupil}' AND id_group='{id_group}';")
            mid=ex.fetchone()
            if mid!=None:
                flag='pay_existed'
                # self.cur.execute(f"UPDATE date_pay SET pay='{pay}' WHERE id='{mid[0]}';")
            else:
                self.cur.execute(f"INSERT INTO date_pay (date_p,date_ex,pay,id_pupil,name_pupil,id_group,name_group) VALUES ('{date_p}','{date_ex}','{pay}','{id_pupil}','{name_pupil}','{id_group}','{name_group}');")
        
        elif flag=='add_min_price':
            i=0
            j=0
            # создаем объект даты
            date_start_obj = datetime.datetime.strptime(date_ex, '%Y-%m-%d')
            while True:
                weekday=(date_start_obj+datetime.timedelta(days=j)).strftime('%a')
                if day==weekday:
                    year1=(date_start_obj+ datetime.timedelta(days=j)).strftime('%Y')
                    month1=(date_start_obj+ datetime.timedelta(days=j)).strftime('%m')
                    day1=(date_start_obj+ datetime.timedelta(days=j)).strftime('%d')
                    d2 = datetime.date(int(year1),int(month1),int(day1))
                    date_ex=str(d2)
                    # запись в бд
                    ex=self.cur.execute(f"SELECT id FROM date_pay WHERE date_ex='{date_ex}' AND id_pupil='{id_pupil}' AND id_group='{id_group}';")
                    mid=ex.fetchone()
                    if mid==None:
                        mas.append(date_ex)
                    else:
                        flag='pay_existed'
                        break
                    ###
                    i+=1
                    if i>=number_days:
                        flag='add'
                        break
                j+=1
            if flag=='add':
                for date_ex in mas:
                    self.cur.execute(f"INSERT INTO date_pay (date_p,date_ex,pay,id_pupil,name_pupil,id_group,name_group) VALUES ('{date_p}','{date_ex}','{my_price}','{id_pupil}','{name_pupil}','{id_group}','{name_group}');")
        
        self.close()
        return flag,mas
          
    #deprecated function
    # def transfer_datePay(self,mtype,name_group,date_ex,is_accomp):
        # self.open("presence_pupil")
        # ex=self.cur.execute(f"SELECT day FROM my_group WHERE name_group='{name_group}';")
        # day=ex.fetchone()[0]
        
        # # разделим date_ex на date и time
        # name=sit.searchWord(date_ex," ")
        # mdate=name[0]
        # mtime=name[1]
        
        # # возьмем тех кто присутствовал
        # ex=self.cur.execute(f"SELECT name_pupil FROM presence_pupil WHERE date='{mdate}' AND time='{mtime}' AND name_group='{name_group}' AND presence='1';")
        # name_pupils=ex.fetchall()
        # if name_pupils!=[]:
            # for np in name_pupils:
                # np=np[0]
                # ex=self.cur.execute(f"SELECT id FROM date_pay WHERE date_ex='{mdate}' AND name_pupil='{np}' AND name_group='{name_group}';")
                # mid=ex.fetchone()
                # # если оплаты на занятие нет, то
                # # берем все оплаты у ученика и группы
                # if mid==None:
                    # date_start_obj = datetime.datetime.strptime(mdate, '%Y-%m-%d')
                    # ex=self.cur.execute(f"SELECT date_ex FROM date_pay WHERE name_pupil='{np}' AND name_group='{name_group}';")
                    # date_ex=ex.fetchall()
                    # if date_ex!=[]:
                        # for de in date_ex:
                            # de=de[0]
                            # # создаем объект даты
                            # date_fin_obj = datetime.datetime.strptime(de, '%Y-%m-%d')
                            # delta=date_fin_obj-date_start_obj
                            # # смотрим есть ли оплаты далее
                            # if delta.days>0:
                            # # если есть, перемещаем оплаты на дату присутствия
                                # self.cur.execute(
                                        # f"UPDATE date_pay SET date_ex='{mdate}' WHERE date_ex='{de}' AND name_pupil='{np}' AND name_group='{name_group}';")
                                # break
        # # если занятие не состоялось
        # if is_accomp==False:
            # ex=self.cur.execute(f"SELECT name_pupil FROM pupil_group WHERE name_group='{name_group}';")
            # name_pupils=ex.fetchall()
            # if name_pupils!=[]:
                # for np in name_pupils:
                    # np=np[0]
                    # ex=self.cur.execute(f"SELECT id FROM date_pay WHERE date_ex='{mdate}' AND name_pupil='{np}' AND name_group='{name_group}';")
                    # mid=ex.fetchone()
                    # if mid!=None:
                        # mid=mid[0]
                        # j=1
                        # # создаем объект даты
                        # date_start_obj = datetime.datetime.strptime(mdate, '%Y-%m-%d')
                        # while True:
                            # weekday=(date_start_obj+datetime.timedelta(days=j)).strftime('%a')
                            # if day==weekday:
                                # year1=(date_start_obj+ datetime.timedelta(days=j)).strftime('%Y')
                                # month1=(date_start_obj+ datetime.timedelta(days=j)).strftime('%m')
                                # day1=(date_start_obj+ datetime.timedelta(days=j)).strftime('%d')
                                # d2 = datetime.date(int(year1),int(month1),int(day1))
                                # date_ex=str(d2)
                                
                                # # запись в бд
                                # ex=self.cur.execute(f"SELECT id FROM date_pay WHERE date_ex='{date_ex}' AND name_pupil='{np}' AND name_group='{name_group}';")
                                # mid2=ex.fetchone()
                                # # если такой даты с оплатой нет
                                # if mid2==None:
                                    # # заменяем в старой строчке (mid) дату занятия на новое date_ex
                                    # self.cur.execute(
                                        # f"UPDATE date_pay SET date_ex='{date_ex}' WHERE id='{mid}';")
                                    # break
                            # j+=1
        # # для дисконтных групп   
        # elif mtype=="Дисконт":
            
            # # возьмем учеников из бд зная дату занятия и имя группы
            # # возьмем только тех кто отсутствовал
            # ex=self.cur.execute(f"SELECT name_pupil FROM presence_pupil WHERE date='{mdate}' AND time='{mtime}' AND name_group='{name_group}' AND presence='0';")
            # name_pupils=ex.fetchall()
            # if name_pupils!=[]:
                # for np in name_pupils:
                    # np=np[0]
                    # ex=self.cur.execute(f"SELECT id FROM date_pay WHERE date_ex='{mdate}' AND name_pupil='{np}' AND name_group='{name_group}';")
                    # mid=ex.fetchone()
                    # if mid!=None:
                        # mid=mid[0]
                        # j=1
                        # # создаем объект даты
                        # date_start_obj = datetime.datetime.strptime(mdate, '%Y-%m-%d')
                        # while True:
                            # weekday=(date_start_obj+datetime.timedelta(days=j)).strftime('%a')
                            # if day==weekday:
                                # year1=(date_start_obj+ datetime.timedelta(days=j)).strftime('%Y')
                                # month1=(date_start_obj+ datetime.timedelta(days=j)).strftime('%m')
                                # day1=(date_start_obj+ datetime.timedelta(days=j)).strftime('%d')
                                # d2 = datetime.date(int(year1),int(month1),int(day1))
                                # date_ex=str(d2)
                                
                                # # запись в бд
                                # ex=self.cur.execute(f"SELECT id FROM date_pay WHERE date_ex='{date_ex}' AND name_pupil='{np}' AND name_group='{name_group}';")
                                # mid2=ex.fetchone()
                                # # если такой даты с оплатой нет
                                # if mid2==None:
                                    # # заменяем в старой строчке (mid) дату занятия на новое date_ex
                                    # self.cur.execute(
                                        # f"UPDATE date_pay SET date_ex='{date_ex}' WHERE id='{mid}';")
                                    # break
                            # j+=1
                                      
        # self.close()   
        # self.open("date_pay")
        # ex=self.cur.execute(f"SELECT id FROM date_pay WHERE date_p='{date_p}' AND date_ex='{date_ex}' AND name_pupil='{name_pupil}' AND name_group='{name_group}';")
        # mid=ex.fetchone()
        # if mid!=None:
            # self.cur.execute(f"UPDATE date_pay SET pay='{pay}' WHERE id='{mid[0]}';")
        # else:
            # self.cur.execute(f"INSERT INTO date_pay (date_p,date_ex,pay,name_pupil,name_group) VALUES ('{date_p}','{date_ex}','{pay}','{name_pupil}','{name_group}');")
        # self.close()
    
    def delete_datePay(self,date_ex,id_pupil,id_group):
        self.open("date_pay")
        ex=self.cur.execute(f"SELECT id FROM date_pay WHERE date_ex='{date_ex}' AND id_pupil='{id_pupil}' AND id_group='{id_group}';")
        mid=ex.fetchone()
        if mid!=None:
            self.cur.execute(f"DELETE FROM date_pay WHERE id='{mid[0]}';")
        self.close()
    
    # def delete_datePay(self,date,name_pupil,name_group):
        # self.open("date_pay")
        # ex=self.cur.execute(f"SELECT date_ex FROM date_pay WHERE name_group='{name_group}' AND name_pupil='{name_pupil}' AND date_p='{date}';")
        # date_ex=ex.fetchall()
        # if date_ex!=[]:
            # for de in date_ex:
                # de=de[0]
                # ex=self.cur.execute(f"SELECT id FROM date_pay WHERE date_ex='{de}' AND name_pupil='{name_pupil}' AND name_group='{name_group}';")
                # mid=ex.fetchone()
                # if mid!=None:
                    # self.cur.execute(f"DELETE FROM date_pay WHERE id='{mid[0]}';")
        # self.close()
    
    # def is_marked_group(self,name_group,my_date):
        # self.open('date_group')
        # ex=self.cur.execute(f"SELECT id_group FROM date_group WHERE name_group='{name_group}' AND date='{my_date}';")
        # ex=ex.fetchone()
        # self.close()
        # if ex!=None:
            # return True
        # return False
    
    def reset_marked_group(self,id_group,my_date):
        mas_date=sit.searchWord(my_date," ")
        mtime=mas_date[1]
        mdate=mas_date[0]
        
        self.open('date_group')
        self.cur.execute(f"DELETE FROM date_group WHERE id_group='{id_group}' AND date='{my_date}';")
        ex=self.cur.execute(f"SELECT id_pupil FROM presence_pupil WHERE id_group='{id_group}' AND date='{mdate}' AND time='{mtime}';")
        id_nps=ex.fetchall()
        self.cur.execute(f"DELETE FROM presence_pupil WHERE id_group='{id_group}' AND date='{mdate}' AND time='{mtime}';")
        if id_nps!=None:
            for id_np in id_nps:
                id_np=id_np[0]
                self.calculate_budget(id_np,id_group)
                # pb=self.cur.execute(f"SELECT pre_budget FROM pupil_group WHERE name_group='{name_group}' AND name_pupil='{np}';")
                # pb=pb.fetchone()[0]
                # self.cur.execute(f"UPDATE pupil_group SET after_budget='{pb}' WHERE name_group='{name_group}' AND name_pupil='{np}';")
        self.close()
        
    def get_accomp_group(self,weekday,hour,minute):
        weekday=(datetime.date.today()+ datetime.timedelta(days=-1)).strftime('%a')

        date_group=[]
        year1 = (datetime.date.today() + datetime.timedelta(days=-1)).strftime('%Y')
        month1 = (datetime.date.today() + datetime.timedelta(days=-1)).strftime('%m')
        day1 = (datetime.date.today() + datetime.timedelta(days=-1)).strftime('%d')

        full_date = year1 + "-" + month1 + "-" + day1

        date_group.append(full_date)
        short_date = day1 + "." + month1
        date_group.append(short_date)

        self.open('my_group')

        ngs = self.cur.execute(f"SELECT name_group FROM my_group WHERE day='{weekday}';")
        ngs = ngs.fetchall()
        mas_ng = []
        if ngs!=[]:
            for ng in ngs:
                time = self.get_data_group("time", ng[0])
                self.open('my_group')
                my_date=date_group[0]+" "+time
                id=self.cur.execute(f"SELECT id FROM accomp_group WHERE date='{my_date}' AND name_group='{ng[0]}';")
                id=id.fetchone()
                if id==None:
                    mas_ng.append(ng[0])
        self.close()
        return mas_ng,date_group

    def get_data_group(self,data,name_group,close=True):
        self.open('my_group')
        d=self.cur.execute(f"SELECT {data} FROM my_group WHERE name_group='{name_group}';")
        d=d.fetchone()
        if close==True:
            self.close()
        return d[0]
    
    def get_data_group2(self,data,id_group,close=True):
        self.open('my_group')
        d=self.cur.execute(f"SELECT {data} FROM my_group WHERE id='{id_group}';")
        d=d.fetchone()
        if close==True:
            self.close()
        return d[0]
    
    def get_data_pupil(self,data,id_pupil,close=True):
        self.open('pupil')
        if data!="id_group":
            d=self.cur.execute(f"SELECT {data} FROM pupil WHERE id='{id_pupil}';")
            d=d.fetchone()
        elif data=="id_group":
            d=self.cur.execute(f"SELECT {data} FROM pupil_group WHERE id_pupil='{id_pupil}';")
            d=d.fetchone()
        if close==True:
            self.close()
        if d!=None:
            return d[0]
    
    def get_workout_info(self,id_pupil,date_ex):
        id_group=self.get_data_pupil("id_group",id_pupil)
        name_group=self.get_data_group2("name_group",id_group)
        is_note,note_txt=self.get_note("topic_note",date_ex,None,id_group)
        text=f"Занятие пропущено в группе: {name_group}\nДата пропущенного занятия: {date_ex}\n"
        if is_note:
            text+=f"Тема занятия:\n{note_txt}"
        return text

    def get_group_weekday(self, weekday):
        self.open('my_group')
        ex = self.cur.execute(f"SELECT name_group FROM my_group WHERE day='{weekday}';")
        gws = ex.fetchall()
        groups = []
        for gw in gws:
            ex = self.cur.execute(f"SELECT date_start FROM my_group WHERE name_group='{gw[0]}';")
            ds = ex.fetchone()
            date = ds[0]

            st_year = date[0:4]
            st_month = date[5:7]
            st_day = date[8:]

            td_year = datetime.date.today().strftime('%Y')
            td_month = datetime.date.today().strftime('%m')
            td_day = datetime.date.today().strftime('%d')

            d0 = datetime.date(int(td_year), int(td_month), int(td_day))
            d1 = datetime.date(int(st_year), int(st_month), int(st_day))
            delta = d1 - d0
            # если группа создана сегодня или раньше
            if delta.days <= 0:
                groups.append(gw[0])
        self.close()
        return groups

    def get_workout_grId(self):
        self.open('workout_group')
        mdata = self.cur.execute(f"SELECT id FROM workout_group ORDER BY date ASC;")
        mdata = mdata.fetchall()
        if mdata == []:
            mdata = None
        self.close()
        return mdata
        
    def get_workout_grId2(self,mdata):
        self.open('workout_group')
        my_id= self.cur.execute(f"SELECT id FROM workout_group WHERE date='{mdata}';")
        my_id = my_id.fetchall()
        new_id=[]
        if my_id == None:
            my_id = []
        else:
            for mid in my_id:
                mid=mid[0]
                new_id.append(mid)
        my_id=new_id
        self.close()
        return my_id

    def get_workout_grData(self,mode,id,date_w=None,date_ex=None):
        if mode=="time_w":
            self.open('pupil_workout')
            mdata = self.cur.execute(f"SELECT {mode} FROM pupil_workout WHERE id='{id}';")
            mdata = mdata.fetchone()
            self.close()
            if mdata!=None:
                return mdata[0]
        if mode=="id_pupil_workout":
            self.open('pupil_workout')
            mdata = self.cur.execute(f"SELECT id FROM pupil_workout WHERE id_pupil='{id}' AND date_ex='{date_ex}' AND date_w='{date_w}';")
            mdata = mdata.fetchone()
            self.close()
            if mdata!=None:
                return mdata[0]
        else:
            self.open('workout_group')
            mdata = self.cur.execute(f"SELECT {mode} FROM workout_group WHERE id='{id}';")
            mdata = mdata.fetchone()
            self.close()
            if mdata!=None:
                return mdata[0]
    
    
    def get_workout_pupils(self,date_w):
        self.open('pupil_workout')
        mdata = self.cur.execute(f"SELECT id_pupil FROM pupil_workout WHERE date_w='{date_w}';")
        mdata = mdata.fetchall()
        if mdata == []:
            mdata = None
        if mdata!=None:
            mas=[]
            for m in mdata:
                if m[0] not in mas:
                    mas.append(m[0])
            mdata=mas
        self.close()
        return mdata
    

    def get_workout_ex(self,id_pupil,date_w):
        self.open('pupil_workout')
        date_ex = self.cur.execute(
            f"SELECT date_ex FROM pupil_workout WHERE id_pupil='{id_pupil}' AND date_w='{date_w}';")
        date_ex = date_ex.fetchall()
        self.close()
        return date_ex

    # возвращает data and time занятий
    def get_daAti_exs(self,id_pupil):
        self.open("presence_pupil")
        dates = self.cur.execute(f"SELECT date FROM presence_pupil WHERE id_pupil='{id_pupil}' AND workout='1';")
        dates = dates.fetchall()
        times = self.cur.execute(f"SELECT time FROM presence_pupil WHERE id_pupil='{id_pupil}' AND workout='1';")
        times = times.fetchall()
        self.close()
        if times[0][0]!=None:
            mas=[]
            if dates!=[]:
                for i in range(len(dates)):
                    full_date=dates[i][0]+" "+times[i][0]
                    if full_date not in mas:
                        mas.append(full_date)
                full_date=mas
                return full_date
        else:
       # для старых отметок когда время и дата были в одном столбце
            if dates!=[]:
                mas=[]
                for date in dates:
                    date=date[0]
                    date=sit.searchWord(date," ")
                    date=date[0]+" "+date[1]
                    mas.append(date)
                dates=mas
                return dates

    def get_pupil_part_w(self,id_pupil,date_w,date_ex):
        self.open('pupil_workout')
        mdata = self.cur.execute(f"SELECT id FROM pupil_workout WHERE id_pupil='{id_pupil}' AND date_w='{date_w}' AND date_ex='{date_ex}';")
        mdata = mdata.fetchone()
        return mdata

    def get_pupils_needw(self,mode):
        self.open('presence_pupil')
        mdata = self.cur.execute(f"SELECT id_pupil FROM presence_pupil WHERE workout='1';")
        mdata = mdata.fetchall()
        if mode=="all":
            mas=[]
            for data in mdata:
                data = data[0]
                mas.append(data)
            mdata=mas
        elif mode=="names":
            mas=[]
            for data in mdata:
                data=data[0]
                if data not in mas:
                    mas.append(data)
            mdata=mas
        if mdata==[]:
            return None
        self.close()
        return mdata
    
    def get_pup_pres_list(self,id_np,id_group):
        self.open("presence_pupil")
        ex=self.cur.execute(f"SELECT date FROM presence_pupil WHERE id_pupil='{id_np}' AND id_group='{id_group}' ORDER BY date ASC;")
        date=ex.fetchall()
        inner_mas=[]
        mas=[]
        big_mas=[]
        counter=0
        if date!=[]:
            for d in date:
                counter+=1
                d=d[0]
                full_date=d
                date_txt=sit.searchWord(d,"-")
                date_txt=date_txt[2]+'.'+date_txt[1]
                inner_mas.append(date_txt)
                
                ex=self.cur.execute(f"SELECT presence FROM presence_pupil WHERE id_pupil='{id_np}' AND id_group='{id_group}' AND date='{d}';")
                presence=ex.fetchone()[0]
                inner_mas.append(presence)
                
                ex=self.cur.execute(f"SELECT date_p FROM date_pay WHERE id_pupil='{id_np}' AND id_group='{id_group}' AND date_ex='{d}';")
                date_ex=ex.fetchone()
                
                if date_ex!=None:
                    date_ex=date_ex[0]
                    date_ex=sit.searchWord(date_ex,'-')
                    date_ex=date_ex[2]+'.'+date_ex[1]
                else:
                    date_ex=" "
                inner_mas.append(date_ex)
                ex=self.cur.execute(f"SELECT pay FROM date_pay WHERE id_pupil='{id_np}' AND id_group='{id_group}' AND date_ex='{d}';")
                pay=ex.fetchone()
                if pay!=None:
                    pay=pay[0]
                else:
                    pay=" "
                inner_mas.append(pay)
                
                # if full_date==None:
                    # full_date=' '
                # else:
                    # full_date=full_date[0]
                inner_mas.append(full_date)
                
                mas.append(inner_mas)
                inner_mas=[]   
                if counter>10:
                    big_mas.append(mas)  
                    mas=[]
                    counter=0
                
            self.close()    
            big_mas.append(mas)
           
            return big_mas
            
        

    def get_presence(self, id_pupil, date, id_group):
        mas_date=sit.searchWord(date," ")
        mdate=mas_date[0]
        mtime=mas_date[1]
        self.open("presence_pupil")
        pr = self.cur.execute(
            f"SELECT presence FROM presence_pupil WHERE id_pupil='{id_pupil}' AND date='{mdate}' AND time='{mtime}' AND id_group='{id_group}';")
        pr = pr.fetchone()
        self.close()
        if pr == None:
            return None
        return pr[0]

    def get_presence_w(self, id_pupil, date_w, date_ex):
        self.open("pupil_workout")
        pr = self.cur.execute(
            f"SELECT presence FROM pupil_workout WHERE id_pupil='{id_pupil}' AND date_ex='{date_ex}' AND date_w='{date_w}';")
        pr = pr.fetchone()
        self.close()
        if pr == None:
            return None
        return pr[0]

    def get_presence_date_ex(self, id_pupil, date_ex):
        self.open("pupil_workout")
        id = self.cur.execute(f"SELECT id FROM pupil_workout WHERE pupil='{id_pupil}' AND date_ex='{date_ex}';")
        id = id.fetchone()
        self.close()
        if id != None:
            return '1'
        else:
            return '0'

    def get_teacher_presence(self, name_teacher, id_group):
        self.open("teacher_group")
        iD = self.cur.execute(
            f"SELECT id FROM teacher_group WHERE teacher='{name_teacher}' AND id_group='{id_group}'")
        iD = iD.fetchone()
        if iD == None:
            return 0
        else:
            return 1

    def get_teacher_workout_presence(self, teacher, date_w):
        self.open("teacher_workout")
        iD = self.cur.execute(f"SELECT id FROM teacher_workout WHERE teacher='{teacher}' AND date_w='{date_w}'")
        iD = iD.fetchone()
        if iD == None:
            return 0
        else:
            return 1

    def get_teacher_group(self, id_group):
        self.open('teacher_group')
        teachers = self.cur.execute(
            f"SELECT teacher FROM teacher_group WHERE id_group='{id_group}';")
        teachers = teachers.fetchall()
        self.close()
        mas = []
        if teachers != []:
            for t in teachers:
                t = t[0]
                mas.append(t)
            return mas

    def get_group_presence(self, id_pupil, id_group):
        self.open("pupil_group")
        iD = self.cur.execute(
            f"SELECT id FROM pupil_group WHERE id_pupil='{id_pupil}' AND id_group='{id_group}'")
        iD = iD.fetchall()
        if iD == []:
            return 0
        else:
            return 1

    def get_settings(self, opt):
        if opt == "weekday":
            self.open("settings")
            wd = self.cur.execute(f"SELECT weekday FROM settings;")
            wd = wd.fetchone()
            wd = wd[0]
            self.close()
            return wd

    def get_last_chat_id(self):
        self.open("users")
        id=self.cur.execute(f"SELECT chat_id FROM users ORDER BY id DESC LIMIT 1;")
        id=id.fetchone()
        if id!=None:
            id=id[0]
        self.close()
        return id

    def get_pupil_group(self, id_group):
        self.open('pupil_group')
        pupils = self.cur.execute(
            f"SELECT id_pupil FROM pupil_group WHERE id_group='{id_group}';")
        pupils = pupils.fetchall()
        self.close()
        mas = []
        if pupils != []:
            for p in pupils:
                p = p[0]
                mas.append(p)
            return mas
    
    def get_teacher_workoutGroup(self,date_w):
        self.open('teacher_workout')
        ex = self.cur.execute(
            f"SELECT teacher FROM teacher_workout WHERE date_w='{date_w}';")
        teachers = ex.fetchall()
        self.close()
        mas=[]
        if teachers!=[]:
            for t in teachers:
                t=t[0]
                mas.append(t)
            return mas
            
    def get_pupil_workoutGroup(self, name_group):
        self.open('pupil_workout')
        ex = self.cur.execute(
            f"SELECT id_pupil FROM pupil_workout WHERE date_w='{name_group}';")
        id_pupils = ex.fetchall()

        mas_p = []
        if id_pupils != []:
            for ip in id_pupils:
                ip = ip[0]
                mas_p.append(ip)
        ex = self.cur.execute(
            f"SELECT date_ex FROM pupil_workout WHERE date_w='{name_group}';")
        date_ex = ex.fetchall()
        mas_d = []
        if date_ex != []:
            for d in date_ex:
                d = d[0]
                mas_d.append(d)
        self.close()
        mas = []
        for i in range(len(mas_p)):
            m = []
            m.append(mas_p[i])
            m.append(mas_d[i])
            mas.append(m)
        if mas != []:
            return mas

    def get_chatId(self,level,what):
        self.open("users")
        ex = self.cur.execute(f"SELECT {what} FROM users WHERE ad_group='{level}';")
        names=ex.fetchall()
        if names != []:
            mas = []
            for name in names:
                name = name[0]
                mas.append(name)
            return mas

    def get_chatId_fromGroup(self, name_group):
        self.open("teacher_group")
        ex = self.cur.execute(f"SELECT teacher FROM teacher_group WHERE study_group='{name_group}';")
        names = ex.fetchall()
        mas = []
        if names != []:
            for name in names:
                name = name[0]
                ex = self.cur.execute(f"SELECT chat_id FROM users WHERE name='{name}';")
                chat_id = ex.fetchone()
                if chat_id != None:
                    mas.append(chat_id)
        if mas != []:
            return mas
    
    

    def get_chatId_fromWorkout(self, date_w):
        self.open("teacher_workout")
        ex = self.cur.execute(f"SELECT teacher FROM teacher_workout WHERE date_w='{date_w}';")
        names = ex.fetchall()
        mas=[]
        if names != []:
            for name in names:
                name = name[0]
                ex = self.cur.execute(f"SELECT chat_id FROM users WHERE name='{name}';")
                chat_id = ex.fetchone()
                if chat_id != None:
                    mas.append(chat_id)
        if mas != []:
            return mas

    
    
    def set_notify(self,name_group,notify):
        self.open("my_group")
        self.cur.execute(f"UPDATE my_group SET is_notify='{notify}' WHERE name_group='{name_group}';")
        self.close()

    def options_pupil(self, id_pupil, mode):
        self.open('pupil')
        if mode == "parent":
            ex = self.cur.execute(f"SELECT name_parent FROM pupil WHERE id='{id_pupil}';")
            b = ex.fetchone()
        elif mode == "age":
            ex = self.cur.execute(f"SELECT age_pupil FROM pupil WHERE id='{id_pupil}';")
            b = ex.fetchone()
        elif mode == "name_group":
            self.close()
            self.open('pupil_group')
            ex = self.cur.execute(f"SELECT name_group FROM pupil_group WHERE id_pupil='{id_pupil}';")
            b = ex.fetchall()
            mas = []
            if b != []:
                for i in b:
                    i = i[0]
                    mas.append(i)
            b = mas
            if b!=[]:
                self.close()
                return b
            
        elif mode == "phone":
            ex = self.cur.execute(f"SELECT phone FROM pupil WHERE id='{id_pupil}';")
            b = ex.fetchone()
        elif mode=="price":
            ex = self.cur.execute(f"SELECT price FROM pupil_group WHERE id_pupil='{id_pupil}' AND name_group='{name_group}';")
            b = ex.fetchone()
        self.close()
        if b != None and b!=[]:
            return b[0]

    def options_group(self, id_group, mode):
        self.open('my_group')
        if mode == "day":
            ex = self.cur.execute(f"SELECT day FROM my_group WHERE id='{id_group}';")
            b = ex.fetchone()
        elif mode=="name_group":
            ex = self.cur.execute(f"SELECT name_group FROM my_group WHERE id='{id_group}';")
            b = ex.fetchone()
        elif mode == "time":
            ex = self.cur.execute(f"SELECT time FROM my_group WHERE id='{id_group}';")
            b = ex.fetchone()
        elif mode == "duration":
            ex = self.cur.execute(f"SELECT duration FROM my_group WHERE id='{id_group}';")
            b = ex.fetchone()
        elif mode == "min_price":
            ex = self.cur.execute(f"SELECT min_price FROM my_group WHERE id='{id_group}';")
            b = ex.fetchone()
        elif mode == "max_price":
            ex = self.cur.execute(f"SELECT max_price FROM my_group WHERE id='{id_group}';")
            b = ex.fetchone()
        elif mode == "date_start":
            ex = self.cur.execute(f"SELECT date_start FROM my_group WHERE id='{id_group}';")
            b = ex.fetchone()
        elif mode=="type":
            ex = self.cur.execute(f"SELECT type FROM my_group WHERE id='{id_group}';")
            b = ex.fetchone()
        elif mode == "teacher":
            self.close()
            self.open('teacher_group')
            ex = self.cur.execute(f"SELECT teacher FROM teacher_group WHERE id_group='{id_group}';")
            b = ex.fetchall()
            self.close()
            mas = []
            if b != []:
                for i in b:
                    i = i[0]
                    mas.append(i)
            b = mas
            return b
        self.close()
        if b!=None:
            return b[0]

    def options_workout_group(self, date, time, mode):
        self.open('workout_group')
        if mode == "duration":
            ex = self.cur.execute(f"SELECT duration FROM workout_group WHERE date='{date}' AND time='{time}';")
            b = ex.fetchone()
        elif mode == "teachers":
            date = date + " " + time
            ex = self.cur.execute(f"SELECT teacher FROM teacher_workout WHERE date_w='{date}';")
            b = ex.fetchall()
            mas = []
            if b != []:
                for i in b:
                    i = i[0]
                    mas.append(i)
            b = mas
            if b != []:
                return b
            else:
                return None
        self.close()
        if b != None:
            return b[0]

    def list_group(self,name_teacher=None):
        if name_teacher==None:
            self.open('my_group')
            gl = self.cur.execute(f"SELECT id FROM my_group ORDER BY time ASC;")
            gl = gl.fetchall()
            self.close()
        else:
            self.open('teacher_group')
            gl = self.cur.execute(f"SELECT id_group FROM teacher_group WHERE teacher='{name_teacher}' ORDER BY id_group ASC;")
            gl = gl.fetchall()
            self.close()
        return gl

    
    def list_workout(self):
        now=datetime.datetime.now()
        year=now.strftime('%Y')
        month=now.strftime('%m')
        day=now.strftime('%d')
        
        date=f"{year}-{month}-{day}"
            
        
        self.open('workout_group')
        ex = self.cur.execute(f"SELECT id FROM workout_group WHERE date='{date}' ORDER BY time ASC;")
        mids = ex.fetchall()
        mas=[]
        if mids!=[]:
            for mid in mids:
                mid=mid[0]
                ex = self.cur.execute(f"SELECT date FROM workout_group WHERE id='{mid}';")
                date_w = ex.fetchone()[0]
                ex = self.cur.execute(f"SELECT time FROM workout_group WHERE id='{mid}';")
                time_w = ex.fetchone()[0]
                mas.append(date_w+" "+time_w)
        self.close()
        return mas

    def pupil_nogroup_list(self):
        self.open('my_group')
        name_groups = self.cur.execute(f"SELECT name_group FROM my_group;")
        name_groups = name_groups.fetchall()
        self.close()
        self.open('pupil')
        ex = self.cur.execute(f"SELECT id FROM pupil;")
        id_pupils = ex.fetchall()
        mas_pupils = []
        self.close()
        self.open('pupil_group')
        for idp in id_pupils:
            idp = idp[0]
            flag = False
            for ng in name_groups:
                ng = ng[0]
                exist_pupil = self.cur.execute(
                    f"SELECT id FROM pupil_group WHERE name_group='{ng}' AND id_pupil='{idp}';")
                exist_pupil = exist_pupil.fetchone()
                if exist_pupil != None:
                    flag = True
            if flag == False:
                mas_pupils.append(idp)
        self.close()
        return mas_pupils

    def list_teacher(self):
        self.open("users")
        ex = self.cur.execute(f"SELECT name FROM users")
        names = ex.fetchall()
        self.close()
        return names
    
    def pupil_group(self,id_group):
        self.open('pupil')
        lch=self.cur.execute(f"SELECT name_pupil FROM pupil_group WHERE id_group='{id_group}' ORDER BY id DESC;")
        lch=lch.fetchall()
        ids=self.cur.execute(f"SELECT id_pupil FROM pupil_group WHERE id_group='{id_group}' ORDER BY id DESC;")
        ids=ids.fetchall()
        self.close()
        return lch,ids
    
    # def budget_pupil(self,name_pupil,name_group,mode):
        # self.open('pupil')
        # ex=self.cur.execute(f"SELECT {mode} FROM pupil_group WHERE name_pupil='{name_pupil}' and name_group='{name_group}';")
        # b=ex.fetchone()
        # self.close()
        # return b[0]
    def get_pg_info(self,id_pupil,id_group,mode):
        self.open('pupil')
        ex=self.cur.execute(f"SELECT {mode} FROM pupil_group WHERE id_pupil='{id_pupil}' and id_group='{id_group}';")
        b=ex.fetchone()
        self.close()
        if b!=None:
            return b[0]
            
    def calculate_budget(self,id_np,id_group):
        self.open('date_pay')
        
        #Расчёт результурующего бюджета ученика
        #равного разности между самим бюджетом и оплат за посещенные занятия
        ex=self.cur.execute(f"SELECT id FROM date_pay WHERE id_pupil='{id_np}' and id_group='{id_group}' ORDER BY date_p ASC;")
        mids=ex.fetchall()
        pay=0
        
        if mids!=[]:
            for mid in mids:
                mid=mid[0]
                ex=self.cur.execute(f"SELECT pay FROM date_pay WHERE id={mid};")
                new_pay=int(ex.fetchone()[0])
                pay+=new_pay
        
        ex=self.cur.execute(f"SELECT must_pay FROM presence_pupil WHERE id_pupil='{id_np}' and id_group='{id_group}' ORDER BY date ASC;")
        pays=ex.fetchall()
        
        must_pay=0
        if pays!=[]:
            if pays[0][0]!=None:
                for p in pays:
                    must_pay+=int(p[0])
        pay-=must_pay
        self.cur.execute(f"UPDATE pupil_group SET budget='{pay}' WHERE id_pupil='{id_np}' AND id_group='{id_group}';")
        self.close()
        return pay
                    
            
            
    
    def price_pupil(self,name):
        self.open('pupil')
        ex=self.cur.execute(f"SELECT price FROM pupil_group WHERE name_pupil='{name}';")
        b=ex.fetchone()
        self.close()
        return b[0]
    
    # def change_budget(self,pupil,name_group,summ,mode):
        # if mode=="add":
            # budget=self.budget_pupil(pupil,name_group,"after_budget")
            # budget=int(budget)
            # if summ.isdigit():
                # summ=int(summ)
                # budget+=summ
            # elif summ[0]=="-" and summ[1:].isdigit():
                # summ=summ[1:]
                # summ=int(summ)
                # budget-=summ
            # self.open('pupil_group')
            # self.cur.execute(f"UPDATE pupil_group SET after_budget='{budget}', pre_budget='{budget}' WHERE name_pupil='{pupil}' AND name_group='{name_group}';")
            # self.close()
        # elif mode=="update":
            # budget=summ
            # self.open('pupil_group')
            # self.cur.execute(f"UPDATE pupil_group SET after_budget='{budget}', pre_budget='{budget}' WHERE name_pupil='{pupil}' AND name_group='{name_group}';")
            # self.close()
            
        # elif mode=="reduce":
            # budget=self.budget_pupil(pupil,name_group,"pre_budget")
            # price=self.price_pupil(pupil)
            # budget=int(budget)
            # price=int(price)
            # budget-=price
            # self.open('pupil_group')
            # self.cur.execute(f"UPDATE pupil_group SET after_budget='{budget}' WHERE name_pupil='{pupil}' AND name_group='{name_group}';")
            # self.close()
            # return budget,price
        # return budget

    def return_workout_value(self,id_pupil,date_ex):
        mas_date=sit.searchWord(date_ex," ")
        mdate=mas_date[0]
        mtime=mas_date[1]
        
        self.open("presence_pupil")
        self.cur.execute(f"UPDATE presence_pupil SET workout='1' WHERE date='{mdate}' AND time='{mtime}' AND id_pupil='{id_pupil}';")
        self.close()

    def price_group(self,price,name_group):
        self.open('my_group')
        gl=self.cur.execute(f"SELECT {price} FROM my_group WHERE name_group='{name_group}';")
        gl=gl.fetchone()
        self.close()
        return gl[0]
        
    
    def dates_group(self,id_group):
        self.open("date_group")
        locale.setlocale(locale.LC_ALL, 'ru_RU.UTF-8')
        ex=self.cur.execute(f"SELECT date FROM date_group WHERE id_group='{id_group}' ORDER BY date ASC;")
        dates=ex.fetchall()
        self.close()
        dates_txt=[]
        dates_full=[]
        big_dates_txt=[]
        big_dates_full=[]
        counter=0
        if dates!=[]:
            for date in dates:
                date=date[0]
                dates_full.append(date)
                
                date_to=sit.searchWord(date," ")
                ndate_to=date_to[0]
                ntime_to=date_to[1]
                ndate_to=sit.searchWord(ndate_to,"-")
                year=ndate_to[0]
                month=ndate_to[1]
                day=ndate_to[2]
                dates_txt.append(day+"."+month+" "+ntime_to)
                counter+=1
                if counter>10:
                    big_dates_full.append(dates_full)
                    big_dates_txt.append(dates_txt)
                    dates_full=[]
                    dates_txt=[]
                    counter=0
            big_dates_full.append(dates_full)
            big_dates_txt.append(dates_txt)
           
        return big_dates_full,big_dates_txt
        
    # появятся даты 
    # если занятие сегодня или занятие было в пределах недели
    # def dates_group(self,name):
        # self.open('my_group')
        # locale.setlocale(locale.LC_ALL, 'ru_RU.UTF-8')
        # ex=self.cur.execute(f"SELECT day FROM my_group WHERE name_group='{name}';")
        # day=ex.fetchone()
        # ex = self.cur.execute(f"SELECT time FROM my_group WHERE name_group='{name}';")
        # time = ex.fetchone()
        # ex=self.cur.execute(f"SELECT date_start FROM my_group WHERE name_group='{name}'")
        # date_start=ex.fetchone()
        
        # # смотрим есть ли состоявшиеся ранее занятия
        # ex=self.cur.execute(f"SELECT date FROM accomp_group WHERE name_group='{name}' ORDER BY date ASC;")
        # past_day=ex.fetchall()
        # self.close()
        
        # day=day[0]
        # time=time[0]
        # date_start=date_start[0]
        
        # dates_txt=[]
        # dates_full=[]
        # td_year=datetime.date.today().strftime('%Y')
        # td_month=datetime.date.today().strftime('%m')
        # td_day=datetime.date.today().strftime('%d')
        
        # date_start=sit.searchWord(date_start,"-")
        # st_year=date_start[0]
        # st_month=date_start[1]
        # st_day=date_start[2]

        # d0 = datetime.date(int(td_year),int(td_month),int(td_day))
        # d1 = datetime.date(int(st_year),int(st_month),int(st_day))
        # delta = d1-d0
        # # если дата старта сегодня или раньше(вчера, позавчера и т.д.)
        # if delta.days<=0:   
            # for i in range(0,-7,-1):
                # weekday=(datetime.date.today()+ datetime.timedelta(days=i)).strftime('%a')
                # # если день недели нашли,
                # if day==weekday:
                    
                    # year1=(datetime.date.today()+ datetime.timedelta(days=i)).strftime('%Y')
                    # month1=(datetime.date.today()+ datetime.timedelta(days=i)).strftime('%m')
                    # day1=(datetime.date.today()+ datetime.timedelta(days=i)).strftime('%d')
                    
                    # d0 = datetime.date(int(year1),int(month1),int(day1))
                    # d1 = datetime.date(int(st_year),int(st_month),int(st_day))
                    # delta = d1-d0
                    # #то мы делаем проверку раньше ли дата этого дня недели чем дата старта группы
                    # if delta.days<=0: 
                        
                        # # смотрим есть ли отмеченные даты
                        # if len(past_day)>0:
                            # # если есть, добавляем их как историю посещений группы
                            # for pd in past_day:
                                # past_day=sit.searchWord(pd[0]," ")
                                # past_data=past_day[0]
                                # past_time=past_day[1]
                                
                                # past_data=sit.searchWord(past_data,"-")
                                # past_year=past_data[0]
                                # past_month=past_data[1]
                                # past_day=past_data[2]
                                
                                # dates_txt.append(past_day+"."+past_month)
                                # dates_full.append(past_year+"-"+past_month+"-"+past_day+" "+past_time)
                        
                        # # проверяем есть ли эта дата в списке отмеченных дат
                        # # если есть, то не добавляем её в список
                        # if dates_txt!=[]:
                            # if day1+"."+month1!=dates_txt[-1]:
                                # dates_txt.append(day1+"."+month1)
                                # dates_full.append(year1+"-"+month1+"-"+day1+" "+time)
                        # else:
                            # dates_txt.append(day1+"."+month1)
                            # dates_full.append(year1+"-"+month1+"-"+day1+" "+time)
        # return dates_txt,dates_full
    
    def date_format(self,mode,date,time=None):
        if mode=="day_and_month":
            date=sit.searchWord(date,"-")   
            month = date[1]
            day = date[2]
            date=day+"."+month
            return date
        elif mode == "day_mo_time":
            date=sit.searchWord(date,"-")
            month = date[0]
            day = date[1]
            date = day + "." + month+" "+time
            return date
        
    def check_presence(self,name_pupil,date,name_group):
        mas_date=sit.searchWord(date," ")
        mdate=mas_date[0]
        mtime=mas_date[1]
        
        self.open("presence_pupil")
        pr=self.cur.execute(f"SELECT presence FROM presence_pupil WHERE name_pupil='{name_pupil}' AND date='{mdate}' AND time='{mtime}' AND name_group='{name_group}';")
        pr=pr.fetchone()
        self.close()
        return pr
    
    def get_note(self,type,date,id_pupil,id_group):
        if type=="topic_note":
            self.open("notes")
            ex=self.cur.execute(f"SELECT data FROM notes WHERE date='{date}' AND id_group='{id_group}';")
            data=ex.fetchone()
            self.close()
            if data!=None:  
                return True,data[0]
        return False,None
    def set_note(self,type,data,date,id_pupil,id_group):
        self.open("notes")
        ex=self.cur.execute(f"SELECT data FROM notes WHERE type='{type}' AND date='{date}' AND id_pupil='{id_pupil}' AND id_group='{id_group}';")
        old_data=ex.fetchone()
        if old_data==None:
            self.cur.execute(f"INSERT INTO notes (type,data,date,id_pupil,id_group) VALUES ('{type}','{data}','{date}','{id_pupil}','{id_group}');")  
        else:
            self.cur.execute(f"UPDATE notes SET data='{data}' WHERE type='{type}' AND date='{date}' AND id_pupil='{id_pupil}' AND id_group='{id_group}';")
        self.close()
    
    
    def search_chatId(self,chat_id):
        chat_id=str(chat_id)
        self.open("users")
        ex=self.cur.execute(f"SELECT chat_id FROM users")
        ids=ex.fetchall()
        flag=True
        for id in ids:
            if id[0]==chat_id:
                flag=False
                break
        if flag==True:
            self.cur.execute(f"INSERT INTO users (chat_id) VALUES ('{chat_id}');")  
        self.close()
        return flag

    def emoji(self,mode):
        if mode=="yes":
            return "✅"
        elif mode=="no":
            return "✖️"
        # pw-pupil workout
        elif mode=="pw":
            return "🥶"
        elif mode=="pay_exist":
            return "💰"
        elif mode=="no_pay_exist":
            return "🫥"
    
    def is_exist_workout(self,date):
        self.open("workout_group")
        ex=self.cur.execute(f"SELECT id FROM workout_group WHERE date='{date}';")
        id=ex.fetchone()
        self.close()
        if id!=None:
            return True
        return False
    def is_exist_exercise(self,day,id_group):
        self.open("my_group")
        ex=self.cur.execute(f"SELECT id FROM my_group WHERE day='{day}' AND id='{id_group}';")
        id=ex.fetchone()
        self.close()
        if id!=None:
            return True
        return False
        
    def save_notifyGroups(self,ng,flag,mode):
        self.open("settings")
        if ng!=None:
            ng=str(ng)
            ng=ng.replace("'","*")
            
            ex=self.cur.execute(f"SELECT notify_groups FROM settings WHERE name='{mode}';")
            data=ex.fetchone()
            if data==None:
                self.cur.execute(f"INSERT INTO settings (notify_groups,flag) VALUES ('{ng}','{flag}') WHERE name='{mode}' ;")
            else:
                self.cur.execute(f"UPDATE settings SET notify_groups='{ng}', flag='{flag}' WHERE name='{mode}';")
        else:
            ex=self.cur.execute(f"SELECT notify_groups FROM settings WHERE name='{mode}';")
            data=ex.fetchone()
            if data==None:
                self.cur.execute(f"INSERT INTO settings (flag) VALUES ('{flag}') WHERE name='{mode}';")
            else:
                self.cur.execute(f"UPDATE settings SET flag='{flag}' WHERE name='{mode}';")
        
        self.close()
    
    def get_notifyGroups(self,mode):
        self.open("settings")
        ex=self.cur.execute(f"SELECT notify_groups FROM settings WHERE name='{mode}';")
        data=ex.fetchone()
        self.close()
        if data!=None:
            if data[0]!='':
                data=data[0]
                data=data.replace("*","'")
                data=ast.literal_eval(data)
                return data
    def get_notifyFlag(self,mode):
        self.open("settings")
        ex=self.cur.execute(f"SELECT flag FROM settings WHERE name='{mode}';")
        data=ex.fetchone()
        self.close()
        if data!=None:
            data=data[0] 
            return data  
    # def alter_table(self):
        # self.open("pupil")
        # ex=self.cur.execute(f"ALTER TABLE pupil RENAME COLUMN 'budget' TO 'pre_budget';")
        # ex=self.cur.execute(f"ALTER TABLE pupil ADD COLUMN 'after_budget';")
        # ex=self.cur.execute(f"ALTER TABLE pupil DROP COLUMN 'name_group';")
        # self.close()
# db=DB()
# db.open("my_group")
# db.cur.execute(f"ALTER TABLE my_group ADD COLUMN 'is_notify' TEXT;")
        

# db=DB()
# ml=['1','2','3']
# ml=str(ml)
# ml=ml.replace("'","*")
# print(ml)
# db.save_notifyGroups(ml)
# t=db.get_notifyGroups()
# print(t)
# db=DB()
# db.get_dateEx('qwerty','test2')

    # def add_id_presence_pupil(self):
        # self.open("presence_pupil")
        # ids=self.cur.execute(f"SELECT id FROM presence_pupil")
        # ids=ids.fetchall()
        # for id in ids:
            # id=id[0]
            # np=self.cur.execute(f"SELECT name_pupil FROM presence_pupil WHERE id='{id}'")
            # np=np.fetchone()
            # np=np[0]
            # new_id=self.cur.execute(f"SELECT id FROM pupil WHERE name_pupil='{np}'")
            # new_id=new_id.fetchone()
            # if new_id!=None:
                # new_id=new_id[0]
                # self.cur.execute(f"UPDATE presence_pupil SET id_pupil='{new_id}' WHERE id='{id}'")
        # self.close()         
    # def add_id_date_pay(self):
        # self.open("presence_pupil")
        # ids=self.cur.execute(f"SELECT id FROM date_pay")
        # ids=ids.fetchall()
        # for id in ids:
            # id=id[0]
            # np=self.cur.execute(f"SELECT name_pupil FROM date_pay WHERE id='{id}'")
            # np=np.fetchone()
            # np=np[0]
            # new_id=self.cur.execute(f"SELECT id FROM pupil WHERE name_pupil='{np}'")
            # new_id=new_id.fetchone()
            # if new_id!=None:
                # new_id=new_id[0]
                # self.cur.execute(f"UPDATE date_pay SET id_pupil='{new_id}' WHERE id='{id}'")
        # self.close()  
    # def add_id_pupil_workout(self):
        # self.open("presence_pupil")
        # ids=self.cur.execute(f"SELECT id FROM pupil_workout")
        # ids=ids.fetchall()
        # for id in ids:
            # id=id[0]
            # np=self.cur.execute(f"SELECT pupil FROM pupil_workout WHERE id='{id}'")
            # np=np.fetchone()
            # np=np[0]
            # new_id=self.cur.execute(f"SELECT id FROM pupil WHERE name_pupil='{np}'")
            # new_id=new_id.fetchone()
            # if new_id!=None:
                # new_id=new_id[0]
                # self.cur.execute(f"UPDATE pupil_workout SET id_pupil='{new_id}' WHERE id='{id}'")
        # self.close()   
   
    # def add_id_group_date_group(self):
        # self.open("date_group")
        # ids=self.cur.execute(f"SELECT name_group FROM date_group")
        # ids=ids.fetchall()
        # for id in ids:
            # id=id[0]
            # new_id=self.cur.execute(f"SELECT id FROM my_group WHERE name_group='{id}'")
            # new_id=new_id.fetchone()
            # if new_id!=None:
                # new_id=new_id[0]
                # self.cur.execute(f"UPDATE date_group SET id_group='{new_id}' WHERE name_group='{id}'")
        # self.close() 
        
    # def add_id_group_date_pay(self):
        # self.open("date_pay")
        # ids=self.cur.execute(f"SELECT name_group FROM date_pay")
        # ids=ids.fetchall()
        # for id in ids:
            # id=id[0]
            # new_id=self.cur.execute(f"SELECT id FROM my_group WHERE name_group='{id}'")
            # new_id=new_id.fetchone()
            # if new_id!=None:
                # new_id=new_id[0]
                # self.cur.execute(f"UPDATE date_pay SET id_group='{new_id}' WHERE name_group='{id}'")
        # self.close() 
    
    # def add_id_group_presence_pupil(self):
        # self.open("presence_pupil")
        # ids=self.cur.execute(f"SELECT name_group FROM presence_pupil")
        # ids=ids.fetchall()
        # for id in ids:
            # id=id[0]
            # new_id=self.cur.execute(f"SELECT id FROM my_group WHERE name_group='{id}'")
            # new_id=new_id.fetchone()
            # if new_id!=None:
                # new_id=new_id[0]
                # self.cur.execute(f"UPDATE presence_pupil SET id_group='{new_id}' WHERE name_group='{id}'")
        # self.close() 
    # def add_id_group_pupil_group(self):
        # self.open("pupil_group")
        # ids=self.cur.execute(f"SELECT name_group FROM pupil_group")
        # ids=ids.fetchall()
        # for id in ids:
            # id=id[0]
            # new_id=self.cur.execute(f"SELECT id FROM my_group WHERE name_group='{id}'")
            # new_id=new_id.fetchone()
            # if new_id!=None:
                # new_id=new_id[0]
                # self.cur.execute(f"UPDATE pupil_group SET id_group='{new_id}' WHERE name_group='{id}'")
        # self.close() 
    # def add_id_group_teacher_group(self):
        # self.open("teacher_group")
        # ids=self.cur.execute(f"SELECT study_group FROM teacher_group")
        # ids=ids.fetchall()
        # for id in ids:
            # id=id[0]
            # new_id=self.cur.execute(f"SELECT id FROM my_group WHERE name_group='{id}'")
            # new_id=new_id.fetchone()
            # if new_id!=None:
                # new_id=new_id[0]
                # self.cur.execute(f"UPDATE teacher_group SET id_group='{new_id}' WHERE study_group='{id}'")
        # self.close() 
    # def update_pupil_workout(self):
        # self.open("pupil_workout")
        # ids=self.cur.execute(f"SELECT id FROM pupil_workout")
        # ids=ids.fetchall()
        # for id in ids:
            # id=id[0]
            # ex=self.cur.execute(f"SELECT date_w FROM pupil_workout WHERE id='{id}'")
            # date_w=ex.fetchone()[0]
            # date_w=sit.searchWord(date_w," ")
            # ndate=date_w[0]
            # ntime=date_w[1]
            # self.cur.execute(f"UPDATE pupil_workout SET date_w='{ndate}' WHERE id='{id}'")
            # self.cur.execute(f"UPDATE pupil_workout SET time_w='{ntime}' WHERE id='{id}'")
        # self.close() 
    # def update_teacher_workout(self):
        # self.open("teacher_workout")
        # ids=self.cur.execute(f"SELECT id FROM teacher_workout")
        # ids=ids.fetchall()
        # for id in ids:
            # id=id[0]
            # ex=self.cur.execute(f"SELECT date_w FROM teacher_workout WHERE id='{id}'")
            # date_w=ex.fetchone()[0]
            # date_w=sit.searchWord(date_w," ")
            # ndate=date_w[0]

            # self.cur.execute(f"UPDATE teacher_workout SET date_w='{ndate}' WHERE id='{id}'")
        # self.close() 
# db=DB()
# db.update_pupil_workout()