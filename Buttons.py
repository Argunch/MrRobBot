import calendar
import datetime
import tools.search_inText as sit
import os


class InlineKeyboardMarkup():
    def __init__(self):
        self.new_keyb=[[]]
    def add(self, dimen,*args):
        if (len(self.new_keyb)<=dimen):
            self.new_keyb.append([])
        for j in args:
            self.new_keyb[dimen].append(j.txt)
        return self.new_keyb
    def assign(self):
        keyb={'inline_keyboard':self.new_keyb}
        return keyb
        
       
class InlineButton():
    def __init__(self,text,data=None):
        if data==None:
            self.txt={'text':text,'callback_data':text}
        else:
            self.txt={'text':text,'callback_data':data}

class MyBtn():
    def __init__(self):
        #номер листа разных списков
        # для тех случаев когда список состоит более чем из 20 элементов
        self.number_list=0
    def reset_list(self,len_object):
        self.number_list=len_object-1
        
    def start_menu(self):
        keyb_in=InlineKeyboardMarkup()
        data1=InlineButton("Добавить ученика")
        data2=InlineButton("Создать группу")
        data3=InlineButton("Список групп")
        data4=InlineButton("Статистика")
        keyb_in.add(0,data1,data2)
        keyb_in.add(1,data3,data4)
        return keyb_in
    
    def statistic_menu(self):
        keyb_in=InlineKeyboardMarkup()
        data1=InlineButton("Общая статистика")
        data2=InlineButton("Доход за период")
        data3=InlineButton("Назад")
        keyb_in.add(0,data1)
        keyb_in.add(1,data2)
        keyb_in.add(2,data3)
        return keyb_in.assign()
    
    def yes_no(self):
        keyb_in=InlineKeyboardMarkup()
        data1=InlineButton("Да")
        data2=InlineButton("Нет")
        keyb_in.add(0,data1,data2)
        return keyb_in
    
    def yes_no2(self,name_group):
        keyb_in=InlineKeyboardMarkup()
        data1=InlineButton("Да",name_group+" 1")
        data2=InlineButton("Нет",name_group+" 2")
        keyb_in.add(0,data1,data2)
        return keyb_in
    
    def update_or_change(self):
        keyb_in=InlineKeyboardMarkup()
        data1=InlineButton("Добавить")
        data2=InlineButton("Обновить")
        keyb_in.add(0,data1,data2)
        return keyb_in
    
    def weekdays(self):
        keyb_in=InlineKeyboardMarkup()
        days=['Пн','Вт','Ср','Чт','Пт','Сб','Вс']
        for day in days:
            keyb_in.add(1,InlineButton(day))
        return keyb_in
    def daytimes(self,mode):
        keyb_in=InlineKeyboardMarkup()
        if mode=="hours":
            data=[["07","08","09","10","11"],["12","13","14","15","16"],["17","18","19","20","21"]]
            number_row=-1
            for i in data:
                number_row+=1
                for j in i:
                    keyb_in.add(number_row,InlineButton(j))
        elif mode=="minutes":
            data=[["00","30"],["10","20","40","50"],["15","25","35","45","55"]]
            number_row=-1
            for i in data:
                number_row+=1
                for j in i:
                    keyb_in.add(number_row,InlineButton(j))
        elif mode=="dur_hours":
            data=[["01","02","03"]]
            number_row=-1
            for i in data:
                number_row+=1
                for j in i:
                    keyb_in.add(number_row,InlineButton(j))
        elif mode=="numbers":
            data=[["1","2","3","4"],["5","6","7","8"],["9","10","11","12"],["13","14","15","16"]]
            number_row=-1
            for i in data:
                number_row+=1
                for j in i:
                    keyb_in.add(number_row,InlineButton(j))
        return keyb_in
        
    def days_of_pays(self):
        keyb_in=InlineKeyboardMarkup()
        data1=InlineButton(1)
        data2=InlineButton(4)
        keyb_in.add(0,data1,data2) 
        return keyb_in.assign()
        
    def list_group(self, db):
        # Получаем список всех групп
        list_group = db.list_group()
        list_g = [lg[0] for lg in list_group]  # Преобразуем в плоский список
        
        wdays = ['Пн','Вт','Ср','Чт','Пт','Сб','Вс']
        
        # Создаем словарь: день недели -> список групп в этот день
        groups_by_day = {}
        for wd in wdays:
            groups_by_day[wd] = []
        
        # Заполняем словарь
        for group_id in list_g:
            day = db.options_group(group_id, "day")
            if day in groups_by_day:
                groups_by_day[day].append(group_id)
        
        # Удаляем дни без групп
        active_days = {day: groups for day, groups in groups_by_day.items() if groups}
        
        # Сортируем дни по порядку (Пн, Вт, Ср...)
        sorted_days = [day for day in wdays if day in active_days]
        
        # Создаем клавиатуру
        keyboard = InlineKeyboardMarkup()
        row_num = 0
        
        # Добавляем дни и группы
        for day in sorted_days:
            # Добавляем кнопку дня (неактивную)
            day_button = InlineButton(f"🗓{day}")
            keyboard.add(row_num, day_button)
            row_num += 1
            
            # Добавляем кнопки групп (максимум 2 в строке)
            groups = active_days[day]
            for i in range(0, len(groups), 2):  # Шаг 2 для 2 кнопок в строке
                row_buttons = []
                for j in range(2):
                    if i + j < len(groups):
                        group_id = groups[i + j]
                        name = db.get_data_group2("name_group", group_id)
                        row_buttons.append(InlineButton(name, group_id))
                
                if row_buttons:
                    keyboard.add(row_num, *row_buttons)
                    row_num += 1
        
        # Добавляем финальные кнопки
        lost_button = InlineButton("👦Потеряшки")
        makeup_button = InlineButton("👦Отработки")
        
        # Добавляем на новую строку
        keyboard.add(row_num, lost_button, makeup_button)
        
        return keyboard.assign()
        
        
    
    def list_group2(self,db,id_pupil):
        list_group=db.list_group()
        keyb_in=InlineKeyboardMarkup()
        i=0
        for gl in list_group:
            gl=str(gl[0])
            name_group=db.get_data_group2("name_group",gl)
            data=InlineButton(name_group,gl+"p")
            data2=InlineButton(self.get_group_presence(db,id_pupil,gl),gl)
            keyb_in.add(i,data,data2)
            i+=1
        ldata=InlineButton("Сохранить")
        keyb_in.add(i,ldata)
        return keyb_in
    
    def list_dateEx(self,db,id_group):
        keyb_in=InlineKeyboardMarkup()
        dEs=db.get_dateEx(id_group)
        if dEs!=None:
            i=0
            for de in dEs:
                data=InlineButton(de)
                keyb_in.add(i,data)
                i+=1
            return keyb_in.assign()
        
    def options_group(self):
        keyb_in=InlineKeyboardMarkup()
        data1=InlineButton("Изменить группу")
        data2=InlineButton("Список учеников")
        data4=InlineButton("Назад")
        data3=InlineButton("Отметить учеников")
        keyb_in.add(0,data3,data2)
        keyb_in.add(1,data4,data1)
        return keyb_in
    
    def clamp(number, min, max):
        return min if number < min else max if number> max else number
    
    def history_presence(self,db,id_pupil,id_group):
        keyb_in=InlineKeyboardMarkup()
        pres_list=db.get_pup_pres_list(id_pupil,id_group)
        is_lists=False
        num=0
        j=0
        if pres_list!=None:
            number_lists=len(pres_list)
            if number_lists>1:
                is_lists=True
            pres_list=pres_list[self.number_list]
            for i in range(num,len(pres_list)):
                data0=InlineButton(pres_list[i][0])
                data1=InlineButton(pres_list[i][1])
                data2=InlineButton(pres_list[i][2])
                data3=InlineButton(pres_list[i][3])
                data4=InlineButton("-",pres_list[i][4]) # pl[4] - полная дата
                keyb_in.add(j,data0,data1,data2,data3,data4)
                j+=1
                
        if is_lists:
            if self.number_list==number_lists-1:
                data=InlineButton("<")
                keyb_in.add(j,data)
                data=InlineButton(" ")
                keyb_in.add(j,data)
            elif self.number_list==0:
                data=InlineButton(" ")
                keyb_in.add(j,data)
                data=InlineButton(">")
                keyb_in.add(j,data)
            else:
                data=InlineButton("<")
                keyb_in.add(j,data)
                data=InlineButton(">")
                keyb_in.add(j,data)
            j+=1
        data=InlineButton("Назад")
        keyb_in.add(j,data)
        data=InlineButton("Данные")
        keyb_in.add(j,data)
        return keyb_in.assign()
    
    def update_history_presence(self,sign,max):
        if sign==">":
            if self.number_list<max-1:
                self.number_list+=1
        elif sign=="<":
            if self.number_list>0:
                self.number_list-=1
            
    def options_pupil(self,db,id_pupil):
        # id_group - нужен для отображения ставки согласно определенной группе
        keyb_in=InlineKeyboardMarkup()
        pupil=db.get_data_pupil("name_pupil",id_pupil)
        parent=db.options_pupil(id_pupil,"parent")
        age=db.options_pupil(id_pupil,"age")
        phone=db.options_pupil(id_pupil,"phone")
        name_groups=db.options_pupil(id_pupil,"name_group")
        is_one_group=True
        if name_groups==None:
            name_group="Нет группы"
        elif len(name_groups)>1:
            is_one_group=False
        elif name_groups!=[]:
            name_group=name_groups[0]
        
        b_parent=InlineButton(parent,"name_parent")
        b_pupil=InlineButton(pupil,"name_pupil")
        b_age=InlineButton(age,"age_pupil")
        b_phone=InlineButton(phone,"phone")
        if is_one_group:
            b_name_group=InlineButton(name_group,"name_group")

        data0=InlineButton("Родитель:","parent")
        data1=InlineButton("Ребенок:",pupil)
        data2=InlineButton("Возраст:","age")
        if is_one_group:
            data3=InlineButton("Группа:","group")
        else:
            data3=InlineButton("Группы","groups")
        data4=InlineButton("Телефон:",phone)
        data5=InlineButton("Ставка","price")
        data6=InlineButton("Документы","documents")
        data9=InlineButton("Заметки","notes")
        data7=InlineButton("Удалить","delete")
        data8=InlineButton("Назад","back")

        keyb_in.add(0,data0,b_parent)
        keyb_in.add(1,data1,b_pupil)
        keyb_in.add(2,data2,b_age)
        if is_one_group:
            keyb_in.add(3,data3,b_name_group)
        else:
            keyb_in.add(3,data3)
        keyb_in.add(4,data4,b_phone)
        num_str=4
        
        num_str+=1
        keyb_in.add(num_str,data5)
        num_str+=1
        keyb_in.add(num_str,data6,data9)
        keyb_in.add(num_str+1,data8,data7)
        # print(keyb_in.assign())
        return keyb_in
    
    def change_group(self,db,id_group):
        keyb_in=InlineKeyboardMarkup()
        name_group=db.options_group(id_group,"name_group")
        day=db.options_group(id_group,"day")
        time=db.options_group(id_group,"time")
        duration=db.options_group(id_group,"duration")
        # min_price=db.options_group(name,"min_price")
        # max_price=db.options_group(name,"max_price")
        date_start=db.options_group(id_group,"date_start")
        teachers=db.options_group(id_group,"teacher")
        mtype=db.options_group(id_group,"type")
        if mtype==None:
            mtype="нет"
        is_one_teacher=True
        if len(teachers)>1:
            is_one_teacher=False
        elif teachers!=[]:
            teacher=teachers[0]
        else:
            teacher="Нет учителя"
        b_group=InlineButton(name_group,"name_group")
        b_day=InlineButton(day,"day")
        
        b_time=InlineButton(time,"time")
        b_duration=InlineButton(duration,"duration")
        
        # b_min_price=InlineButton(min_price,"min_price")
        # b_max_price=InlineButton(max_price,"max_price")
        b_date_start=InlineButton(date_start,"date_start")
        b_type=InlineButton(mtype,"type")
        if is_one_teacher:
            b_teacher=InlineButton(teacher,"teacher")
        data0=InlineButton("Группа:","name")
        data1=InlineButton("День:","day")
        data2=InlineButton("Время:","time")
        data3=InlineButton("Продолжительность:","dur")
        # data4=InlineButton("Мин ставка","min_price")
        # data5=InlineButton("Макс ставка","max_price")
        data6=InlineButton("Дата старта","start_date")
        if is_one_teacher:
            data7=InlineButton("Преподаватель","teacher")
        else:
            data7=InlineButton("Преподаватели","teachers")
        data8=InlineButton("Тип", "type")
        data9=InlineButton("Удалить","delete")
        data10=InlineButton("Назад","back")
        keyb_in.add(0,data0,b_group)
        keyb_in.add(1,data1,b_day)
        keyb_in.add(2,data2,b_time)
        keyb_in.add(3,data3,b_duration)
        # keyb_in.add(4,data4,b_min_price)
        # keyb_in.add(5,data5,b_max_price)
        keyb_in.add(4,data6,b_date_start)
        if is_one_teacher: 
            keyb_in.add(5,data7,b_teacher)
        else:
            keyb_in.add(5,data7)
        keyb_in.add(6,data8,b_type)
        keyb_in.add(7,data10,data9)
        return keyb_in
    
    def group_price(self,db,id_pupil):
        keyb_in=InlineKeyboardMarkup()
        id_groups,prices=db.get_group_price(id_pupil)
        i=0
        if id_groups!=None:
            for i in range(len(id_groups)):
                name_group=db.get_data_group2("name_group",id_groups[i])
                btn_ng=InlineButton(name_group)
                btn_p=InlineButton(prices[i],id_groups[i])
                keyb_in.add(i,btn_ng)
                keyb_in.add(i,btn_p)
            lng=len(id_groups)
            btn_back=InlineButton("Назад")
            keyb_in.add(lng,btn_back)
            return keyb_in.assign()
        
    def menu_documents(self):
        keyb_in = InlineKeyboardMarkup()
        data1=InlineButton("Показать")
        data2=InlineButton("Добавить")
        back=InlineButton("Назад")
        keyb_in.add(0,data1,data2)
        keyb_in.add(1,back)
        return keyb_in.assign()
    
    def menu_notes(self):
        keyb_in = InlineKeyboardMarkup()
        
        create=InlineButton("Создать")
        back=InlineButton("Назад")
        
        # keyb_in.add(0,data1,data2)
        keyb_in.add(1,create,back)
        return keyb_in.assign()
        
    def set_type_group(self):
        keyb_in = InlineKeyboardMarkup()
        discount=InlineButton("Дисконт")
        normal=InlineButton("Обычная")
        keyb_in.add(0,discount)
        keyb_in.add(1,normal)
        return keyb_in.assign()

    def change_workout_group(self,db,date_w,time_w):

        keyb_in = InlineKeyboardMarkup()
        duration = db.options_workout_group(date_w,time_w,"duration")
        teachers = db.options_workout_group(date_w,time_w,"teachers")
        is_one_teacher = True
        if teachers==None:
            teacher = "Нет учителя"
        elif len(teachers) > 1:
            is_one_teacher = False
        elif len(teachers) == 1:
            teacher = teachers[0]


        b_date=InlineButton(date_w,"date")
        b_time=InlineButton(time_w,"time")
        b_duration=InlineButton(duration,"duration")
        if is_one_teacher:
            b_teacher = InlineButton(teacher, "teacher")

        data0=InlineButton("Дата:")
        data1=InlineButton("Время:")
        data2=InlineButton("Длительность:")
        if is_one_teacher:
            data3=InlineButton("Преподаватель")
        else:
            data3=InlineButton("Преподаватели")
        data4 = InlineButton("Назад")
        data5=InlineButton("Удалить")

        keyb_in.add(0,data0,b_date)
        keyb_in.add(1,data1,b_time)
        keyb_in.add(2,data2,b_duration)
        if is_one_teacher:
            keyb_in.add(3, data3, b_teacher)
        else:
            keyb_in.add(3, data3)
        keyb_in.add(4,data4,data5)
        return keyb_in.assign()
    
    def dates_group(self,db,id_group):
        keyb_in=InlineKeyboardMarkup()
        dates_full,dates_txt=db.dates_group(id_group)
        is_lists=False
        num=0
        j=0
        if len(dates_full)>0:
            number_lists=len(dates_full)
            if number_lists>1:
                is_lists=True
            
            dates_full=dates_full[self.number_list]
            dates_txt=dates_txt[self.number_list]
            for i in range(len(dates_full)):
                j=i
                data1=InlineButton(dates_txt[i],dates_full[i])
                data3=InlineButton("i",dates_full[i]+"i")
                data2=InlineButton("-",dates_full[i]+"-")
                keyb_in.add(i,data1,data3,data2)
        j+=1
        if is_lists:
            if self.number_list==number_lists-1:
                data=InlineButton("<")
                keyb_in.add(j,data)
                data=InlineButton(" ")
                keyb_in.add(j,data)
            elif self.number_list==0:
                data=InlineButton(" ")
                keyb_in.add(j,data)
                data=InlineButton(">")
                keyb_in.add(j,data)
            else:
                data=InlineButton("<")
                keyb_in.add(j,data)
                data=InlineButton(">")
                keyb_in.add(j,data)
            j+=1
        data1=InlineButton("+")
        data2=InlineButton("Назад")
        keyb_in.add(j,data2,data1)
        # print(keyb_in.assign())
        return keyb_in.assign()
    def update_dates_group(self,sign,max):
        if sign==">":
            if self.number_list<max-1:
                self.number_list+=1
        elif sign=="<":
            if self.number_list>0:
                self.number_list-=1
    # def dates_group(self,db,name):
        # dates_full,dates_txt=db.dates_group(name)
        # keyb_in=InlineKeyboardMarkup()
        # if len(dates_full)>0:
            # j=0
            # for i in range(len(dates_full)):
                # data1=InlineButton(dates_txt[i],dates_full[i])
                # data2=InlineButton(dates_txt[i],dates_full[i])
                # keyb_in.add(j,data1)
                # if (i+1)%4==0:
                    # j+=1 
            # data2=InlineButton("Назад")
            # if len(dates_txt)%4!=0:  
                # keyb_in.add(j+1,data2)
            # else:
                # keyb_in.add(j,data2)
            # return keyb_in,dates_full
        # else:
            # data1=InlineButton("Группа еще не стартовала")
            # keyb_in.add(0,data1)
            # data2=InlineButton("Назад")
            # keyb_in.add(1,data2)
            # return keyb_in, None
        # if len(dates_txt)!=0:
            # data1=InlineButton(dates_txt[0])
            # keyb_in.add(0,data1)
            # data2=InlineButton("Назад")
            # keyb_in.add(1,data2)
            # return keyb_in,dates_full
        # else:
            # data1=InlineButton("Группа еще не стартовала")
            # keyb_in.add(0,data1)
            # data2=InlineButton("Назад")
            # keyb_in.add(1,data2)
            # return keyb_in, None
    def info_pupil_group(self,db,id_group,mdate):
        pg,id_ps=db.pupil_group(id_group)
        keyb_in=InlineKeyboardMarkup()
        if len(id_ps)!=0:
            i=0
            for j in range(len(id_ps)):
                data=InlineButton(pg[j][0],id_ps[j][0])
                data2=db.get_pay(mdate,id_group,id_ps[j][0])
                data2=InlineButton(data2)
                data3=self.get_symbol_presence(db,id_ps[j][0],mdate,id_group)
                data3=InlineButton(data3,id_ps[j][0])
                keyb_in.add(i,data,data3)
                i+=1
            data=InlineButton("Назад") 
            keyb_in.add(i,data)
            data=InlineButton("Изменить") 
            keyb_in.add(i,data)
        else:
            data=InlineButton("Добавить ученика") 
            keyb_in.add(0,data)
            data=InlineButton("Назад") 
            keyb_in.add(1,data)
            
        return keyb_in
    
    def show_documents(self,db,id_pupil):
        keyb_in=InlineKeyboardMarkup()
        
        path=f"Docs/{id_pupil}"
        list_docs=os.listdir(path)
        i=0
        for ld in list_docs:
            data=InlineButton(ld)
            data2=InlineButton("-","- "+ld)
            keyb_in.add(i,data,data2)
            i+=1
        back_btn=InlineButton("Назад")
        keyb_in.add(i,back_btn)
        return keyb_in.assign()
    
    def pupil_group(self,db,name_group,mdate,mode=None):
        pg,ids=db.pupil_group(name_group)
        keyb_in=InlineKeyboardMarkup()
        if len(pg)!=0:
            i=0
            for j in range(len(ids)):
                data=InlineButton(pg[j][0])
                data2=db.get_pay(mdate,name_group,ids[j][0])
                data2=InlineButton(data2)
                data3=self.get_symbol_presence(db,ids[j][0],mdate,name_group)
                data3=InlineButton(data3,ids[j][0])
                keyb_in.add(i,data,data3,data2)
                i+=1
            # for pg in pupil_group:
                # data=InlineButton(pg[0])
                # data2=db.get_pay(mdate,name_group,pg[0])
                # data2=InlineButton(data2)
                # data3=self.get_symbol_presence(db,pg[0],mdate,name_group)
                # data3=InlineButton(data3,pg[0])
                # keyb_in.add(i,data,data3,data2)
                # i+=1
            # если нужно отметить группу то добавим кнопку "далее"
            if mode=="accomp":
                data=InlineButton("Далее")
                keyb_in.add(i,data)
            else:
                data=InlineButton("Сохранить")
                keyb_in.add(i,data)
        else:
            data=InlineButton("Добавить ученика") 
            keyb_in.add(0,data)
        return keyb_in
        
    # def pupil_group_list(self,db,name_group):
        # pupil_group,ids=db.pupil_group(name_group)
        # keyb_in=InlineKeyboardMarkup()
        # if len(pupil_group)!=0:
            # i=0
            # # for pg in pupil_group:
            # for i in range(len(pupil_group)):
                # pg=pupil_group[i][0]
                # id=str(ids[i][0])
                # print(id)
                # # budget=db.budget_pupil(pg[0],name_group,"after_budget")
                # budget=db.get_pg_info(pg,name_group,'budget')
                # data1=InlineButton(pg,id+"-")
                # data2=InlineButton(budget)
                # data3=InlineButton("+",pg+"-"+str(budget)+"+")
                # keyb_in.add(i,data1,data2,data3)
                # i+=1
            # data=InlineButton("Назад","back")
            # keyb_in.add(i,data)
        # else:
            # data=InlineButton("Добавить ученика","add_pupil")
            # keyb_in.add(0,data)
            # data = InlineButton("Назад", "back")
            # keyb_in.add(1, data)
        # return keyb_in
    
    def pupil_group_list(self,db,id_group):
        pupil_group,ids=db.pupil_group(id_group)
        keyb_in=InlineKeyboardMarkup()
        if len(pupil_group)!=0:
            i=0
            # for pg in pupil_group:
            for i in range(len(pupil_group)):
                pg=pupil_group[i][0]
                id=str(ids[i][0])
                # print(id)
                # budget=db.budget_pupil(pg[0],name_group,"after_budget")
                budget=db.get_pg_info(id,id_group,'budget')
                data1=InlineButton(pg,id+"-")
                data2=InlineButton(budget)
                data3=InlineButton("+",id+"-"+str(budget)+"+")
                keyb_in.add(i,data1,data2,data3)
                i+=1
            data=InlineButton("Назад","back")
            keyb_in.add(i,data)
        else:
            data=InlineButton("Добавить ученика","add_pupil")
            keyb_in.add(0,data)
            data = InlineButton("Назад", "back")
            keyb_in.add(1, data)
        return keyb_in
    
    def pupil_datePays(self,db,id_group,id_pupil):
        keyb_in=InlineKeyboardMarkup()
        datePays,dp_word=db.get_datePay(id_group,id_pupil)
        is_list=False
        num=0
        if datePays!=None: 
            number_lists=len(datePays)
            if number_lists>1:
                is_list=True
            datePays=datePays[self.number_list]
            dp_word=dp_word[self.number_list]
            for i in range(num,len(datePays)):
                data1=InlineButton(dp_word[i][0])
                data2=InlineButton(dp_word[i][1])
                data3=InlineButton(datePays[i][2])
                data4=InlineButton("-",datePays[i][1]+"_delete")
                keyb_in.add(i,data1,data2,data3,data4)
        
        j=len(datePays)
        if is_list:
            if self.number_list==number_lists-1:
                data=InlineButton("<","left")
                keyb_in.add(j,data)
                data=InlineButton(" ")
                keyb_in.add(j,data)
            elif self.number_list==0:
                data=InlineButton(" ")
                keyb_in.add(j,data)
                data=InlineButton(">","right")
                keyb_in.add(j,data)
            else:
                data=InlineButton("<","left")
                keyb_in.add(j,data)
                data=InlineButton(">","right")
                keyb_in.add(j,data)
            j+=1
        data1=InlineButton("+","_add")
        data2=InlineButton("Назад","back")
        keyb_in.add(j,data2,data1)
        return keyb_in.assign()     
        # i=0
        # if datePays!=None: 
            # for i in range(len(datePays)):
            
            # 2[]:0-дата оплаты
            # 2[]:1-даты оплаченных занятий
            # 2[]:2-сумма оплаты
            # 3[]:0-n-дата n-ого оплаченного занятия
                # data1=InlineButton(dp_word[i][0])
                # data2=InlineButton(dp_word[i][1][0])
                # if dp_word[i][1][0]==dp_word[i][1][-1]:
                    # data3=InlineButton(" ")
                # else:
                    # data3=InlineButton(dp_word[i][1][-1])
                # data4=InlineButton(datePays[i][2])
                # data5=InlineButton("-",datePays[i][0]+"_delete")
                # keyb_in.add(i,data1,data2,data3,data4,data5)
                # i+=1
        # data=InlineButton("+","_add")
        # keyb_in.add(i,data)
        # i+=1
        # data=InlineButton("Назад","back")
        # keyb_in.add(i,data)
        # return keyb_in.assign()

    def update_datePays(self,sign,max):
        if sign==">":
            if self.number_list<max-1:
                self.number_list+=1
        elif sign=="<":
            if self.number_list>0:
                self.number_list-=1
    
    def pupil_nogroup_list(self,db):
        keyb_in=InlineKeyboardMarkup()
        mlist=db.pupil_nogroup_list()
        j=0
        for i in mlist:
            idp=i
            name_pupil=db.get_data_pupil("name_pupil",idp)
            data=InlineButton(name_pupil,idp)
            keyb_in.add(j,data)
            j+=1

        if mlist==[]:
            data=InlineButton("Нет потеряшек")
            keyb_in.add(0,data)
        return keyb_in

    def work_out(self):
        keyb_in=InlineKeyboardMarkup()
        data1=InlineButton("Дети")
        data2=InlineButton("Группы")
        data3=InlineButton("Расписание")
        keyb_in.add(0,data1,data2)
        keyb_in.add(1,data3)
        return keyb_in
        
    def workout_groups(self,db):
        keyb_in = InlineKeyboardMarkup()
        id_wgs=db.get_workout_grId()
        l=0
        if id_wgs!=None:
            for id in id_wgs:
                id=id[0]
                # получаем дату отработки
                mdate=db.get_workout_grData("date",id)
                mdate=sit.searchWord(mdate,"-")
                # узнаем сколько дней прошло со дня отработки
                dyear=mdate[0]
                dmonth = mdate[1]
                dday = mdate[2]
                d1=datetime.datetime(int(dyear),int(dmonth),int(dday))
                now=datetime.datetime.now()
                d2=datetime.datetime(int(now.year),int(now.month),int(now.day))
                tdelta=d2-d1
                if (tdelta.days<30):
                    # mdate = db.date_format("day_and_month", mdate)
                    mdate = dday+"."+dmonth
                    mtime=db.get_workout_grData("time",id)
                    mdate+=" "+mtime
                    mdur=db.get_workout_grData("duration",id)
                    mdur=sit.searchWord(mdur,":")
                    mdurH=int(mdur[0])
                    mdurM=int(mdur[1])
                    mtime=sit.searchWord(mtime,":")
                    mhour=int(mtime[0])
                    mmin=int(mtime[1])
                    mtime2=datetime.timedelta(hours=mhour,minutes=mmin)+datetime.timedelta(hours=mdurH,minutes=mdurM)
                    mtime2=sit.searchWord(str(mtime2),":")
                    mtime2=mtime2[0]+":"+mtime2[1]
                    mdate+="-"+mtime2
                    data=InlineButton(mdate,id)
                    keyb_in.add(l,data)
                    l+=1
        data1=InlineButton("Добавить отработку")
        data2=InlineButton("Назад")
        keyb_in.add(l,data1,data2)
        return keyb_in.assign()

    def workout_groups_list_id(self,my_ids,db):
        keyb_in = InlineKeyboardMarkup()
        l=0
        for my_id in my_ids:
            # получаем дату отработки
            mdate=db.get_workout_grData("date",my_id)
            mdate=sit.searchWord(mdate,"-")
            # узнаем сколько дней прошло со дня отработки
            dyear=mdate[0]
            dmonth = mdate[1]
            dday = mdate[2]
            
            mdate = dday+"."+dmonth
            mtime=db.get_workout_grData("time",my_id)
            mdate+=" "+mtime
            data=InlineButton(mdate,my_id)
            keyb_in.add(l,data)
            l+=1
        data=InlineButton("Назад")
        keyb_in.add(l,data)
        return keyb_in.assign()
            
            
    def list_pupils_needw(self,db):
        # просто список детей которым нужна отработка
        # без возможности их добавить в конкретную группу
        # отработки
        keyb_in = InlineKeyboardMarkup()
        id_pupils=db.get_pupils_needw("names")
        l=0
        if id_pupils!=None:
            for ip in id_pupils:
                p=db.get_data_pupil("name_pupil",ip)
                data1=InlineButton(p,ip)
                date_exs = db.get_daAti_exs(ip)
                
                for date_ex in date_exs:
                    
                    de=self.change_date_ex(date_ex,db)
                    data2=InlineButton(de,str(ip)+" "+str(date_ex))
                    # cd=date_ex+"_p_"+str(l)
                    keyb_in.add(l,data1,data2)
                    l+=1
        else:
            data = InlineButton("Все занятия отработаны")
            keyb_in.add(l, data)
            l+=1
        data = InlineButton("Назад")
        keyb_in.add(l, data)
        return keyb_in.assign()
    
    
    def pupils_needw(self,db,id_group):
        # дети которым нужна отработка
        keyb_in = InlineKeyboardMarkup()
        id_pupils=db.get_pupils_needw("names")
        mdate = db.get_workout_grData("date", id_group)
        # mtime = db.get_workout_grData("time", id_group)
        date_w = mdate
        l=0
        if id_pupils!=None:
            for ip in id_pupils:
                p=db.get_data_pupil("name_pupil",ip)
                data1=InlineButton(p,ip)
                date_exs = db.get_daAti_exs(ip)
                for date_ex in date_exs:
                    de=self.change_date_ex(date_ex,db)
                    data2=InlineButton(de,str(ip)+" "+str(date_ex))
                    cd=date_ex+"()"+str(l)
                    data3=InlineButton(self.pupil_part_w(db,ip,date_w,date_ex),cd)
                    keyb_in.add(l,data1,data2,data3)
                    l+=1
            data = InlineButton("Сохранить")
            keyb_in.add(l, data)
            return keyb_in.assign()

    def pupil_part_w(self,db,ip,date_w,date_ex):
        part=db.get_pupil_part_w(ip,date_w,date_ex)
        if part==None:
            data=db.emoji("no")
        else:
            data=db.emoji("yes")
        return data
    def in_workout_group(self,db,id_group):
        keyb_in = InlineKeyboardMarkup()
        l=0
        mdate = db.get_workout_grData("date", id_group)
        mtime = db.get_workout_grData("time", id_group)
        date_w = mdate+" "+mtime
        id_pws = db.get_workout_pupils(date_w)
        if id_pws != None:
            for id_pw in id_pws:
                pw=db.get_data_pupil("name_pupil",id_pw)
                data1 = InlineButton(pw,id_pw)
                # получаем дату занятия, которое нужно отработать
                date_ex=db.get_workout_ex(id_pw,date_w)
                
                if date_ex!=[]:
                    for de in date_ex:
                        de=de[0]
                        data2 = InlineButton(self.get_symbol_presence_w(db, id_pw, date_w,de), de+"()"+str(l))
                        # de = self.change_date_ex(de, db)
                        # data3=InlineButton(de,id_pw+" d")
                        
                        new_de = self.change_date_ex(de, db)
                        id_pupil_workout=db.get_workout_grData("id_pupil_workout",id_pw,date_w,de)
                        data3=InlineButton(new_de,str(id_pw)+" "+str(de))
                        
                        time_w=db.get_workout_grData("time_w",id_pupil_workout)
                        
                        data4=InlineButton(time_w,str(id_pupil_workout)+" "+"time_w")
                        keyb_in.add(l,data1,data3,data4,data2)
                        l += 1
            data = InlineButton("Сохранить")
            keyb_in.add(l,data)
            l += 1
        data1 = InlineButton("Ученики")
        data2=InlineButton("Изменить")
        data3=InlineButton("Назад")
        keyb_in.add(l,data1,data2)
        keyb_in.add(l+1,data3)
        return keyb_in.assign()

    def change_pupil_date_ex(self,id_pupil,db):
        keyb_in = InlineKeyboardMarkup()
        date_exs=db.get_daAti_exs(id_pupil)
        if date_exs!=None:
            i=0
            for date_ex in date_exs:
                sh_date_ex = self.change_date_ex(date_ex,db)
                data1=InlineButton(sh_date_ex)
                data2=InlineButton(self.get_symbol_presence_date_ex(db,id_pupil,date_ex),date_ex)
                keyb_in.add(i,data1,data2)
                i+=1
            data = InlineButton("Сохранить")
            keyb_in.add(i, data)
            return keyb_in.assign()

    def change_date_ex(self,date_ex,db):
        index1 = sit.searchIndex(date_ex, "-")
        index2 = sit.searchIndex(date_ex, " ")
        month = date_ex[5:index1[1]]
        day = date_ex[index1[1] + 1:index2[0]]
        time = date_ex[index2[0] + 1:]
        date_ex = day + '.' + month + ' ' + time
        return date_ex
    def changeDate_front(self,date):
        index1 = sit.searchIndex(date, "-")
        month = date[5:index1[1]]
        day = date[index1[1] + 1:]
        date=day+"."+month
        return date
        
    def list_teacher(self,db,id_group):
        lt=db.list_teacher()
        if lt!=None:
            keyb_in=InlineKeyboardMarkup()
            i=0
            for t in lt:
                t=t[0]
                if t!=None:
                    data=InlineButton(t,i)
                    data2=InlineButton(self.get_teacher_presence(db,t,id_group),t)
                    keyb_in.add(i,data,data2)
                    i+=1
            data=InlineButton("Сохранить")
            keyb_in.add(i,data)
            return keyb_in       

    def list_teacher_workout(self,db,date_w):
        lt=db.list_teacher()
        if lt!=None:
            keyb_in = InlineKeyboardMarkup()
            i = 0
            for t in lt:
                t = t[0]
                if t != None:
                    data = InlineButton(t, i)
                    data2 = InlineButton(self.get_teacher_workout_presence(db, t, date_w), t)
                    keyb_in.add(i, data, data2)
                    i += 1
            data = InlineButton("Сохранить")
            keyb_in.add(i, data)
            return keyb_in.assign()

    def get_symbol_presence(self,db,id_pupil,mdate,id_group):
        presence=db.get_presence(id_pupil,mdate,id_group)
        if presence=="0" or presence==None or presence=="-1":
            return db.emoji("no")
        else:
            return db.emoji("yes")
    def get_symbol_presence_w(self,db,id_pupil,date_w,date_ex):
        presence = db.get_presence_w(id_pupil, date_w,date_ex)
        if presence == "0" or presence == None:
            return db.emoji("no")
        else:
            return db.emoji("yes")

    def get_symbol_presence_date_ex(self,db,id_pupil,date_ex):
        presence = db.get_presence_date_ex(id_pupil, date_ex)
        if presence == "0" or presence == None:
            return db.emoji("no")
        else:
            return db.emoji("yes")

    def get_teacher_presence(self,db,name_teacher,id_group):
        presence=db.get_teacher_presence(name_teacher,id_group)
        if presence == 0:
            return db.emoji("no")
        else:
            return db.emoji("yes")

    def get_teacher_workout_presence(self,db,teacher,date_w):
        presence=db.get_teacher_workout_presence(teacher,date_w)
        if presence==0:
            return db.emoji("no")
        else:
            return db.emoji("yes")

    def get_group_presence(self,db,id_pupil,id_group):
        presence=db.get_group_presence(id_pupil,id_group)
        if presence==0:
            return db.emoji("no")
        else:
            return db.emoji("yes")
    
    




