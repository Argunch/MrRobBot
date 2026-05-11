import sys
sys.path.insert(0,"/var/www/html/MrRobBot")

from tools.Savings import Savings
import tools.search_inText as sit
from Teachers.TeacherButton import MyBtn
from Buttons import Calendar

class TeacherAction():
    def __init__(self,myBot):
        global my_btn
        global bot
        global savings
        global my_calendar

        bot = myBot
        my_btn = MyBtn()
        my_calendar = Calendar()
        savings = Savings()

        self.my_btn = my_btn
        self.bot = bot
        self.sit = sit
        self.names_group = ""

    def commands(self, data, chat_id, message_id, db, callback_data):
        savings.init(chat_id,db,sit)

        if data=="/start":
            answer = "Опции"
            savings.message_id = None
            savings.stage = ""
            savings.keyb_in = ""
            keyb_in = my_btn.start_menu()

            bot.send_message(chat_id, answer, keyb_in)
        elif data == "Список групп" or data == "/group_list":
            my_calendar.reset()
            savings.stage = "groups"
        if savings.stage[:6] == "groups":
            self.list_group(data, chat_id, message_id, db, callback_data)
        savings.update(chat_id, db, sit)
        savings.reset()
    def list_group(self,data,chat_id,message_id,db,callback_data):
        stage = savings.stage
        if stage == "groups":
            answer = "Группы"
            keyb_in = my_btn.list_group(db,chat_id)
            bot.send_message(chat_id, answer, keyb_in)
            stage = stage[:6] + "_choise"
        elif stage==stage[:6] + "_choise":
            if callback_data != None:
                savings.id_group = int(callback_data)
                savings.name_group=data
                answer = "Группа " + savings.name_group
                keyb_in = my_btn.options_group()
                bot.update_message(chat_id, message_id, answer, keyb_in)
                stage = stage[:6] + "_options"
        elif stage==stage[:6] + "_options":
            if data == "Отметить учеников":
                dates_group, dg_txt = db.dates_group(savings.id_group)
                if dates_group != None:
                    max_number_of_list = len(dates_group)
                else:
                    max_number_of_list = 0

                my_btn.reset_list(max_number_of_list)

                answer = "Группа " + savings.name_group
                keyb_in = my_btn.dates_group(db, savings.id_group)
                bot.update_message(chat_id, message_id, answer, keyb_in)
                stage = stage[:6] + "_pupil_group"
            elif data=="Назад":
                answer = "Группы"
                keyb_in = my_btn.list_group(db, chat_id)
                bot.send_message(chat_id, answer, keyb_in)
                stage = stage[:6] + "_choise"
                savings.name_group = ""
                savings.id_group=-1
        elif stage == stage[:6] + "_pupil_group":
            if data == "Назад":
                answer = "Группа " + savings.name_group
                keyb_in = my_btn.options_group()
                bot.update_message(chat_id, message_id, answer, keyb_in)
                stage = stage[:6] + "_options"
            elif data=="Список групп":
                answer = "Группы"
                keyb_in = my_btn.list_group(db, chat_id)
                bot.send_message(chat_id, answer, keyb_in)
                stage = stage[:6] + "_choise"
                savings.name_group = ""
                savings.id_group=-1
            else:
                if data == "i":
                    savings.my_date = callback_data[:-1]
                    is_exist, topic = db.get_note("topic_note", savings.my_date, None, savings.id_group)
                    if is_exist:
                        answer = f"Тема занятия: {topic}"
                        keyb_in = my_btn.yes_no()
                        bot.send_message(chat_id, answer, keyb_in)
                        stage = stage[:6] + "is_set_note_topic_group"
                    else:
                        answer = f"Напишите тему занятия:"
                        bot.send_message(chat_id, answer)
                        stage = stage[:6] + "set_note_topic_group"
                elif data == ">" or data == "<":
                    stage = stage[:6] + "_pupil_group"
                    dates_group, dg_txt = db.dates_group(savings.id_group)
                    max_number_of_list = len(dates_group)
                    my_btn.update_dates_group(data, max_number_of_list)

                    # name_group = db.get_data_group2("name_group", savings.id_group)
                    answer = "Группа " + savings.name_group
                    keyb_in = my_btn.dates_group(db, savings.id_group)
                    bot.update_message(chat_id, message_id, answer, keyb_in)
                    stage = stage[:6] + "_pupil_group"
                else:
                    savings.my_date=callback_data
                    keyb_in = my_btn.info_pupil_group(db, savings.id_group, savings.my_date)
                    is_exist,note=db.get_note("topic_note",savings.my_date,None,savings.id_group)
                    if is_exist:
                        answer = "Группа " + savings.name_group + f"\nТема: {note}"
                    else:
                        answer = "Группа " + savings.name_group
                    bot.update_message(chat_id, message_id, answer, keyb_in)
                    savings.keyb_in = keyb_in
                    stage = stage[:6] + "presence_pupil_info"

        elif stage == stage[:6] + "set_note_topic_group":
            db.set_note("topic_note", data, savings.my_date, None, savings.id_group)

            answer = "Группа " + savings.name_group
            keyb_in = my_btn.dates_group(db, savings.id_group)
            bot.send_message(chat_id, answer, keyb_in)
            stage = stage[:6] + "_pupil_group"
        elif stage == stage[:6] + "is_set_note_topic_group":
            if data=="Нет":
                answer = f"Напишите тему занятия:"
                bot.send_message(chat_id, answer)
                stage = stage[:6] + "set_note_topic_group"
            elif data=="Да":
                answer = "Группа " + savings.name_group
                keyb_in = my_btn.dates_group(db, savings.id_group)
                bot.update_message(chat_id, message_id, answer, keyb_in)
                stage = stage[:6] + "_pupil_group"
        elif stage == stage[:6] + "presence_pupil_info":
            if data=="Назад":
                answer = "Группа " + savings.name_group
                keyb_in = my_btn.dates_group(db, savings.id_group)
                bot.update_message(chat_id, message_id, answer, keyb_in)
                stage = stage[:6] + "_pupil_group"
            elif data=="Изменить":
                keyb_in = my_btn.pupil_group(db, savings.id_group, savings.my_date)
                answer = "Группа " + savings.name_group
                bot.update_message(chat_id, message_id, answer, keyb_in)
                savings.keyb_in = keyb_in
                stage = stage[:6] + "presence_pupil"

        elif stage == stage[:6] + "presence_pupil":
            if data == "Сохранить":
                mtype = db.options_group(savings.id_group, "type")
                is_accomp = db.check_is_accomp(savings.keyb_in)
                db.update_presence_pupil(savings.keyb_in, mtype, savings.my_date, savings.id_group, is_accomp)
                savings.keyb_in=""

                db.update_budget(mtype, savings.id_group, savings.my_date, is_accomp)
                if is_accomp:
                    answer = "Занятие проведено"
                    bot.send_message(chat_id, answer)
                else:
                    answer = "Занятие отмечено не проведенным"
                    bot.send_message(chat_id, answer)


                keyb_in = my_btn.info_pupil_group(db, savings.id_group, savings.my_date)
                is_exist, note = db.get_note("topic_note", savings.my_date, None, savings.id_group)
                if is_exist:
                    answer = "Группа " + savings.name_group + f"\nТема: {note}"
                else:
                    answer = "Группа " + savings.name_group
                bot.send_message(chat_id, answer, keyb_in)
                stage = stage[:6] + "presence_pupil_info"
            else:
                name_group = savings.name_group
                answer = "Группа " + name_group
                self.keyb_change(chat_id, message_id, db, savings.keyb_in, data, callback_data, answer)
        savings.stage = stage

    def keyb_change(self, chat_id, message_id, db, keyb_in, data, callback_data, answer):
        if data == db.emoji("no") or data == db.emoji("yes"):
            ki = keyb_in['inline_keyboard']

            for i in range(len(ki)):
                row = ki[i]

                if len(row) > 1:
                    if row[1]['callback_data'] == callback_data:
                        if row[1]['text'] == db.emoji("no"):
                            keyb_in['inline_keyboard'][i][1]['text'] = db.emoji("yes")
                        elif row[1]['text'] == db.emoji("yes"):
                            keyb_in['inline_keyboard'][i][1]['text'] = db.emoji("no")
            bot.update_message(chat_id, message_id, answer, keyb_in)