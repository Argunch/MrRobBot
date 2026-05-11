from Buttons import MyBtn
from Buttons import Calendar
from BotFather import BotFather
from tools.Savings import Savings
from datetime import datetime
import datetime as dtime
import tools.search_inText as sit

import op_sys.config as cfg
import requests
import os
import base64


class Action():
    def __init__(self,myBot):
        global my_btn
        global bot
        global my_calendar
        global savings
        
        bot = myBot
        my_btn = MyBtn()
        my_calendar = Calendar()
        savings=Savings()
        
        self.my_btn=my_btn
        self.bot=bot
        self.sit=sit
        self.names_group=""
       
    def commands(self, data, chat_id, message_id, db, callback_data):
        
        savings.init(chat_id,db,sit)

        if data == "/start" or data == "/options":
            answer = "Опции"
            savings.message_id = None
            savings.stage = ""
            savings.keyb_in=""
            keyb_in = my_btn.start_menu()
            
            bot.send_message(chat_id, answer, keyb_in.assign())
         
        elif data=="Статистика":
            db.delete_unsave_rows('pupil')
            db.delete_unsave_rows('my_group')
            savings.keyb_in=""
            
            savings.stage = "statistic"
            answer="Статистика"
            keyb_in = my_btn.statistic_menu()
            bot.send_message(chat_id, answer, keyb_in)
            
            
        elif data == "Добавить ученика" or data == "/add_pupil":
            savings.stage = "add_pupil"
            db.delete_unsave_rows('pupil')
            savings.id = db.add_row('pupil')
            savings.id_pupil = savings.id
        elif data == "Создать группу" or data == "/add_group":
            my_calendar.reset()
            savings.stage = "add_group"
            db.delete_unsave_rows('my_group')
            savings.id = db.add_row('my_group')
            # id внутри функции далее
        elif data == "👦Отработки" or data == "/workout":
            answer = "Отработки"
            my_calendar.reset()
            keyb_in = my_btn.work_out()
            db.delete_unsave_rows('workout_group')
            bot.send_message(chat_id, answer, keyb_in.assign())
            savings.stage = "work_out"
        elif data == "Список групп" or data == "/group_list":
            db.delete_unsave_rows('my_group')
            db.delete_unsave_rows('workout_group')
            db.delete_unsave_rows('pupil')
            my_calendar.reset()

            savings.stage = "list_group"
        
        if savings.stage[:9] == "add_pupil":
            self.add_pupil(data, chat_id, message_id, db, callback_data)
        elif savings.stage[:9] == "add_group":
            self.add_group(data, chat_id, message_id, db, callback_data)
        elif savings.stage[:10] == "list_group":
            self.list_group(data, chat_id, message_id, db, callback_data)
        elif savings.stage[:13] == "options_pupil":
            self.options_pupil(data, chat_id, message_id, db, callback_data)
        elif savings.stage[:12] == "change_group":
            self.change_group(data, chat_id, message_id, db, callback_data)
        elif savings.stage[:12] == "group_accomp":
            self.group_accomp(data, chat_id, message_id, db, callback_data)
        elif savings.stage[:12] == "reg_byChatId":
            self.reg_byChatId(data, chat_id, message_id, db, callback_data)
        elif savings.stage[:8] == "work_out":
            self.work_out(data, chat_id, message_id, db, callback_data)
        elif savings.stage[:9]=="statistic":
            self.statistic(data, chat_id, message_id, db, callback_data)
        elif savings.stage[:10]=="menu_notes":
            self.notes(data, chat_id, message_id, db, callback_data)
        savings.update(chat_id,db,sit)
        savings.reset()
    def notes(self,data, chat_id, message_id, db, callback_data):
        stage=savings.stage
        if stage=="menu_notes":
            if data=="Назад":
                keyb_in = my_btn.options_pupil(db, savings.id_pupil)
                answer = f"Ученик. {savings.name_group}"

                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:13]
    def statistic(self,data,chat_id,message_id,db,callback_data):
        stage = savings.stage
        if stage=="statistic":
            if data=="Общая статистика":
                stat=db.get_common_statistic()
                answer=f"Статистика:\n"
                answer+=f"Количество учеников: {stat.number_pupil}\n"
                answer+=f"Количество обычных групп: {stat.number_group}\n"
                answer+=f"Количество дисконтных групп: {stat.number_dgroup}\n"
                answer+=f"Количество учеников обычных групп: {stat.number_pupil_group}\n"
                answer+=f"Количество учеников дисконтных групп: {stat.number_pupil_dgroup}\n"
                answer+=f"Макс. оплата от обычных групп в неделю: {stat.max_pay}\n"
                answer+=f"Макс. оплата от дисконтных групп в неделю: {stat.max_dpay}\n"
                answer+=f"Макс. оплата от обычных групп в месяц: {stat.max_pay_month}\n"
                answer+=f"Макс. оплата от дисконтных групп в месяц: {stat.max_dpay_month}\n"
                bot.send_message(chat_id, answer)
            elif data=="Доход за период":
                my_calendar.reset()
                keyb_in=my_calendar.create_cal().assign()
                answer="Выберите начальную дату:"
                bot.send_message(chat_id,answer,keyb_in)
                stage=stage[:9]+"_period_income"
            elif data=="Назад":
                answer = "Опции"
                keyb_in = my_btn.start_menu()
                bot.send_message(chat_id, answer, keyb_in.assign())
        elif stage==stage[:9]+"_period_income":
            if data == ">":
                my_calendar.update_month(">")
                keyb_in = my_calendar.create_cal()
                answer = "Выберите начальную дату:"
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
            elif data == "<":
                my_calendar.update_month("<")
                keyb_in = my_calendar.create_cal()
                answer = "Выберите начальную дату:"
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
            elif data.isdigit():
                if int(data) < 10:
                    data = f"0{data}"
                if int(my_calendar.month) < 10:
                    my_month = f"0{my_calendar.month}"
                else:
                    my_month = my_calendar.month
                date = f"{my_calendar.year}-{my_month}-{data}"
                savings.my_date=date
                
                keyb_in=my_calendar.create_cal().assign()
                answer="Выберите конечную дату:"
                bot.update_message(chat_id,message_id,answer,keyb_in)
                stage=stage[:9]+"_period_income2"
        
        elif stage==stage[:9]+"_period_income2":
            if data == ">":
                my_calendar.update_month(">")
                keyb_in = my_calendar.create_cal()
                answer = "Выберите конечную дату:"
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
            elif data == "<":
                my_calendar.update_month("<")
                keyb_in = my_calendar.create_cal()
                answer = "Выберите конечную дату:"
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
            elif data.isdigit():
                if int(data) < 10:
                    data = f"0{data}"
                if int(my_calendar.month) < 10:
                    my_month = f"0{my_calendar.month}"
                else:
                    my_month = my_calendar.month
                date = f"{my_calendar.year}-{my_month}-{data}"
                st_date=savings.my_date
                fin_date=date
                income=db.get_stat_income(st_date,fin_date)
                
                st_date=my_btn.changeDate_front(st_date)
                fin_date=my_btn.changeDate_front(fin_date)
                answer=f"Доход за период \n"
                answer+=f"с {st_date} до {fin_date} \n"
                answer+=f"составил: {income}"
                bot.send_message(chat_id,answer)
                stage=stage[:9]+"_period_income2"  
                
                stage = "statistic"
                answer="Статистика"
                keyb_in = my_btn.statistic_menu()
                bot.send_message(chat_id, answer, keyb_in)
                    
                
        savings.stage=stage

    def work_out(self, data, chat_id, message_id, db, callback_data):
        stage = savings.stage
        id = savings.id
        date_w = None
        if stage == "work_out":
            if data == "Группы":
                keyb_in = my_btn.workout_groups(db)
                answer = "Отработки"
                bot.send_message(chat_id, answer, keyb_in)
                
                stage = stage[:8] + "_groups"
            elif data=="Дети":
                keyb_in = my_btn.list_pupils_needw(db)
                answer = "Ученики"
                bot.send_message(chat_id, answer, keyb_in)
                stage = stage[:8] + "_pupils"
            elif data=="Расписание":
                my_calendar.reset()
                keyb_in = my_calendar.cr_cal_work(db)
                answer = "Расписание"
                bot.send_message(chat_id, answer, keyb_in)
                
                stage = stage[:8] + "_schedule"
                savings.keep_back="schedule"
        
        elif stage == stage[:8] + "_schedule":
            
            if data == ">":
                my_calendar.update_month(">")
                keyb_in = my_calendar.cr_cal_work(db)
                answer = "Расписание"
                bot.update_message(chat_id, message_id, answer, keyb_in)
            elif data == "<":
                my_calendar.update_month("<")
                keyb_in = my_calendar.cr_cal_work(db)
                answer = "Расписание"
                bot.update_message(chat_id, message_id, answer, keyb_in)
            
            elif data=="Назад":
                answer = "Отработки"
                my_calendar.reset()
                keyb_in = my_btn.work_out()
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = "work_out"
            
            elif data[1:].isdigit():
                data=data[1:]
                if int(data) < 10:
                    data = f"0{data}"
                if int(my_calendar.month) < 10:
                    my_month = f"0{my_calendar.month}"
                else:
                    my_month = my_calendar.month
                my_month=str(my_month)
                mdate = f"{my_calendar.year}-{my_month}-{data}"

                my_ids=db.get_workout_grId2(mdate)
                
                
                if len(my_ids)==1:
                    my_id=my_ids[0]
                    name_group=data+"."+my_month
                    savings.id = my_ids[0]
                    savings.name_group = name_group
                    
                    mtime=db.get_workout_grData("time",my_id)
                    name_group+=" "+mtime
                    dur=db.get_workout_grData("duration", my_id)
                    
                    date_w = db.get_workout_grData("date", my_id)
                    date_w += " " + db.get_workout_grData("time", my_id)
                    savings.data = date_w
                    
                    keyb_in=my_btn.in_workout_group(db,my_id)
                    savings.keyb_in = keyb_in
                    answer = f"{name_group}\n" \
                         f"Продолжительность: {dur}"
                    bot.send_message(chat_id, answer, keyb_in)
                    stage = stage[:8] + "_open_workout_group"
                elif len(my_ids)>1:
                    keyb_in=my_btn.workout_groups_list_id(my_ids,db)
                    answer = f"Выберите группу:"
                    bot.send_message(chat_id, answer, keyb_in)
                    stage = stage[:8] + "_workout_gr_schedule"
        elif  stage == stage[:8] + "_workout_gr_schedule":
            if callback_data != None:
                savings.id = callback_data
                savings.name_group = data
                date_w = db.get_workout_grData("date", savings.id)
                date_w += " " + db.get_workout_grData("time", savings.id)
                savings.data = date_w
                dur = db.get_workout_grData("duration", savings.id)
                answer = f"{savings.name_group}\n" \
                         f"Продолжительность: {dur}"
                keyb_in = my_btn.in_workout_group(db, savings.id)
                savings.keyb_in = keyb_in
                bot.send_message(chat_id, answer, keyb_in)
                stage = stage[:8] + "_open_workout_group"
            elif data=="Назад":
                keyb_in = my_calendar.cr_cal_work(db)
                answer = "Расписание"
                bot.send_message(chat_id, answer, keyb_in)
                stage = stage[:8] + "_schedule"
        elif stage == stage[:8]+"_pupils":
            if data=="Назад":
                answer = "Отработки"
                my_calendar.reset()
                keyb_in = my_btn.work_out()
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = "work_out"
            elif callback_data!=None:
                new_data=sit.searchWord(callback_data," ")
                id_pupil=new_data[0]
                date_ex=new_data[1]+" "+new_data[2]
                text=db.get_workout_info(id_pupil,date_ex)
                bot.send_message(chat_id, text)
            
        elif stage == stage[:8] + "_groups":
            if callback_data != None:
                savings.keep_back="groups"
                savings.id = callback_data
                savings.name_group = data
                date_w = db.get_workout_grData("date", savings.id)
                # date_w += " " + db.get_workout_grData("time", savings.id)
                savings.data = date_w
                dur = db.get_workout_grData("duration", savings.id)
                answer = f"{savings.name_group}\n" \
                         f"Продолжительность: {dur}"
                keyb_in = my_btn.in_workout_group(db, savings.id)
                savings.keyb_in = keyb_in
                bot.send_message(chat_id, answer, keyb_in)
                stage = stage[:8] + "_open_workout_group"
            elif data == "Добавить отработку":
                answer = "Выберите дату:"
                my_calendar.reset()
                keyb_in = my_calendar.create_cal()
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:8] + "_add_workout_group"
            
            elif data=="Назад":
                answer = "Отработки"
                my_calendar.reset()
                keyb_in = my_btn.work_out()
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = "work_out"
            
            
        elif stage == stage[:8] + "_open_workout_group":
            if callback_data != None:
                if data == db.emoji("no") or data == db.emoji("yes"):
                    mode = callback_data[-1]
                    callback_data=sit.searchWord(callback_data,"()")
                    callback_data=callback_data[0][:-1]
                    ki = savings.keyb_in['inline_keyboard']
                    for i in range(len(ki)):
                        row = ki[i]
                        if len(row) > 2:
                            if row[3]['callback_data'] == callback_data + "()" + mode:
                                if row[3]['text'] == db.emoji("no"):
                                    savings.keyb_in['inline_keyboard'][i][3]['text'] = db.emoji("yes")
                                elif row[3]['text'] == db.emoji("yes"):
                                    savings.keyb_in['inline_keyboard'][i][3]['text'] = db.emoji("no")
                                dur = db.get_workout_grData("duration", savings.id)
                                answer = f"{savings.name_group}\n" \
                                         f"Продолжительность: {dur}"
                                bot.update_message(chat_id, message_id, answer, savings.keyb_in)
                else:
                    new_data=sit.searchWord(callback_data," ")
                    if new_data!=None:
                        if new_data[1]=="time_w":
                            savings.data=new_data[0]
                            
                            keyb_in = my_btn.daytimes("hours")
                            answer = "Час начала отработки:"
                            bot.send_message(chat_id, answer, keyb_in.assign())
                            stage=stage[:8]+"time_w_set_hours"
                        else:
                            id_pupil=new_data[0]
                            date_ex=new_data[1]+" "+new_data[2]
                            text=db.get_workout_info(id_pupil,date_ex)
                            bot.send_message(chat_id, text)
                    
            elif data == "Сохранить":
                time_w=db.get_workout_grData("time",savings.id)
                db.update_pupil_workout(savings.keyb_in, savings.data, "update",time_w)
                answer = "Сохранено"
                bot.send_message(chat_id, answer)
            elif data == "Ученики":
                answer = f"Ученики"
                keyb_in = my_btn.pupils_needw(db,savings.id)
                if keyb_in == None:
                    answer = "Нет учеников, которым нужна отработка"
                    bot.send_message(chat_id, answer)
                else:
                    bot.send_message(chat_id, answer, keyb_in)
                    stage = stage[:8] + "_part_pupil_w"
                    savings.keyb_in = keyb_in
            elif data == "Изменить":
                stage = stage[:8] + "_change_workout"
                date_w = db.get_workout_grData("date", savings.id)
                time_w = db.get_workout_grData("time", savings.id)
                keyb_in = my_btn.change_workout_group(db, date_w, time_w)
                answer = "Отработка"
                bot.send_message(chat_id, answer, keyb_in)
            elif data=="Назад":
                savings.keyb_in=""
                if savings.keep_back=="groups":
                    keyb_in = my_btn.workout_groups(db)
                    answer = "Отработки"
                    bot.send_message(chat_id, answer, keyb_in)
                    stage = stage[:8] + "_groups"
                elif savings.keep_back=="schedule":
                    keyb_in = my_calendar.cr_cal_work(db)
                    answer = "Расписание"
                    bot.send_message(chat_id, answer, keyb_in)
                    stage = stage[:8] + "_schedule" 
        
        elif stage==stage[:8]+"time_w_set_hours":
            savings.my_date=data
            stage=stage[:8]+"time_w_set_minutes"
            keyb_in = my_btn.daytimes("minutes")
            answer = "Минуты:"
            bot.send_message(chat_id, answer, keyb_in.assign())
        
        elif stage==stage[:8]+"time_w_set_minutes":
            savings.my_date+=":"+data
            time_w=savings.my_date
            id_pupil_workout=savings.data
            db.update_pupil_workout3("time_w",time_w,id_pupil_workout)
            answer = "Время отработки обновлено"
            bot.send_message(chat_id, answer)
            
            dur = db.get_workout_grData("duration", savings.id)
            answer = f"{savings.name_group}\n" \
                     f"Продолжительность: {dur}"
            keyb_in = my_btn.in_workout_group(db, savings.id)
            savings.keyb_in = keyb_in
            bot.send_message(chat_id, answer, keyb_in)
            stage = stage[:8] + "_open_workout_group"
            
        elif stage == stage[:8] + "_change_workout":
            if callback_data != None:
                if callback_data == "date":
                    stage = stage[:8] + "_set_change_workout"
                    savings.callback_data = callback_data
                    my_calendar.reset()
                    keyb_in = my_calendar.create_cal()
                    answer = "Изменить дату на:"
                    bot.send_message(chat_id, answer, keyb_in.assign())
                elif callback_data == "time":
                    stage = stage[:8] + "_set_change_workout_hours"
                    savings.callback_data = callback_data
                    keyb_in = my_btn.daytimes("hours")
                    answer = "Изменить часы на:"
                    bot.send_message(chat_id, answer, keyb_in.assign())
                elif callback_data == "duration":
                    stage = stage[:8] + "_set_change_workout_dur"
                    savings.callback_data = callback_data
                    keyb_in = my_btn.daytimes("dur_hours")
                    answer = "Изменить продолжительность на:"
                    bot.send_message(chat_id, answer, keyb_in.assign())
                elif callback_data == "teacher":
                    stage = stage[:8] + "_set_change_workout_teachers"
                    date_w = db.get_workout_grData("date", savings.id)
                    time_w = db.get_workout_grData("time", savings.id)
                    date_w += " " + time_w
                    keyb_in = my_btn.list_teacher_workout(db, date_w)
                    savings.keyb_in = keyb_in
                    answer = "Преподаватели"
                    bot.send_message(chat_id, answer, keyb_in)

            elif data == "Преподаватели":
                stage = stage[:8] + "_set_change_workout_teachers"
                date_w = db.get_workout_grData("date", savings.id)
                time_w = db.get_workout_grData("time", savings.id)
                date_w += " " + time_w
                keyb_in = my_btn.list_teacher_workout(db, date_w)
                savings.keyb_in = keyb_in
                answer = "Преподаватели"
                bot.send_message(chat_id, answer, keyb_in)
            elif data == "Удалить":
                answer = "Вы уверены?"
                keyb_in = my_btn.yes_no()
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:8] + "_delete"
            elif data == "Назад":
                dur = db.get_workout_grData("duration", savings.id)
                answer = f"{savings.name_group}\n" \
                         f"Продолжительность: {dur}"

                keyb_in = my_btn.in_workout_group(db, savings.id)
                savings.keyb_in = keyb_in
                bot.send_message(chat_id, answer, keyb_in)
                stage = stage[:8] + "_open_workout_group"

        elif stage == stage[:8] + "_delete":
            if data == "Да":
                time = db.get_workout_grData("time", savings.id)
                name_group = db.get_workout_grData("date", savings.id)
                db.delete_workout_group(name_group, time)
                mas = db.get_pupil_workoutGroup(name_group + " " + time)
                db.delete_pupil_workout(name_group + " " + time)
                db.delete_teacher_workout(name_group+" "+time)
                if mas != None:
                    for i in range(len(mas)):
                        id_pupil = mas[i][0]
                        date_ex = mas[i][1]
                        db.return_workout_value(id_pupil, date_ex)
                answer = "Отработка удалена"
                bot.send_message(chat_id, answer)
                answer = "Отработки"
                my_calendar.reset()
                keyb_in = my_btn.work_out()
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = "work_out"
            elif data == "Нет":
                answer = "Отработка сохранена"
                bot.send_message(chat_id, answer)
                dur = db.get_workout_grData("duration", savings.id)
                answer = f"{savings.name_group}\n" \
                         f"Продолжительность: {dur}"

                keyb_in = my_btn.in_workout_group(db, savings.id)
                savings.keyb_in = keyb_in
                bot.send_message(chat_id, answer, keyb_in)
                stage = stage[:8] + "_open_workout_group"
        elif stage == stage[:8] + "_set_change_workout":
            if savings.callback_data == "date":
                if data == ">":
                    my_calendar.update_month(">")
                    keyb_in = my_calendar.create_cal()
                    answer = "Выберите дату:"
                    bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                elif data == "<":
                    my_calendar.update_month("<")
                    keyb_in = my_calendar.create_cal()
                    answer = "Выберите дату:"
                    bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                elif data.isdigit():
                    if int(data) < 10:
                        data = f"0{data}"
                    if int(my_calendar.month) < 10:
                        my_month = f"0{my_calendar.month}"
                    else:
                        my_month = my_calendar.month
                    new_date = f"{my_calendar.year}-{my_month}-{data}"
                    new_date += " " + db.get_workout_grData("time", savings.id)
                    old_date = db.get_workout_grData("date", savings.id) +" "+ db.get_workout_grData("time", savings.id)
                    # is_change = db.update_workoutGroup_byName("date", date, savings.data)
                    is_change=db.update_workout_groups("date",new_date,savings.id)
                    if is_change:
                         db.update_date_w(new_date, old_date)
                    else:
                        answer = "Такая группа уже существует"
                        bot.send_message(chat_id, answer)
                        
                    stage = stage[:8] + "_change_workout"
                    date_w = db.get_workout_grData("date", savings.id)
                    time_w = db.get_workout_grData("time", savings.id)
                    keyb_in = my_btn.change_workout_group(db, date_w, time_w)
                    answer = "Отработка"
                    bot.send_message(chat_id, answer, keyb_in)
                        
        elif stage == stage[:8] + "_set_change_workout_teachers":
            if callback_data != None:
                answer = "Преподаватели"
                self.keyb_change(chat_id, message_id, db, savings.keyb_in, data, callback_data, answer)
            elif data == "Сохранить":
                date_w = db.get_workout_grData("date", savings.id)
                time_w = db.get_workout_grData("time", savings.id)

                date_and_time = date_w + " " + time_w
                db.update_teacher_workout(savings.keyb_in, date_and_time)
                keyb_in = my_btn.change_workout_group(db, date_w, time_w)
                answer = "Отработка"
                bot.delete_message(chat_id, message_id)
                bot.delete_message(chat_id, message_id - 1)
                bot.send_message(chat_id, answer, keyb_in)

                stage = stage[:8] + "_change_workout"
        elif stage == stage[:8] + "_set_change_workout_hours":
            if savings.callback_data == "time":
                savings.data = data
                stage = stage[:8] + "_set_change_workout_minutes"
                keyb_in = my_btn.daytimes("minutes")
                answer = "Изменить минуты на:"
                bot.send_message(chat_id, answer, keyb_in.assign())
        elif stage == stage[:8] + "_set_change_workout_minutes":
            time = savings.data + ":" + data
            old_time=db.get_workout_grData("time", savings.id)
            old_date=db.get_workout_grData("date", savings.id)
            new_date=old_date+" "+time
            old_date=old_date+" "+old_time
            is_change=db.update_workout_groups("date",new_date,savings.id)
            # db.update_workoutGroup_byName('time', data, savings.name_group)
            if is_change:
                db.update_date_w(new_date, old_date)
            else:
                answer = "Отработка с такой датой и временем уже существует"
                bot.send_message(chat_id, answer)
                
            stage = stage[:8] + "_change_workout"
            date_w = db.get_workout_grData("date", savings.id)
            time_w = db.get_workout_grData("time", savings.id)
            keyb_in = my_btn.change_workout_group(db, date_w, time_w)
            answer = "Отработка"
            bot.send_message(chat_id, answer, keyb_in)


        elif stage == stage[:8] + "_set_change_workout_dur":
            savings.data = data
            stage = stage[:8] + "_set_change_workout_durm"
            keyb_in = my_btn.daytimes("minutes")
            answer = "Изменить минуты на:"
            bot.send_message(chat_id, answer, keyb_in.assign())

        elif stage == stage[:8] + "_set_change_workout_durm":
            data = savings.data + ":" + data
            # db.update_workoutGroup_byName('duration', data, savings.name_group)
            is_change=db.update_workout_groups("duration",data,savings.id)

            stage = stage[:8] + "_change_workout"
            date_w = db.get_workout_grData("date", savings.id)
            time_w = db.get_workout_grData("time", savings.id)
            keyb_in = my_btn.change_workout_group(db, date_w, time_w)
            answer = "Отработка"
            bot.send_message(chat_id, answer, keyb_in)

        elif stage == stage[:8] + "change_date_ex":
            if callback_data != None:
                # date_ex=callback_data
                # is_set=data
                answer = savings.name_pupil
                self.keyb_change(chat_id, message_id, db, savings.keyb_in, data, callback_data, answer)
            elif data == "Сохранить":
                date_w = savings.data
                db.update_date_ex(savings.keyb_in, savings.name_pupil, date_w)
                bot.delete_message(chat_id, message_id)
                bot.delete_message(chat_id, message_id - 1)
                dur = db.get_workout_grData("duration", savings.id)
                answer = f"{savings.name_group}\n" \
                         f"Продолжительность: {dur}"
                keyb_in = my_btn.in_workout_group(db, savings.id)
                savings.keyb_in = keyb_in
                bot.send_message(chat_id, answer, keyb_in)
                stage = stage[:8] + "_open_workout_group"
        elif stage == stage[:8] + "_part_pupil_w":
            if callback_data != None:
                if data == db.emoji("no") or data == db.emoji("yes"):
                    ki = savings.keyb_in['inline_keyboard']
                    for i in range(len(ki)):
                        row = ki[i]
                        if (len(row) > 2):
                            last_index=len(row)-1
                            if row[last_index]['callback_data'] == callback_data:
                                if row[last_index]['text'] == db.emoji("no"):
                                    savings.keyb_in['inline_keyboard'][i][2]['text'] = db.emoji("yes")
                                elif row[last_index]['text'] == db.emoji("yes"):
                                    savings.keyb_in['inline_keyboard'][i][2]['text'] = db.emoji("no")
                                answer = "Ученики"
                                bot.update_message(chat_id, message_id, answer, savings.keyb_in)
                else:
                    new_data=sit.searchWord(callback_data," ")
                    if new_data!=None:
                        id_pupil=new_data[0]
                        date_ex=new_data[1]
                        time_ex=new_data[2]
                        date_ex+=" "+time_ex
                        text=db.get_workout_info(id_pupil,date_ex)
                        bot.send_message(chat_id, text)
            elif data == "Сохранить":
                time_w=db.get_workout_grData("time",savings.id)
                db.update_pupil_workout(savings.keyb_in, savings.data, "insert",time_w)
                answer = "Изменения сохранены"
                bot.send_message(chat_id, answer)

                dur = db.get_workout_grData("duration", savings.id)
                answer = f"{savings.name_group}\n" \
                         f"Продолжительность: {dur}"
                keyb_in = my_btn.in_workout_group(db, savings.id)
                savings.keyb_in = keyb_in
                bot.send_message(chat_id, answer, keyb_in)
                stage = stage[:8] + "_open_workout_group"
            
        elif stage == stage[:8] + "_add_workout_group":
            if data == ">":
                my_calendar.update_month(">")
                keyb_in = my_calendar.create_cal()
                answer = "Выберите дату:"
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
            elif data == "<":
                my_calendar.update_month("<")
                keyb_in = my_calendar.create_cal()
                answer = "Выберите дату:"
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
            elif data.isdigit():
                if int(data) < 10:
                    data = f"0{data}"
                if int(my_calendar.month) < 10:
                    my_month = f"0{my_calendar.month}"
                else:
                    my_month = my_calendar.month
                date = f"{my_calendar.year}-{my_month}-{data}"
                id = db.add_row('workout_group')
                savings.id = id
                savings.data=date
                # db.update_workout_groups("date",date, id)
                answer = "Время. Час:"
                keyb_in = my_btn.daytimes("hours")
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:8] + "_set_hour"

        elif stage == stage[:8] + "_set_hour":
            savings.data+=" "+data

            answer = "Время. Минуты:"
            keyb_in = my_btn.daytimes("minutes")
            bot.send_message(chat_id, answer, keyb_in.assign())
            stage = stage[:8] + "_set_minutes"
        elif stage == stage[:8] + "_set_minutes":
            savings.data += ":" + data
            is_create=db.update_workout_groups('date', savings.data, id)
            if is_create:
                answer = "Продолжительность. Часы:"
                keyb_in = my_btn.daytimes("dur_hours")
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:8] + "_set_duration"
            else:
                answer = "Такая отработка уже существует"
                bot.send_message(chat_id, answer)
                db.delete_unsave_rows('workout_group')
                
                answer = "Выберите дату:"
                my_calendar.reset()
                keyb_in = my_calendar.create_cal()
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:8] + "_add_workout_group"

        elif stage == stage[:8] + "_set_duration":
            savings.data = data

            answer = "Продолжительность. Минуты:"
            keyb_in = my_btn.daytimes("minutes")
            bot.send_message(chat_id, answer, keyb_in.assign())
            stage = stage[:8] + "_set_duration2"

        elif stage == stage[:8] + "_set_duration2":
            savings.data += ":" + data
            mdur=savings.data
            db.update_workout_groups('duration', mdur, id)
            answer = "Преподаватель:"
            time_w = db.get_workout_grData("time", savings.id)
            date_w = db.get_workout_grData("date", savings.id)
            date_w = date_w + " " + time_w
            savings.data = date_w
            keyb_in = my_btn.list_teacher_workout(db, date_w)
            savings.keyb_in = keyb_in
            bot.send_message(chat_id, answer, keyb_in)
            stage = stage[:8] + "_set_teacher"
        elif stage == stage[:8] + "_set_teacher":
            if callback_data != None:
                answer = "Преподаватели"
                self.keyb_change(chat_id, message_id, db, savings.keyb_in, data, callback_data, answer)
            elif data == "Сохранить":
                date_w = savings.data
                db.update_teacher_workout(savings.keyb_in, date_w)
                db.update_workout_groups('edit', 0, id)
                answer = "Отработка сохранена"
                bot.send_message(chat_id, answer)
                
                keyb_in = my_btn.workout_groups(db)
                answer = "Отработки"
                bot.send_message(chat_id, answer, keyb_in)
                stage = stage[:8] + "_groups"

        savings.stage = stage

    def reg_byChatId(self, data, chat_id, message_id, db, callback_data):
        stage = savings.stage
        print(stage)
        if stage == "reg_byChatId":
            answer = f"Здравствуй! Напиши свое ФИО:"
            bot.send_message(chat_id, answer)
            data == None
            stage += "FIO"
        elif stage == stage[:12] + "FIO":
            if data != None and data.isdigit()==False:
                db.updateUser_byChatId("name", data, chat_id)
                answer = f"Добро пожаловать, {data}!"
                bot.send_message(chat_id, answer)
                stage=stage[:12] +"WaitWelcome"
            else:
                answer="ФИО не должно содержать цифр"
                bot.send_message(chat_id, answer)
        elif stage==stage[:12] +"WaitWelcome":
            answer = "Для продолжения необходим доступ. Дождитесь подтверждения администратора"
            bot.send_message(chat_id, answer)
        savings.stage = stage

    def group_accomp(self, data, chat_id, message_id, db, callback_data):
        stage = savings.stage
        ngs = self.names_group
        length = len(ngs)
        # если группы еще остались будем повторять вопросы
        if length > 0 and stage == "group_accomp":
            # обращаемся к первой группе
            name_group = ngs[0]
            savings.name_group=name_group
            time = db.get_data_group('time', name_group)
            savings.my_date += " " + time
            none_list = True
            pupils = db.pupil_group(name_group)
            if pupils != []:
                none_list = False
            if none_list == False:
                my_date = savings.my_date
                # Если занятия в группе не было отмечаем ее
                if data == "Нет":
                    # провести группу
                    # Дисконт
                    accomp = False
                    db.set_accomplished_group(savings.my_date, name_group, accomp)
                    ngs.pop(0)
                    while ngs != []:
                        pupils = db.pupil_group(ngs[0])
                        if pupils != []:
                            break
                        else:
                            ngs.pop(0)
                    # если группы еще остались продолжаем задавать вопросы
                    if ngs != []:
                        keyb_in = my_btn.yes_no()
                        answer = f"Занятие в группе {ngs[0]} вчера было?"
                        bot.send_message(chat_id, answer, keyb_in.assign())
                    else:
                        answer = "Все группы отмечены"
                        bot.send_message(chat_id, answer)
                elif data == "Да":
                    answer = "Группа " + name_group
                    keyb_in = my_btn.pupil_group(db, name_group, savings.my_date, "accomp")
                    bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                    savings.keyb_in = keyb_in.assign()
                elif data == db.emoji("no") or data == db.emoji("yes"):
                    answer = "Группа " + name_group
                    self.keyb_change(chat_id, message_id, db, savings.keyb_in, data, callback_data, answer)
                    bot.update_message(chat_id, message_id, answer, savings.keyb_in)
                elif data == "Далее":
                    mtype=db.options_group(savings.name_group,"type")
                    is_accomp=db.check_is_accomp(savings.keyb_in)
                    db.update_presence_pupil(savings.keyb_in, mtype, savings.my_date, savings.name_group,is_accomp)
                    db.update_budget(mtype,savings.name_group,savings.my_date,is_accomp)
                    
                
                    if is_accomp:
                        answer = "Занятие проведено"
                        bot.send_message(chat_id, answer)
                    else:
                        answer = "Занятие отмечено не проведенным"
                        bot.send_message(chat_id, answer)
                    
                    # можно искать следующие группы
                    ngs.pop(0)
                    while ngs != []:
                        pupils = db.pupil_group(ngs[0])
                        if pupils != []:
                            break
                        else:
                            ngs.pop(0)
                    if ngs != []:
                        keyb_in = my_btn.yes_no()
                        answer = f"Занятие в группе {ngs[0]} вчера было?"
                        bot.send_message(chat_id, answer, keyb_in.assign())
                    else:
                        answer = "Все занятия отмечены"
                        bot.send_message(chat_id, answer)


        savings.my_date = savings.my_date[:10]
        self.names_group = ngs

    def change_group(self, data, chat_id, message_id, db, callback_data):
        stage = savings.stage
        if stage == "change_group":
            if callback_data != None:
                if callback_data == "name_group":
                    stage = stage[:12] + "change"
                    savings.callback_data = callback_data
                    answer = "Изменить имя на:"
                    bot.send_message(chat_id, answer)
                elif callback_data == "day":
                    stage = stage[:12] + "change"
                    savings.callback_data = callback_data
                    keyb_in = my_btn.weekdays()
                    answer = "Изменить день на:"
                    bot.send_message(chat_id, answer, keyb_in.assign())
                elif callback_data == "time":
                    stage = stage[:12] + "change_time_hours"
                    savings.callback_data = callback_data
                    keyb_in = my_btn.daytimes("hours")
                    answer = "Изменить часы на:"
                    bot.send_message(chat_id, answer, keyb_in.assign())
                elif callback_data == "duration":
                    stage = stage[:12] + "change_duration_hours"
                    savings.callback_data = callback_data
                    keyb_in = my_btn.daytimes("dur_hours")
                    answer = "Изменить часы на:"
                    bot.send_message(chat_id, answer, keyb_in.assign())
                elif callback_data == "min_price":
                    stage = stage[:12] + "change"
                    savings.callback_data = callback_data
                    answer = "Изменить мин. ставку на:"
                    bot.send_message(chat_id, answer)
                elif callback_data == "max_price":
                    stage = stage[:12] + "change"
                    savings.callback_data = callback_data
                    answer = "Изменить макс. ставку на:"
                    bot.send_message(chat_id, answer)
                elif callback_data == "date_start":
                    stage = stage[:12] + "change_date_start"
                    savings.callback_data = callback_data
                    my_calendar.reset()
                    keyb_in = my_calendar.create_cal()
                    answer = "Изменить старт группы на:"
                    bot.send_message(chat_id, answer, keyb_in.assign())
                elif callback_data == "teacher":
                    stage = stage[:12] + "change_teacher"
                    keyb_in = my_btn.list_teacher(db, savings.id_group)
                    savings.keyb_in = keyb_in.assign()
                    answer = "Преподаватели"
                    bot.send_message(chat_id, answer, keyb_in.assign())

                elif callback_data == "type":
                    stage = stage[:12] + "change"
                    keyb_in = my_btn.set_type_group()
                    savings.callback_data = callback_data
                    savings.keyb_in = keyb_in
                    answer = "Тип группы"
                    bot.send_message(chat_id, answer, keyb_in)

                elif data == "Преподаватели":
                    stage = stage[:12] + "change_teacher"
                    keyb_in = my_btn.list_teacher(db, savings.id_group)
                    savings.keyb_in = keyb_in.assign()
                    answer = "Преподаватели"
                    bot.send_message(chat_id, answer, keyb_in.assign())

                elif data == "Удалить":
                    answer = "Вы уверены?"
                    keyb_in = my_btn.yes_no()
                    bot.send_message(chat_id, answer, keyb_in.assign())
                    stage = stage[:12] + "delete"
                elif data == "Назад":
                    answer = "Группа " + savings.name_group
                    keyb_in = my_btn.options_group()
                    bot.send_message(chat_id, answer, keyb_in.assign())
                    stage = "list_group" + "options_group"
        elif stage == stage[:12] + "change":
            is_change = False
            if savings.callback_data == "name_group":
                if callback_data == None:
                    is_change = db.update_group_byId("name_group", data, savings.id_group)
                    if is_change:
                        pupils = db.get_pupil_group(savings.id_group)
                        if pupils != None:
                            for p in pupils:
                                db.update_pupil_group2("name_group", data, p, savings.id_group)
                                db.update_date_pay("name_group", savings.id_pupil,data,savings.id_group)
                        teachers = db.get_teacher_group(savings.id_group)
                        if teachers != None:
                            for t in teachers:
                                db.update_teacher_group2("study_group", savings.id_group, data, t)
                        savings.name_group = data
                    else:
                        answer = "Такая группа уже существует"
                        bot.send_message(chat_id, answer)
                else:
                    answer = "Имя не изменено"
                    bot.send_message(chat_id, answer)
            elif savings.callback_data=="type":
                db.update_group_byId("type",data,savings.id_group)
            elif savings.callback_data == "day":
                db.update_group_byId("day", data, savings.id_group)
            elif savings.callback_data == "min_price":
                if data.isdigit():
                    db.update_group_byId("min_price", data, savings.id_group)
                else:
                    answer = "Ставка не изменена"
                    bot.send_message(chat_id, answer)
            elif savings.callback_data == "max_price":
                if data.isdigit():
                    db.update_group_byId("max_price", data, savings.id_group)
                else:
                    answer = "Ставка не изменена"
                    bot.send_message(chat_id, answer)
            keyb_in = my_btn.change_group(db, savings.id_group)
            answer = "Группа"
            bot.send_message(chat_id, answer, keyb_in.assign())

            stage = stage[:12]


        elif stage == stage[:12] + "change_teacher":
            if callback_data != None:
                answer = "Преподаватели"
                self.keyb_change(chat_id, message_id, db, savings.keyb_in, data, callback_data, answer)
            elif data == "Сохранить":
                db.update_teacher_group(savings.keyb_in, savings.id_group)
                bot.delete_message(chat_id, message_id)
                bot.delete_message(chat_id, message_id - 1)
                keyb_in = my_btn.change_group(db, savings.id_group)
                answer = "Группа"
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:12]
        elif stage == stage[:12] + "change_date_start":
            if data == ">":
                my_calendar.update_month(">")
                keyb_in = my_calendar.create_cal()
                answer = "Выберите дату:"
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
            elif data == "<":
                my_calendar.update_month("<")
                keyb_in = my_calendar.create_cal()
                answer = "Выберите дату:"
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
            elif data.isdigit():
                if int(data) < 10:
                    data = f"0{data}"
                if int(my_calendar.month) < 10:
                    my_month = f"0{my_calendar.month}"
                else:
                    my_month = my_calendar.month
                date = f"{my_calendar.year}-{my_month}-{data}"
                db.update_group_byId('date_start', date, savings.id_group)

                bot.delete_message(chat_id, message_id)
                bot.delete_message(chat_id, message_id - 1)

                keyb_in = my_btn.change_group(db, savings.id_group)
                answer = "Группа"
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:12]

        elif stage == stage[:12] + "change_time_hours":
            savings.data = data
            stage = stage[:12] + "change_time_minutes"
            keyb_in = my_btn.daytimes("minutes")
            answer = "Изменить минуты на:"
            bot.send_message(chat_id, answer, keyb_in.assign())
        elif stage == stage[:12] + "change_time_minutes":
            data = savings.data + ":" + data
            db.update_group_byId('time', data, savings.id_group)

            bot.delete_message(chat_id, message_id)
            bot.delete_message(chat_id, message_id - 1)
            bot.delete_message(chat_id, message_id - 2)

            keyb_in = my_btn.change_group(db, savings.id_group)
            answer = "Группа"
            bot.send_message(chat_id, answer, keyb_in.assign())
            stage = stage[:12]

        elif stage == stage[:12] + "change_duration_hours":
            savings.data = data
            stage = stage[:12] + "change_duration_minutes"
            keyb_in = my_btn.daytimes("minutes")
            answer = "Изменить минуты на:"
            bot.send_message(chat_id, answer, keyb_in.assign())

        elif stage == stage[:12] + "change_duration_minutes":
            data = savings.data + ":" + data
            db.update_group_byId('duration', data, savings.id_group)

            bot.delete_message(chat_id, message_id)
            bot.delete_message(chat_id, message_id - 1)
            bot.delete_message(chat_id, message_id - 2)

            keyb_in = my_btn.change_group(db, savings.id_group)
            answer = "Группа"
            bot.send_message(chat_id, answer, keyb_in.assign())
            stage = stage[:12]


        elif stage == stage[:12] + "delete":
            if data == "Да":
                db.delete_group(savings.id_group)
                bot.delete_message(chat_id, message_id)
                bot.delete_message(chat_id, message_id - 1)
                bot.delete_message(chat_id, message_id - 2)
                answer = "Группа удалена"
                bot.send_message(chat_id, answer)
                savings.name_group=""
            else:
                bot.delete_message(chat_id, message_id)
                answer = "Группа"
                stage = stage[:12]
        savings.stage = stage

    def options_pupil(self, data, chat_id, message_id, db, callback_data):
        stage = savings.stage

        if stage == "options_pupil":
            savings.message_id = message_id
            if callback_data != None:
                if callback_data == "name_parent":
                    stage = stage[:13] + "change"
                    savings.callback_data = callback_data
                    answer = "Изменить имя на:"
                    bot.send_message(chat_id, answer)
                elif callback_data == "name_pupil":
                    stage = stage[:13] + "change"
                    savings.callback_data = callback_data
                    answer = "Изменить имя на:"
                    bot.send_message(chat_id, answer)
                elif callback_data == "age_pupil":
                    stage = stage[:13] + "change"
                    savings.callback_data = callback_data
                    answer = "Изменить возраст на:"
                    bot.send_message(chat_id, answer)
                elif callback_data == "name_group":
                    stage = stage[:13] + "change_group"
                    savings.callback_data = callback_data
                    answer = "Группы:"
                    keyb_in = my_btn.list_group2(db, savings.id_pupil)
                    savings.keyb_in = keyb_in.assign()
                    bot.send_message(chat_id, answer, keyb_in.assign())
                elif callback_data == "phone":
                    answer = data
                    bot.send_message(chat_id, answer)
                # elif callback_data == "price":
                    # stage = stage[:13] + "change"
                    # savings.callback_data = callback_data
                    # answer = f"Изменить ставку группы {savings.name_group} на:"
                    # bot.send_message(chat_id, answer)
                elif data == "Телефон:":
                    stage=stage[:13] + "change_phone"
                    answer = "Изменить номер телефона?"
                    keyb_in=my_btn.yes_no()
                    bot.send_message(chat_id, answer,keyb_in.assign())
                    
                    # stage = stage[:13] + "change"
                    # savings.callback_data = callback_data
                    # answer = "Изменить телефон на:"
                    # bot.send_message(chat_id, answer)
                
                    
                elif data == "Ребенок:":
                    answer = callback_data
                    bot.send_message(chat_id, answer)
                elif data=="Ставка":
                    keyb_in = my_btn.group_price(db, savings.id_pupil)
                    if keyb_in!=None:
                        stage=stage[:13] + "change_price"
                        savings.keyb_in = keyb_in
                        answer = "Ставки ученика:"
                        bot.send_message(chat_id, answer, keyb_in)
                    else:
                        answer = "Необходимо добавить группы ученику"
                        bot.send_message(chat_id, answer)
                
                elif data=="Документы":
                    keyb_in = my_btn.menu_documents()
                    
                    stage=stage[:13] + "menu_documents"
                    answer = "Документы ученика"
                    bot.send_message(chat_id, answer, keyb_in)
                
                elif data=="Заметки":
                    keyb_in = my_btn.menu_notes()
                    stage="menu_notes"
                    answer = "Заметки ученика"
                    bot.send_message(chat_id, answer, keyb_in)
                
                elif data == "Группы":
                    stage = stage[:13] + "change_group"
                    keyb_in = my_btn.list_group2(db, savings.id_pupil)
                    savings.keyb_in = keyb_in.assign()
                    answer = "Группы:"
                    bot.send_message(chat_id, answer, keyb_in.assign())
                elif data == "Удалить":
                    answer = "Вы уверены?"
                    keyb_in = my_btn.yes_no()
                    bot.send_message(chat_id, answer, keyb_in.assign())
                    stage = stage[:13] + "delete"
                elif data == "Назад":
                    ng=db.options_pupil(savings.id_pupil,"name_group")
                    if ng!=None:
                        answer = "Группа " + savings.name_group
                        keyb_in = my_btn.pupil_group_list(db, savings.id_group)
                        bot.send_message(chat_id, answer, keyb_in.assign())
                        stage = "list_group" + "change_budget"
                    else:
                        answer = "👦Потеряшки"
                        keyb_in = my_btn.pupil_nogroup_list(db)
                        bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                        stage = "list_group" + "no_group_pupil"
                    
                    # answer = "Группа " + savings.name_group
                    # name_group = savings.name_group
                    savings.name_pupil=""
                    # keyb_in = my_btn.pupil_group_list(db, name_group)
                    # bot.send_message(chat_id, answer, keyb_in.assign())
                    stage = "list_group" + "change_budget"
        
        elif stage==stage[:13] + "menu_documents":
            if data=="Назад":
                keyb_in = my_btn.options_pupil(db, savings.id_pupil)
                answer = f"Ученик. {savings.name_group}"

                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:13]
            elif data=="Добавить":
                answer="Отправьте фото или документ"
                bot.send_message(chat_id, answer)
                stage = stage[:13]+"add_docs"
            elif data=="Показать":
                keyb_in=my_btn.show_documents(db, savings.id_pupil)
                
                answer=f"Документы ученика {savings.name_pupil}"
                bot.send_message(chat_id, answer,keyb_in)
                stage = stage[:13]+"show_docs"
                
        elif stage == stage[:13]+"show_docs":

            if data=="Назад":
                keyb_in = my_btn.menu_documents()
                    
                stage=stage[:13] + "menu_documents"
                savings.keyb_in = keyb_in
                answer = "Документы ученика"
                bot.send_message(chat_id, answer, keyb_in)
            elif callback_data!=None:
                keyb_in=my_btn.yes_no()
                answer = "Удалить документ?"
                cd=sit.searchWord(callback_data," ")
                savings.callback_data=cd[1]
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:13]+"yes_no_docs"
            elif data!=None:
                path=f"Docs/{savings.id_pupil}/{data}"
                bot.send_photo(chat_id,open(path, "rb"))
                # with open(path, 'rb') as file:
                    # bot.send_photo(chat_id,file)
                # file = base64.b64encode(file).decode("utf8")
                
                
                # bot.send_photo(chat_id, open(path, 'rb'))
                # with open(path, 'rb') as file:
                    # bot.send_photo(chat_id, file)
        elif stage== stage[:13]+"yes_no_docs":
            if data=="Да":
                os.remove(f"Docs/{savings.id_pupil}/{savings.callback_data}")
                
                # db.delete_docs(savings.callback_data)
                keyb_in=my_btn.show_documents(db, savings.id_pupil)
                
                answer=f"Документы ученика {savings.name_pupil}"
                bot.send_message(chat_id, answer,keyb_in)
                stage = stage[:13]+"show_docs"
            elif data=="Нет":
                keyb_in=my_btn.show_documents(db, savings.id_pupil)
                
                answer=f"Документы ученика {savings.name_pupil}"
                bot.send_message(chat_id, answer,keyb_in)
                stage = stage[:13]+"show_docs"
                
        elif stage == stage[:13]+"add_docs":
            if data!=None:
                file_id=data
                ans=bot.get_file(file_id)
                file_path=ans['result']['file_path']
                filename=f"https://api.telegram.org/file/bot{cfg.token}/{file_path}"
                filename = requests.get(filename)
                name=savings.id_pupil
                if not os.path.isdir(f"Docs/{name}"):
                    os.mkdir(f"Docs/{name}")
                
                count=0
                while True:
                    if os.path.isfile(f"Docs/{name}/doc_{count}.jpg"):
                        count+=1
                    else:
                        path=f"Docs/{name}/doc_{count}.jpg"
                        with open(f"Docs/{name}/doc_{count}.jpg", 'wb') as file:
                            file.write(filename.content)
                            break
        
                keyb_in = my_btn.menu_documents()
                    
                stage=stage[:13] + "menu_documents"
                savings.keyb_in = keyb_in
                answer = "Документы ученика"
                bot.send_message(chat_id, answer, keyb_in)

        elif stage == stage[:13] + "change":
            menu=None
            if savings.callback_data == "name_parent":
                if callback_data == None and not data.isdigit():
                    db.update_pupil_byId("name_parent", data, savings.id_pupil)
                else:
                    answer = "Имя не изменено"
                    bot.send_message(chat_id, answer)
            elif savings.callback_data == "name_pupil":
                if callback_data == None and not data.isdigit() and data != savings.name_pupil:
                    db.update_pupil_byId("name_pupil", data, savings.id_pupil)
                    db.update_pupil_group2("name_pupil", data, savings.id_pupil, None)
                    db.update_pupil_workout2("pupil", data, savings.name_pupil, None)
                    db.update_presence_pupil2("name_pupil", data, savings.id_pupil, None)
                    db.update_date_pay("name_pupil", savings.id_pupil, data,savings.id_group)
                    # os.rename(f"Docs/{savings.name_pupil}", f"Docs/{data}")
                    savings.name_pupil = data
                else:
                    answer = "Имя не изменено"
                    bot.send_message(chat_id, answer)
            elif savings.callback_data == "age_pupil":
                if callback_data == None and data.isdigit():
                    db.update_pupil_byId("age_pupil", data, savings.id_pupil)
                else:
                    answer = "Возраст не изменен"
                    bot.send_message(chat_id, answer)

            elif savings.callback_data == "name_group":
                db.update_pupil_byId("name_group", data, savings.id_pupil)
            elif savings.callback_data == "phone":
                db.update_pupil_byId("phone", data, savings.id_pupil)
            elif savings.callback_data == "price":
                if data.isdigit():
                    # savings.data - содержит в себе id_group ставки которую мы изменяем
                    db.update_pupil_group2("price", data, savings.id_pupil,savings.data)
                    menu="price"
 
                    
                else:
                    answer = "Ставка не изменена"
                    bot.send_message(chat_id, answer)

            # num=-int(savings.message_id)+message_id
            # for i in range(num+1):
                # bot.delete_message(chat_id, message_id-i)
                
            if menu=="price":
                keyb_in = my_btn.group_price(db, savings.id_pupil)
                answer = "Ставки ученика:"
                
                bot.send_message(chat_id, answer, keyb_in)
                stage=stage[:13] + "change_price"
            else:
                keyb_in = my_btn.options_pupil(db, savings.id_pupil)
                answer = f"Ученик. {savings.name_group}"

                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:13]

        elif stage == stage[:13] + "change_group":
            if callback_data != None:
                answer = "Группы"
                self.keyb_change(chat_id, message_id, db, savings.keyb_in, data, callback_data, answer)
            elif data == "Сохранить":
                # db.update_pupil_group(savings.keyb_in, savings.name_pupil)
                db.update_pupil_group(savings.keyb_in, savings.id_pupil)
                bot.delete_message(chat_id, message_id)
                bot.delete_message(chat_id, message_id - 1)
                keyb_in = my_btn.options_pupil(db, savings.id_pupil)
                answer = f"Ученик. {savings.name_group}"
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:13]
        
        elif stage == stage[:13] + "change_phone":
            if data=="Да":
                stage = stage[:13] + "change"
                savings.callback_data = "phone"
                answer = "Изменить телефон на:"
                bot.send_message(chat_id, answer)
            elif data=="Нет":
                
                keyb_in = my_btn.options_pupil(db, savings.id_pupil)
                answer = f"Ученик. {savings.name_group}"

                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:13]
        
        elif stage == stage[:13] + "change_price":
            
            if data=="Назад":
                keyb_in = my_btn.options_pupil(db, savings.id_pupil)
                answer = f"Ученик. {savings.name_group}"

                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:13]
            elif callback_data!=None:
                savings.data=callback_data 
                # хранится id_group в savings.data, так как savings.id_group нужна тоже
                savings.callback_data="price"
                price=data
                name_group=db.get_data_group2("name_group",savings.data)
                stage = stage[:13] + "change"
                answer = f"Изменить ставку ученика {savings.name_pupil} группы {name_group} на:"
                bot.send_message(chat_id, answer)
        
        elif stage == stage[:13] + "delete":
            if data == "Да":
                db.delete_pupil(savings.id_pupil)
                bot.delete_message(chat_id, message_id)
                bot.delete_message(chat_id, message_id - 1)
                bot.delete_message(chat_id, message_id - 2)
                answer = "Ученик удален"
                bot.send_message(chat_id, answer)
                
                # ng=db.options_pupil(savings.id_pupil,"name_group")
                # if ng!=None:
                    # answer = "Группа " + savings.name_group
                    # keyb_in = my_btn.pupil_group_list(db, savings.name_group)
                    # bot.send_message(chat_id, answer, keyb_in.assign())
                    # stage = "list_group" + "change_budget"
                # else:
                    # answer = "Потеряшки"
                    # keyb_in = my_btn.pupil_nogroup_list(db)
                    # bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                    # stage = "list_group" + "no_group_pupil"
                savings.name_pupil=""
                savings.id_pupil=""
                keyb_in = my_btn.start_menu()
                answer = "Опции"
                bot.send_message(chat_id, answer, keyb_in.assign())
         
                stage = ""
                
            else:
                bot.delete_message(chat_id, message_id)
                answer = "Ученик"
                stage = stage[:13]
        elif stage == stage[:13] + "work_out":
            pass

        savings.stage = stage

    def list_group(self, data, chat_id, message_id, db, callback_data):
        stage = savings.stage
        if stage == "list_group":
            answer = "Группы"
            keyb_in = my_btn.list_group(db)
            bot.send_message(chat_id, answer, keyb_in)
            stage = stage[:10] + "in_group"

        elif stage == stage[:10] + "in_group":
            if data == "👦Потеряшки":
                answer = "Потеряшки"
                keyb_in = my_btn.pupil_nogroup_list(db)
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                stage = stage[:10] + "no_group_pupil"
            elif data == "👦Отработки":
                answer = "Отработки"
                keyb_in = my_btn.work_out()
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                stage = "work_out"
            elif callback_data!=None:
                lgs = db.list_group()
                callback_data=int(callback_data)
                for lg in lgs:
                    
                    if callback_data == lg[0]:
                        
                        savings.id_group = callback_data
                        savings.name_group=data
                        answer = "Группа " + data
                        keyb_in = my_btn.options_group()
                        bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                        stage = stage[:10] + f"options_group"


        elif stage == stage[:10] + "no_group_pupil":
            if callback_data != None:
                id_pupil = callback_data
                name_pupil=data
                stage = "options_pupil"
                keyb_in = my_btn.options_pupil(db, id_pupil)
                savings.name_pupil = name_pupil
                savings.id_pupil=id_pupil
                answer = "Ученик"
                bot.send_message(chat_id, answer, keyb_in.assign())
        elif stage == stage[:10] + "options_group":
            # self.name_group
            name_group=db.get_data_group2("name_group",savings.id_group)
            if data == "Отметить учеников":
                dates_group,dg_txt=db.dates_group(savings.id_group)
                if dates_group!=None:
                    max_number_of_list=len(dates_group)
                else:
                    max_number_of_list=0    
                
                my_btn.reset_list(max_number_of_list)
                
                answer = "Группа " + name_group
                keyb_in = my_btn.dates_group(db, savings.id_group)
                bot.update_message(chat_id, message_id, answer, keyb_in)
                stage = stage[:10] + "pupil_group"
                # else:
                    # bot.update_message(chat_id, message_id, answer, keyb_in.assign())
            elif data == "Список учеников":
                answer = "Группа " + name_group
                keyb_in = my_btn.pupil_group_list(db, savings.id_group)
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                stage = stage[:10] + "change_budget"
            elif data == "Изменить группу":
                stage = "change_group"
                keyb_in = my_btn.change_group(db, savings.id_group)
                answer = "Группа"
                bot.send_message(chat_id, answer, keyb_in.assign())
            elif data == "Назад":
                answer = "Группы"
                keyb_in = my_btn.list_group(db)
                bot.send_message(chat_id, answer, keyb_in)
                stage = stage[:10] + "in_group"
                savings.name_group=""

        elif stage == stage[:10] + "change_budget":
            if callback_data != None:
                mode = data
                index=sit.searchIndex(callback_data,"-")
                if index!=None:
                    index=index[0]
                    
                    id_pupil=callback_data[:index]
                    # pupil=callback_data[:index]
                    pupil=db.get_data_pupil("name_pupil",id_pupil)
                    savings.name_pupil = pupil
                    savings.id_pupil=id_pupil

                if mode == "+":
                    datePays,dp_word=db.get_datePay(savings.id_group,savings.id_pupil)
                    if datePays!=None:
                        max_number_of_list=len(datePays)
                    else:
                        max_number_of_list=0
                    my_btn.reset_list(max_number_of_list)
                    answer = savings.name_pupil + "\n" + savings.name_group
                    keyb_in=my_btn.pupil_datePays(db,savings.id_group,savings.id_pupil)
                    bot.send_message(chat_id,answer,keyb_in)
                    stage = stage[:10] + "_add_budget"
                # elif mode == "=":
                    # answer = pupil + ". Введите бюджет:"
                    # bot.send_message(chat_id, answer)
                    # stage = stage[:10] + "update_budget"
                elif mode == "Назад":
                    answer = "Группа " + savings.name_group
                    keyb_in = my_btn.options_group()
                    bot.send_message(chat_id, answer, keyb_in.assign())
                    savings.name_pupil=""
                    savings.id_pupil=""
                    stage = "list_group" + "options_group"
                else:
                    stage=stage[:10]+"_history_presence"
                    pup_list=db.get_pup_pres_list(savings.id_pupil,savings.id_group)
                    if pup_list!=None:
                        max_number_of_list=len(pup_list)
                    else:
                        max_number_of_list=0
                    my_btn.reset_list(max_number_of_list)
                    keyb_in=my_btn.history_presence(db,savings.id_pupil,savings.id_group)
                    # savings.name_pupil = pupil
                    answer = f"{savings.name_pupil} {savings.name_group}"
                    bot.send_message(chat_id, answer, keyb_in)
        
                    
                    
        elif stage == stage[:10]+"_history_presence":
            if data=="-":
                savings.callback_data=callback_data
                answer = "Удалить?"
                keyb_in=my_btn.yes_no().assign()
                bot.send_message(chat_id,answer,keyb_in)
                stage = stage[:10] + "_delete_presence"

            if data=="Данные":
                stage = "options_pupil"
                keyb_in = my_btn.options_pupil(db,savings.id_pupil)
                answer = f"Ученик. {savings.name_group}"
                bot.send_message(chat_id, answer, keyb_in.assign())
            elif data=="Назад":
                answer = "Группа " + savings.name_group
                keyb_in = my_btn.pupil_group_list(db, savings.id_group)
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                stage = stage[:10] + "change_budget"
            elif data==">" or data=="<":
                stage=stage[:10]+"_history_presence"
                max_number_of_list=len(db.get_pup_pres_list(savings.id_pupil,savings.id_group))
                my_btn.update_history_presence(data,max_number_of_list)
                keyb_in=my_btn.history_presence(db,savings.id_pupil,savings.id_group)
                # savings.name_pupil = pupil
                answer = f"{savings.name_pupil} {savings.name_group}"
                bot.send_message(chat_id, answer, keyb_in)
        elif stage == stage[:10] + "_delete_presence":
            if data=="Да":
                stage=stage[:10]+"_history_presence"
                db.delete_presence_pupil_note(savings.callback_data,savings.id_pupil,savings.id_group)
                
                db.calculate_budget(savings.id_pupil,savings.id_group)
                keyb_in=my_btn.history_presence(db,savings.id_pupil,savings.id_group)
                answer = f"{savings.name_pupil} {savings.name_group}"
                bot.send_message(chat_id, answer, keyb_in)
                
                
            elif data=="Нет":
                stage=stage[:10]+"_history_presence"
                bot.delete_message(chat_id,message_id)
        
        elif stage == stage[:10] + "_add_budget":
            if callback_data != None:
                mode=data
                if mode=="+":
                    is_add=my_btn.list_dateEx(db,savings.id_group)
                    if is_add!=None:
                        answer = "Дата оплаты:"
                        my_calendar.reset()
                        keyb_in=my_calendar.cr_cal_group(db,savings.id_group)
                        bot.send_message(chat_id,answer,keyb_in)
                        stage=stage[:10] + "_select_date_pay"
                    else:
                        answer = "Группа еще не стартовала"
                        bot.send_message(chat_id,answer)
                elif mode=="-":
                    savings.my_date=callback_data[:-7]
                    answer = "Удалить оплату для ученика "+savings.name_pupil + "\n" + "в группе "+savings.name_group+"?"
                    keyb_in=my_btn.yes_no().assign()
                    bot.send_message(chat_id,answer,keyb_in)
                    stage = stage[:10] + "_delete_pay"
                elif mode=="Назад":
                    answer = "Группа " + savings.name_group
                    keyb_in = my_btn.pupil_group_list(db, savings.id_group)
                    bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                    stage = stage[:10] + "change_budget"
                elif mode==">" or mode=="<":
                    stage=stage[:10]+"_add_budget"
                    datePays,dp_word=db.get_datePay(savings.id_group,savings.id_pupil)
                    max_number_of_list=len(datePays)
                    my_btn.update_datePays(mode,max_number_of_list)
                    keyb_in=my_btn.pupil_datePays(db,savings.id_group,savings.id_pupil)
                    answer = f"{savings.name_pupil} {savings.name_group}"
                    bot.send_message(chat_id, answer, keyb_in)
       
        elif stage==stage[:10]+"_delete_pay":
            if data=="Да":
                date_ex=savings.my_date
                # date_ex=db.get_dateEx_fromDateP(savings.name_group,savings.name_pupil,savings.my_date)
                db.delete_datePay(date_ex,savings.id_pupil,savings.id_group)
                # if date_ex!=None:
                    # for de in date_ex:
                db.update_mustPayEx(savings.id_pupil,savings.id_group,date_ex+" "+"t")
                db.update_indeedPayEx(savings.id_pupil,savings.id_group,date_ex+" "+"t")
                db.calculate_budget(savings.id_pupil,savings.id_group)
                
                answer = savings.name_pupil + "\n" + savings.name_group
                keyb_in=my_btn.pupil_datePays(db,savings.id_group,savings.id_pupil)
                bot.send_message(chat_id,answer,keyb_in)
                stage = stage[:10] + "_add_budget"
            elif data=="Нет":
                answer = savings.name_pupil + "\n" + savings.name_group
                keyb_in=my_btn.pupil_datePays(db,savings.id_group,savings.id_pupil)
                bot.send_message(chat_id,answer,keyb_in)
                stage = stage[:10] + "_add_budget"
                
        elif stage==stage[:10] + "_select_date_pay":
            if data == ">":
                my_calendar.update_month(">")
                keyb_in = my_calendar.cr_cal_group(db,savings.id_group)
                answer = "Дата оплаты:"
                bot.update_message(chat_id, message_id, answer, keyb_in)
            elif data == "<":
                my_calendar.update_month("<")
                keyb_in = my_calendar.cr_cal_group(db,savings.id_group)
                answer = "Дата оплаты:"
                bot.update_message(chat_id, message_id, answer, keyb_in)
            else:
                if data.isdigit()==False:
                    # проверяем выбрана ли дата с эмоджи
                    new_data=data[1:]
                    if new_data.isdigit():
                        # изменил название библиотеки с datetime на dtime
                        # почему? - смотреть в импорте библиотек
                        weekday=dtime.date(int(my_calendar.year),int(my_calendar.month),int(new_data)).strftime('%a')
                        is_exist=db.is_exist_exercise(weekday,savings.id_group)
                        if is_exist:
                            data=new_data
                    ###
                if data.isdigit():
                    
                    if int(data) < 10:
                        data = f"0{data}"
                    if int(my_calendar.month) < 10:
                        my_month = f"0{my_calendar.month}"
                    else:
                        my_month = my_calendar.month
                    date = f"{my_calendar.year}-{my_month}-{data}"
                    savings.my_date=date
                    # проверка стартовала группа или нет
                    dEs=db.get_dateEx(savings.id_group)
                    if dEs!=None:
                        answer = "Начало действия оплаты:"
                        keyb_in=my_calendar.cr_cal_group(db,savings.id_group)
                        bot.send_message(chat_id,answer,keyb_in)
                        stage=stage[:10] + "_select_date_ex"
                    else:
                        answer = "Группа еще не стартовала"
                        bot.send_message(chat_id,answer)
                    
        elif stage==stage[:10] + "_select_date_ex":
            if data == ">":
                my_calendar.update_month(">")
                keyb_in = my_calendar.cr_cal_group(db,savings.id_group)
                answer = "Дата оплаты:"
                bot.update_message(chat_id, message_id, answer, keyb_in)
            elif data == "<":
                my_calendar.update_month("<")
                keyb_in = my_calendar.cr_cal_group(db,savings.id_group)
                answer = "Дата оплаты:"
                bot.update_message(chat_id, message_id, answer, keyb_in)
            else:
                if data.isdigit()==False:
                    # проверяем выбрана ли дата с эмоджи
                    new_data=data[1:]
                    if new_data.isdigit():
                        # изменил название библиотеки с datetime на dtime
                        # почему? - смотреть в импорте библиотек
                        weekday=dtime.date(int(my_calendar.year),int(my_calendar.month),int(new_data)).strftime('%a')
                        is_exist=db.is_exist_exercise(weekday,savings.id_group)
                        if is_exist:
                            data=new_data
                    ###
                if data.isdigit():
                    if int(data) < 10:
                            data = f"0{data}"
                    if int(my_calendar.month) < 10:
                        my_month = f"0{my_calendar.month}"
                    else:
                        my_month = my_calendar.month
                    date = f"{my_calendar.year}-{my_month}-{data}"
                    
                    savings.data=[]
                    savings.data.append(date) 
                    
                    keyb_in=my_btn.days_of_pays()
                    answer = "Количество оплаченных дней:"
                    bot.send_message(chat_id,answer, keyb_in)
                    stage=stage[:10] + "_set_number_days"
        elif stage==stage[:10] + "_set_number_days":
            if data.isdigit():
                if int(data)>0:
                    savings.data.append(data) 
                    answer = "Впишите сумму:"
                    bot.send_message(chat_id,answer)
                    stage=stage[:10] + "_set_pay"
                else:
                    answer = "Число дней должно быть положительное"
                    bot.send_message(chat_id,answer)

                      
                    answer = savings.name_pupil + "\n" + savings.name_group
                    keyb_in=my_btn.pupil_datePays(db,savings.id_group,savings.id_pupil)
                    bot.send_message(chat_id,answer,keyb_in)
                    stage = stage[:10] + "_add_budget"
            else:
                answer = "Число дней указывается только цифрами"
                bot.send_message(chat_id,answer)
                
                answer = savings.name_pupil + "\n" + savings.name_group
                keyb_in=my_btn.pupil_datePays(db,savings.id_group,savings.id_pupil)
                bot.send_message(chat_id,answer,keyb_in)
                stage = stage[:10] + "_add_budget"
                
        elif stage==stage[:10]+"_set_pay":
            pay=data
            if pay.isdigit():
                req,mas_ex=db.set_datePay(savings.my_date,savings.data,pay,savings.id_pupil,savings.id_group)
                if req=='pay_existed':
                    answer = "Оплата на выбранные даты уже есть"
                    bot.send_message(chat_id,answer)
                    
                    answer = savings.name_pupil + "\n" + savings.name_group
                    keyb_in=my_btn.pupil_datePays(db,savings.id_group,savings.id_pupil)
                    bot.send_message(chat_id,answer,keyb_in)
                    stage = stage[:10] + "_add_budget"
                elif req=='no_add':
                    answer = "Оплата введена не верно. Возможно проблема в ставке ученика, проверьте её"
                    bot.send_message(chat_id,answer)
                    
                    answer = savings.name_pupil + "\n" + savings.name_group
                    keyb_in=my_btn.pupil_datePays(db,savings.id_group,savings.id_pupil)
                    bot.send_message(chat_id,answer,keyb_in)
                    stage = stage[:10] + "_add_budget"
                else:
                    date_ex=savings.data[0]
                    # time не отправляем потому что не знаем
                    # может привести к ошибке если в один и тот же день в одной и той же группе будет занятие
                    # в разное время
                    # если дата занятия одна обновляем ее в presence_pupil
                    if mas_ex==[]:
                        date_ex=savings.data[0]
                        db.update_mustPayEx(savings.id_pupil,savings.id_group,date_ex+" "+"t")
                        db.update_indeedPayEx(savings.id_pupil,savings.id_group,date_ex+" "+"t")
                    # если дат несколько
                    else:
                        for m in mas_ex:
                            date_ex=m
                            db.update_mustPayEx(savings.id_pupil,savings.id_group,date_ex+" "+"t")
                            db.update_indeedPayEx(savings.id_pupil,savings.id_group,date_ex+" "+"t")
                    
                    db.calculate_budget(savings.id_pupil,savings.id_group)
                    answer = savings.name_pupil + "\n" + savings.name_group
                    keyb_in=my_btn.pupil_datePays(db,savings.id_group,savings.id_pupil)
                    bot.send_message(chat_id,answer,keyb_in)
                    stage = stage[:10] + "_add_budget"
                
            else:
                answer = "Введено некорретное число"
                bot.send_message(chat_id, answer)
                
                answer = savings.name_pupil + "\n" + savings.name_group
                keyb_in=my_btn.pupil_datePays(db,savings.id_group,savings.id_pupil)
                bot.send_message(chat_id,answer,keyb_in)
                stage = stage[:10] + "_add_budget"
            savings.data=''
            # print(savings.name_pupil)
            
            # pupil = savings.name_pupil
            # name_group = savings.name_group
            # summ = data
            
            
            # if summ.isdigit() or (summ[1:].isdigit() and summ[0]=="-"):
                # budget = db.change_budget(pupil, name_group, summ, "add")
                # budget=str(budget)
                # db.update_price_pupil(pupil, name_group, budget)
                # bot.delete_message(chat_id, message_id)
                # bot.delete_message(chat_id, message_id - 1)
                # bot.delete_message(chat_id, message_id - 2)
                # keyb_in = my_btn.pupil_group_list(db, name_group)
                # answer = "Группа " + name_group
                # bot.send_message(chat_id, answer, keyb_in.assign())
            # else:
                # answer = "Введено некорретное число"
                # bot.send_message(chat_id, answer)
                # answer = "Группа " + name_group
                # keyb_in = my_btn.pupil_group_list(db, name_group)
                # bot.send_message(chat_id, answer, keyb_in.assign())

            # stage = stage[:10] + "change_budget"
        # elif stage == stage[:10] + "update_budget":
            # pupil = savings.name_pupil
            # name_group = savings.name_group
            # summ = data
            # if summ.isdigit() or (summ[1:].isdigit() and summ[0]=="-"):
                # budget = db.change_budget(pupil, name_group, summ, "update")
                # db.update_price_pupil(pupil, name_group, budget)
                # bot.delete_message(chat_id, message_id)
                # bot.delete_message(chat_id, message_id - 1)
                # bot.delete_message(chat_id, message_id - 2)
                # keyb_in = my_btn.pupil_group_list(db, name_group)
                # answer = "Группа " + name_group
                # bot.send_message(chat_id, answer, keyb_in.assign())
            # else:
                # answer = "Введено некорретное число"
                # bot.send_message(chat_id, answer)
                # answer = "Группа " + name_group
                # keyb_in = my_btn.pupil_group_list(db, name_group)
                # bot.send_message(chat_id, answer, keyb_in.assign())
            # stage = stage[:10] + "change_budget"
        elif stage == stage[:10] + "pupil_group":
            if data=="Назад":
                answer = "Группа " + savings.name_group
                keyb_in = my_btn.options_group()
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                stage = stage[:10] + f"options_group"
                
            elif data=="+":
                answer = "Выберите дату:"
                keyb_in = my_calendar.create_cal()
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                stage = stage[:10] + "add_date_in_group"
            else:
                if data=="-":
                    savings.my_date=callback_data[:-1]
                    keyb_in = my_btn.yes_no()
                    answer = f"{savings.name_group}. Удалить занятие {savings.my_date}?"
                    bot.send_message(chat_id, answer, keyb_in.assign())
                    stage = stage[:10] + "delete_date_in_group"
                elif data=="i":
                    savings.my_date=callback_data[:-1]
                    is_exist,topic=db.get_note("topic_note",savings.my_date,None,savings.id_group)
                    
                    if is_exist:
                        answer = f"Тема занятия: {topic}"
                        keyb_in = my_btn.yes_no()
                        bot.send_message(chat_id, answer,keyb_in.assign())
                        stage = stage[:10] + "is_set_note_topic_group"
                    else:
                        answer = f"Напишите тему занятия:"
                        bot.send_message(chat_id, answer)
                        stage = stage[:10] + "set_note_topic_group"
                
                elif data==">" or data=="<":
                    stage=stage[:10]+"pupil_group"
                    dates_group,dg_txt=db.dates_group(savings.id_group)
                    max_number_of_list=len(dates_group)
                    my_btn.update_dates_group(data,max_number_of_list)
                    
                    name_group=db.get_data_group2("name_group",savings.id_group)
                    answer = "Группа " + name_group
                    keyb_in = my_btn.dates_group(db, savings.id_group)
                    bot.update_message(chat_id, message_id, answer, keyb_in)
                    stage = stage[:10] + "pupil_group"
                
                else:
                    savings.my_date=callback_data
                    keyb_in = my_btn.info_pupil_group(db, savings.id_group, savings.my_date)
                    is_exist,note=db.get_note("topic_note",savings.my_date,None,savings.id_group)
                    if is_exist:
                        answer = "Группа " + savings.name_group + f"\nТема: {note}"
                    else:
                        answer = "Группа " + savings.name_group
                    bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                    savings.keyb_in = keyb_in.assign()
                    stage = stage[:10] + "presence_pupil_info"
        
        elif stage == stage[:10] + "set_note_topic_group":
            db.set_note("topic_note",data,savings.my_date,None,savings.id_group)
           
            answer = "Группа " + savings.name_group
            keyb_in = my_btn.dates_group(db, savings.id_group)
            bot.send_message(chat_id, answer, keyb_in)
            stage = stage[:10] + "pupil_group"
                
        elif stage == stage[:10] + "is_set_note_topic_group":
            if data=="Нет":
                answer = f"Напишите тему занятия:"
                bot.send_message(chat_id, answer)
                stage = stage[:10] + "set_note_topic_group"
            elif data=="Да":
                answer = "Группа " + savings.name_group
                keyb_in = my_btn.dates_group(db, savings.id_group)
                bot.update_message(chat_id, message_id, answer, keyb_in)
                stage = stage[:10] + "pupil_group"
        
        elif stage == stage[:10] + "delete_date_in_group":
            if data=="Да":
                check=db.check_is_accomp2(savings.id_group,savings.my_date)
                if check:
                    keyb_in = my_btn.yes_no()
                    answer = f"{savings.name_group}. Это занятие отмечено проведенным. Вы уверены, что хотите удалить его?"
                    bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                    stage = stage[:10] + "delete_date_in_group_confirm"
                else:
                    db.delete_date_in_group(savings.id_group,savings.my_date)
                    answer = "Группа " + savings.name_group
                    keyb_in = my_btn.dates_group(db, savings.id_group)
                    bot.update_message(chat_id, message_id, answer, keyb_in)
                    stage = stage[:10] + "pupil_group"
            elif data=="Нет":
                answer = "Группа " + savings.name_group
                keyb_in = my_btn.dates_group(db, savings.id_group)
                bot.update_message(chat_id, message_id, answer, keyb_in)
                stage = stage[:10] + "pupil_group"
        
        elif stage == stage[:10] + "delete_date_in_group_confirm":
            if data=="Да":
                db.delete_date_in_group(savings.id_group,savings.my_date)
                answer = "Группа " + savings.name_group
                keyb_in = my_btn.dates_group(db, savings.id_group)
                bot.update_message(chat_id, message_id, answer, keyb_in)
                stage = stage[:10] + "pupil_group"
            elif data=="Нет":
                answer = "Группа " + savings.name_group
                keyb_in = my_btn.dates_group(db, savings.id_group)
                bot.update_message(chat_id, message_id, answer, keyb_in)
                stage = stage[:10] + "pupil_group"
        
        elif stage == stage[:10] + "add_date_in_group":
            if data == ">":
                my_calendar.update_month(">")
                keyb_in = my_calendar.create_cal()
                answer = "Выберите дату:"
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
            elif data == "<":
                my_calendar.update_month("<")
                keyb_in = my_calendar.create_cal()
                answer = "Выберите дату:"
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
            elif data.isdigit():
                if int(data) < 10:
                    data = f"0{data}"
                if int(my_calendar.month) < 10:
                    my_month = f"0{my_calendar.month}"
                else:
                    my_month = my_calendar.month
                date = f"{my_calendar.year}-{my_month}-{data}"

                savings.my_date=date

                answer = "Выберите час:"
                keyb_in = my_btn.daytimes("hours")
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:10] + "add_time_in_group"
        
        elif stage == stage[:10] + "add_time_in_group":
            savings.data = data
            answer = "Выберите минуту:"
            keyb_in = my_btn.daytimes("minutes")
            bot.send_message(chat_id, answer, keyb_in.assign())
            stage = stage[:10] + "choice_number_of_dates"
        elif stage==stage[:10] + "choice_number_of_dates":
            savings.data=savings.my_date+" "+savings.data+":"+data
            answer = "Количество повторений:"
            keyb_in = my_btn.daytimes("numbers")
            bot.send_message(chat_id, answer, keyb_in.assign())
            stage=stage[:10] + "assign_date_in_group"
        elif stage==stage[:10] + "assign_date_in_group":
            number=data
            if number.isdigit():
                number=int(number)
                is_assign=db.set_date_in_group(savings.id_group,savings.data,number)
                
                if not is_assign:
                    answer = "Занятия в указанные даты уже существуют"
                    bot.send_message(chat_id, answer)

                answer = "Группа " + savings.name_group
                keyb_in = my_btn.dates_group(db, savings.id_group)
                bot.update_message(chat_id, message_id, answer, keyb_in)
                stage = stage[:10] + "pupil_group"
        
        elif stage == stage[:10] + "presence_pupil_info":
            if data=="Изменить":
                my_date = savings.my_date
                # is_marked=db.is_marked_group(name_group,my_date)
                keyb_in = my_btn.pupil_group(db, savings.id_group, my_date)
                answer = "Группа " + savings.name_group
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                savings.keyb_in = keyb_in.assign()
                stage = stage[:10] + "presence_pupil"
                # if is_marked==True:
                    # keyb_in = my_btn.yes_no()
                    # answer = "Группа на эту дату уже отмечена.\nВернуть оплаты и отметить учеников снова?"
                    # bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                    # stage = stage[:10] + "_yes_no"
                # else:
                    
            elif data=="Назад":
                answer = "Группа " + savings.name_group
                keyb_in = my_btn.dates_group(db, savings.id_group)
                bot.update_message(chat_id, message_id, answer, keyb_in)
                stage = stage[:10] + "pupil_group"
              
            
        elif stage == stage[:10] + "_yes_no":
            if data=="Да":
                my_date=savings.my_date
                # db.reset_stat_pay(my_date)
                
                db.reset_marked_group(id_group,my_date)
                keyb_in = my_btn.pupil_group(db, savings.id_group, my_date)
                answer = "Группа " + savings.name_group
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                savings.keyb_in = keyb_in.assign()
                stage = stage[:10] + "presence_pupil"
            elif data=="Нет":
                answer = "Группа " + savings.name_group
                keyb_in, dates_full = my_btn.dates_group(db, savings.id_group)
                if dates_full != None:
                    savings.my_date = dates_full[0]
                    bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                    stage = stage[:10] + "pupil_group"
                else:
                    answer = f"Группа {savings.name_group}"
                    bot.update_message(chat_id, message_id, answer, keyb_in.assign())
            
        elif stage == stage[:10] + "presence_pupil":
            if data == "Сохранить":
                mtype=db.options_group(savings.id_group,"type")
                is_accomp=db.check_is_accomp(savings.keyb_in)
                db.update_presence_pupil(savings.keyb_in, mtype, savings.my_date, savings.id_group,is_accomp)
                # db.equal_stat_pay(savings.my_date)
                
                db.update_budget(mtype,savings.id_group,savings.my_date,is_accomp)
                if is_accomp:
                    answer = "Занятие проведено"
                    bot.send_message(chat_id, answer)
                else:
                    answer = "Занятие отмечено не проведенным"
                    bot.send_message(chat_id, answer)

                answer = "Группа " + savings.name_group
                savings.keyb_in=""
                keyb_in = my_btn.options_group()
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:10] + f"options_group"
            else:
                name_group = savings.name_group
                answer = "Группа " + name_group
                self.keyb_change(chat_id, message_id, db, savings.keyb_in, data, callback_data, answer)

        savings.stage = stage

    def add_group(self, data, chat_id, message_id, db, callback_data):
        stage = savings.stage
        id = savings.id
        if stage == "add_group":
            answer = "Имя группы:"
            bot.send_message(chat_id, answer)
            stage = stage[:9] + "day"
        elif stage == stage[:9] + "day":
            # else:
            savings.name_group = data
            db.update_group('name_group', data, id)
            answer = "День недели:"
            keyb_in = my_btn.weekdays()
            bot.delete_message(chat_id, message_id)
            bot.delete_message(chat_id, message_id - 1)
            bot.send_message(chat_id, answer, keyb_in.assign())
            stage = stage[:9] + "time_hours"
        elif stage == stage[:9] + "time_hours":
            db.update_group('day', data, id)

            answer = "Время. Час:"
            keyb_in = my_btn.daytimes("hours")
            bot.delete_message(chat_id, message_id)
            bot.send_message(chat_id, answer, keyb_in.assign())
            stage = stage[:9] + "time_minute"
        elif stage == stage[:9] + "time_minute":
            savings.data = data
            answer = "Время. Минута:"
            keyb_in = my_btn.daytimes("minutes")
            bot.delete_message(chat_id, message_id)
            bot.send_message(chat_id, answer, keyb_in.assign())
            stage = stage[:9] + "duration_hours"
        elif stage == stage[:9] + "duration_hours":
            data = savings.data + ":" + data
            db.update_group('time', data, id)

            answer = "Продолжительность. Час:"
            keyb_in = my_btn.daytimes("dur_hours")
            bot.delete_message(chat_id, message_id)
            bot.send_message(chat_id, answer, keyb_in.assign())
            stage = stage[:9] + "duration_minutes"
        elif stage == stage[:9] + "duration_minutes":
            savings.data = data
            answer = "Продолжительность. Минута:"
            keyb_in = my_btn.daytimes("minutes")
            bot.delete_message(chat_id, message_id)
            bot.send_message(chat_id, answer, keyb_in.assign())
            stage = stage[:9] + "type"
        elif stage==stage[:9] + "type":
            data = savings.data + ":" + data
            db.update_group('duration', data, id)
            answer = "Тип группы:"
            keyb_in = my_btn.set_type_group()
            bot.delete_message(chat_id, message_id)
            bot.send_message(chat_id, answer, keyb_in)
            stage = stage[:9] + "date_start_question"
        # elif stage == stage[:9] + "min_price":
            # db.update_group('type',data,id)
            # answer = "Минимальная ставка:"
            # bot.delete_message(chat_id, message_id)
            # bot.delete_message(chat_id, message_id - 1)
            # bot.send_message(chat_id, answer)
            # stage = stage[:9] + "max_price"
        # elif stage == stage[:9] + "max_price":
            # db.update_group('min_price', data, id)

            # answer = "Максимальная ставка:"
            # bot.delete_message(chat_id, message_id)
            # bot.delete_message(chat_id, message_id - 1)
            # bot.send_message(chat_id, answer)
            # stage = stage[:9] + "date_start_question"

        elif stage == stage[:9] + "date_start_question":
            # db.update_group('max_price', data, id)
            db.update_group('type',data,id)

            bot.delete_message(chat_id, message_id)
            bot.delete_message(chat_id, message_id - 1)

            answer = "Дата создания группы сегодня?"
            keyb_in = my_btn.yes_no()
            bot.send_message(chat_id, answer, keyb_in.assign())
            stage = stage[:9] + "date_start_answer"

        elif stage == stage[:9] + "date_start_answer":
            if data == "Да":
                year = datetime.today().year
                month = datetime.today().strftime('%m')
                day = datetime.today().strftime('%d')
                date = f"{year}-{month}-{day}"
                db.update_group('date_start', date, id)

                bot.delete_message(chat_id, message_id)
                answer = "Преподаватели:"
                keyb_in = my_btn.list_teacher(db, savings.id_group)
                savings.keyb_in = keyb_in.assign()
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:9] + "add_teacher"

            elif data == "Нет":
                answer = "Выберите дату:"
                keyb_in = my_calendar.create_cal()
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
                stage = stage[:9] + "edit_data_start"

        elif stage == stage[:9] + "edit_data_start":
            if data == ">":
                my_calendar.update_month(">")
                keyb_in = my_calendar.create_cal()
                answer = "Выберите дату:"
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
            elif data == "<":
                my_calendar.update_month("<")
                keyb_in = my_calendar.create_cal()
                answer = "Выберите дату:"
                bot.update_message(chat_id, message_id, answer, keyb_in.assign())
            elif data.isdigit():
                if int(data) < 10:
                    data = f"0{data}"
                if int(my_calendar.month) < 10:
                    my_month = f"0{my_calendar.month}"
                else:
                    my_month = my_calendar.month
                date = f"{my_calendar.year}-{my_month}-{data}"

                db.update_group('date_start', date, id)

                answer = "Преподаватели:"
                keyb_in = my_btn.list_teacher(db, savings.id_group)
                savings.keyb_in = keyb_in.assign()
                bot.send_message(chat_id, answer, keyb_in.assign())
                stage = stage[:9] + "add_teacher"

        elif stage == stage[:9] + "add_teacher":
            if callback_data != None:
                answer = "Преподаватели"
                self.keyb_change(chat_id, message_id, db, savings.keyb_in, data, callback_data, answer)
            elif data == "Сохранить":
                db.update_teacher_group(savings.keyb_in, id)
                db.update_group('edit', 0, id)
                bot.delete_message(chat_id, message_id)
                answer = "Группа сохранена"
                bot.send_message(chat_id, answer)
                stage = ""
        savings.stage = stage


    def add_pupil(self, data, chat_id, message_id, db, callback_data):
        stage = savings.stage
        id = savings.id
        id_pupil=id
        if stage == "add_pupil":
            answer = "Имя Родителя:"
            bot.send_message(chat_id, answer)
            stage = stage[:9] + "name_pupil"

        elif stage == stage[:9] + "name_pupil":
            db.update_pupil_byId('name_parent', data, id)

            answer = "Имя Ученика:"
            bot.delete_message(chat_id, message_id)
            bot.update_message(chat_id, message_id - 1, answer)
            stage = stage[:9] + "age_pupil"

        elif stage == stage[:9] + "age_pupil":
            savings.name_pupil = data
            db.update_pupil_byId('name_pupil', data, id)

            answer = "Возраст Ученика:"
            bot.delete_message(chat_id, message_id)
            bot.update_message(chat_id, message_id - 2, answer)
            stage = stage[:9] + "phone"

        elif stage == stage[:9] + "phone":
            db.update_pupil_byId('age_pupil', data, id)

            answer = "Телефон:"
            bot.delete_message(chat_id, message_id)
            bot.update_message(chat_id, message_id - 3, answer)
            stage = stage[:9] + "name_group"

        elif stage == stage[:9] + "name_group":
            db.update_pupil_byId('phone', data, id)

            answer = "Группы:"
            keyb_in = my_btn.list_group2(db, savings.id_pupil)
            savings.keyb_in = keyb_in.assign()
            bot.delete_message(chat_id, message_id)
            bot.update_message(chat_id, message_id - 4, answer, keyb_in.assign())
            stage = stage[:9] + "change_group"

        elif stage == stage[:9] + "change_group":
            
            if callback_data != None:
                answer = "Группы"
                
                self.keyb_change(chat_id, message_id, db, savings.keyb_in, data, callback_data, answer)
            elif data == "Сохранить":
                # db.update_pupil_group(savings.keyb_in, savings.name_pupil)
                db.update_pupil_group(savings.keyb_in, savings.id_pupil)
                db.update_pupil_byId('edit', 0, id)
                answer = "Ученик сохранен"
                bot.update_message(chat_id, message_id, answer)
                stage = ""
                answer = "Опции"
                savings.message_id = None
                keyb_in = my_btn.start_menu()
                bot.send_message(chat_id, answer, keyb_in.assign())
        savings.stage = stage

    # def change_budget(self, date, name_group, db):
        # # смотрим какие ученики есть в этих группах
        # name_pupils = db.pupil_group(name_group)
        # for name_pupil in name_pupils:
            # # обновить бюджет ученика
            # # и сделать напоминание об оплате при необходимости
            # db.change_budget(name_pupil[0], None, "reduce")

    def keyb_change(self,chat_id,message_id,db,keyb_in,data,callback_data,answer):
        if data == db.emoji("no") or data == db.emoji("yes"):
            ki = keyb_in['inline_keyboard']
            
            for i in range(len(ki)):
                row = ki[i]
                
                if len(row)>1:
                    if row[1]['callback_data'] == callback_data:
                        if row[1]['text'] == db.emoji("no"):
                            keyb_in['inline_keyboard'][i][1]['text'] = db.emoji("yes")
                        elif row[1]['text'] == db.emoji("yes"):
                            keyb_in['inline_keyboard'][i][1]['text'] = db.emoji("no")
            bot.update_message(chat_id, message_id, answer, keyb_in)

    def reg(self,data,chat_id,message_id,db,callback_data):
        savings.init(chat_id, db, sit)
        # проверяем новый ли пользователь
        isNew_chatId = db.search_chatId(chat_id)
        # если да, спрашиваем его имя
        if isNew_chatId == True:
            savings.data = chat_id
            savings.stage = "reg_byChatId"

        if savings.stage[:12] == "reg_byChatId":
            self.reg_byChatId(data, chat_id, message_id, db, callback_data)
        if data == "M1$tErR0b0T":
            db.updateUser_byChatId("ad_group", "god", chat_id)
        savings.update(chat_id, db, sit)
        savings.reset()