class Calendar():
    def __init__(self):
        self.month=-1
        self.year=-1
    def reset(self):
        now=datetime.datetime.now()
        self.month=now.month
        self.year=now.year
    def create_cal(self):
        keyb_in=InlineKeyboardMarkup()

        month_name=calendar.month_name[self.month]

        data=InlineButton(f"{month_name} {self.year}")
        keyb_in.add(0,data)

        days=['Пн','Вт','Ср','Чт','Пт','Сб','Вс']
        for day in days:
            keyb_in.add(1,InlineButton(day))
        my_calendar = calendar.monthcalendar(self.year,self.month)
        week_number=1
        for week in my_calendar:
            week_number+=1
            for day in week:
                if(day==0):
                    keyb_in.add(week_number,InlineButton(' '))
                else:
                    keyb_in.add(week_number,InlineButton(day))
        arrows_row=week_number+1
        keyb_in.add(arrows_row,InlineButton("<"))
        keyb_in.add(arrows_row,InlineButton(" "))
        keyb_in.add(arrows_row,InlineButton(">"))
        
        return keyb_in
    
    def cr_cal_work(self,db):
        keyb_in=InlineKeyboardMarkup()

        month_name=calendar.month_name[self.month]

        data=InlineButton(f"{month_name} {self.year}")
        keyb_in.add(0,data)

        days=['Пн','Вт','Ср','Чт','Пт','Сб','Вс']
        for day in days:
            keyb_in.add(1,InlineButton(day))
        my_calendar = calendar.monthcalendar(self.year,self.month)
        week_number=1
        for week in my_calendar:
            week_number+=1
            for day in week:
                if(day==0):
                    keyb_in.add(week_number,InlineButton(' '))
                else:
                    # ищем есть отработка или нет
                    if day<10:
                        nday=f"0{day}"
                    else:
                        nday=day
                    month=self.month
                    if month<10:
                        month=f"0{month}"
                    year=str(self.year)
                    month=str(month)
                    nday=str(nday)
                    mdate=year+"-"+month+"-"+nday
                    
                    is_exist=db.is_exist_workout(mdate)
                    
                    if is_exist==True:
                        keyb_in.add(week_number,InlineButton(db.emoji("pw")+str(day)))
                    else:
                        keyb_in.add(week_number,InlineButton(day))
                    ###
                    
        arrows_row=week_number+1
        keyb_in.add(arrows_row,InlineButton("<"))
        keyb_in.add(arrows_row,InlineButton(" "))
        keyb_in.add(arrows_row,InlineButton(">"))
        
        row=arrows_row+1
        keyb_in.add(row,InlineButton("Назад"))
        
        return keyb_in.assign()
    
    def cr_cal_group(self,db,id_group):
            keyb_in=InlineKeyboardMarkup()

            month_name=calendar.month_name[self.month]

            data=InlineButton(f"{month_name} {self.year}")
            keyb_in.add(0,data)

            days=['Пн','Вт','Ср','Чт','Пт','Сб','Вс']
            for day in days:
                keyb_in.add(1,InlineButton(day))
            my_calendar = calendar.monthcalendar(self.year,self.month)
            week_number=1
            for week in my_calendar:
                week_number+=1
                for day in week:
                    if(day==0):
                        keyb_in.add(week_number,InlineButton(' '))
                    else:
                        # ищем есть отработка или нет
                        if day<10:
                            nday=f"0{day}"
                        else:
                            nday=day
                        month=self.month
                        if month<10:
                            month=f"0{month}"
                        year=str(self.year)
                        month=str(month)
                        nday=str(nday)
                        mdate=year+"-"+month+"-"+nday
                        weekday=datetime.date(int(year),int(month),int(nday)).strftime('%a')
                        is_exist=db.is_exist_exercise(weekday,id_group)
                        if is_exist==True:
                            keyb_in.add(week_number,InlineButton(db.emoji("pw")+str(day)))
                        else:
                            keyb_in.add(week_number,InlineButton(day))
                        ###
                        
            arrows_row=week_number+1
            keyb_in.add(arrows_row,InlineButton("<"))
            keyb_in.add(arrows_row,InlineButton(" "))
            keyb_in.add(arrows_row,InlineButton(">"))
            
            row=arrows_row+1
            keyb_in.add(row,InlineButton("Назад"))
            return keyb_in.assign()    
    
    def update_month(self,add):
        if add==">":
            if self.month>=12:
                self.month=1
                self.year+=1
            else:
                self.month+=1
        elif add=="<":
            if self.month<=1:
                self.month=12
                self.year-=1
            else:
                self.month-=1
    
        
    def get_now_data(self,form):
        now=datetime.datetime.now()
        month=now.strftime('%m')
        day=now.strftime('%d')
        hour=now.strftime('%H')
        minute=now.strftime('%M')
        if form=="datatime":
            data=f"{now.year}-{month}-{day} {hour}:{minute}"
            return data
        elif form=="data":
            data=f"{now.year}-{month}-{day}"
            return data
        elif form=="time":
            data=f"{hour}:{minute}"
            return data
    
    
# from DB import DB 
# db=DB()
# btn=MyBtn()
# btn.list_group(db)
