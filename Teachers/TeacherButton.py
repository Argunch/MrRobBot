import datetime
import tools.search_inText as sit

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
        pass

    def yes_no(self):
        keyb_in=InlineKeyboardMarkup()
        data1=InlineButton("Да")
        data2=InlineButton("Нет")
        keyb_in.add(0,data1,data2)
        return keyb_in.assign()

    def get_symbol_presence(self,db,id_pupil,mdate,id_group):
        presence=db.get_presence(id_pupil,mdate,id_group)
        if presence=="0" or presence==None or presence=="-1":
            return db.emoji("no")
        else:
            return db.emoji("yes")

    def start_menu(self):
        keyb_in = InlineKeyboardMarkup()
        data1 = InlineButton("Список групп")
        keyb_in.add(0, data1)
        return keyb_in.assign()

    def reset_list(self,len_object):
        self.number_list=len_object-1

    def list_group(self, db, chat_id):
        name_teacher=db.getUser_byChatId("name",chat_id)
        list_group = db.list_group(name_teacher)
        keyb_in = InlineKeyboardMarkup()
        print(list_group)
        if list_group!=[]:
            list_g = []
            for lg in list_group:
                lg = lg[0]
                list_g.append(lg)
            list_group = list_g

            num_row = 0
            for id_group in list_group:
                name_group = db.get_data_group2("name_group", id_group)
                button = InlineButton(name_group,id_group)
                keyb_in.add(num_row, button)
                num_row+=1
        else:
            data1 = InlineButton("Нет групп")
            keyb_in.add(0, data1)
        return keyb_in.assign()

    def options_group(self):
        keyb_in=InlineKeyboardMarkup()

        data1=InlineButton("Отметить учеников")
        data2=InlineButton("Назад")

        keyb_in.add(0,data1)
        keyb_in.add(1,data2)
        return keyb_in.assign()

    def update_dates_group(self,sign,max):
        if sign==">":
            if self.number_list<max-1:
                self.number_list+=1
        elif sign=="<":
            if self.number_list>0:
                self.number_list-=1

    # def dates_group(self, db, id_group):
    #     keyb_in = InlineKeyboardMarkup()
    #     dates_full, dates_txt = db.dates_group(id_group)
    #     is_lists = False
    #     num = 0
    #     j = 0
    #     if len(dates_full) > 0:
    #         number_lists = len(dates_full)
    #         if number_lists > 1:
    #             is_lists = True
    #
    #         dates_full = dates_full[self.number_list]
    #         dates_txt = dates_txt[self.number_list]
    #         for i in range(len(dates_full)):
    #             j = i
    #             data1 = InlineButton(dates_txt[i], dates_full[i])
    #             data3 = InlineButton("i", dates_full[i] + "i")
    #             keyb_in.add(i, data1, data3)
    #     j += 1
    #     if is_lists:
    #         if self.number_list == number_lists - 1:
    #             data = InlineButton("<")
    #             keyb_in.add(j, data)
    #             data = InlineButton(" ")
    #             keyb_in.add(j, data)
    #         elif self.number_list == 0:
    #             data = InlineButton(" ")
    #             keyb_in.add(j, data)
    #             data = InlineButton(">")
    #             keyb_in.add(j, data)
    #         else:
    #             data = InlineButton("<")
    #             keyb_in.add(j, data)
    #             data = InlineButton(">")
    #             keyb_in.add(j, data)
    #         j += 1
    #     data2 = InlineButton("Назад")
    #     data3 = InlineButton("Список групп")
    #     keyb_in.add(j, data2,data3)
    #     return keyb_in.assign()

    def dates_group(self, db, id_group):
        keyb_in = InlineKeyboardMarkup()
        dates_full, dates_txt = db.dates_group(id_group)

        td_year = datetime.date.today().strftime('%Y')
        td_month = datetime.date.today().strftime('%m')
        td_day = datetime.date.today().strftime('%d')
        d0 = datetime.date(int(td_year), int(td_month), int(td_day))
        keyb_i = 0
        isFindGroups=False
        if len(dates_full) > 0:

            for i in range(len(dates_full)):
                datesf=dates_full[i]
                for j in range(len(datesf)):
                    date=datesf[j]
                    date_start=sit.searchWord(date," ")
                    date_start=sit.searchWord(date_start[0],"-")
                    st_year=date_start[0]
                    st_month=date_start[1]
                    st_day=date_start[2]
                    d1 = datetime.date(int(st_year),int(st_month),int(st_day))
                    delta = (d1-d0).days
                    if delta<=0 and delta>=-4:
                        data1 = InlineButton(dates_txt[i][j], dates_full[i][j])
                        data3 = InlineButton("i", dates_full[i][j] + "i")
                        keyb_in.add(keyb_i, data1, data3)
                        keyb_i+=1
                        isFindGroups=True

        if isFindGroups==False:
            data1 = InlineButton("Занятий в ближайшее время нет")
            keyb_in.add(keyb_i, data1)
            keyb_i += 1
            
        data2 = InlineButton("Назад")
        data3 = InlineButton("Список групп")
        keyb_in.add(keyb_i, data2,data3)
        return keyb_in.assign()







    def info_pupil_group(self, db, id_group, mdate):
        pg, id_ps = db.pupil_group(id_group)
        keyb_in = InlineKeyboardMarkup()
        if len(id_ps) != 0:
            i = 0
            for j in range(len(id_ps)):
                data = InlineButton(pg[j][0], id_ps[j][0])
                data2 = self.get_symbol_presence(db, id_ps[j][0], mdate, id_group)
                data2 = InlineButton(data2, id_ps[j][0])
                keyb_in.add(i, data, data2)
                i += 1
            data = InlineButton("Назад")
            keyb_in.add(i, data)
            data = InlineButton("Изменить")
            keyb_in.add(i, data)
        else:
            data = InlineButton("Нет учеников")
            keyb_in.add(0, data)
            data = InlineButton("Назад")
            keyb_in.add(1, data)
        return keyb_in.assign()

    def pupil_group(self,db,name_group,mdate):
        pg,ids=db.pupil_group(name_group)
        keyb_in=InlineKeyboardMarkup()
        i=0
        for j in range(len(ids)):
            data=InlineButton(pg[j][0])
            data2=db.get_pay(mdate,name_group,ids[j][0])
            data2=InlineButton(data2)
            data3=self.get_symbol_presence(db,ids[j][0],mdate,name_group)
            data3=InlineButton(data3,ids[j][0])
            keyb_in.add(i,data,data3,data2)
            i+=1
        data=InlineButton("Сохранить")
        keyb_in.add(i,data)
        return keyb_in.assign()

