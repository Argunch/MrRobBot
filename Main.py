import cherrypy
import op_sys.config as cfg
import time
import traceback
import json
import locale
import threading
import requests

from threading import Thread
from datetime import datetime
from tools.Savings import Savings

from BotFather import BotFather
from Action import Action
from Teachers.TeacherAction import TeacherAction
from DB import DB

import tools.search_inText as sit

class Handler:
    def __init__(self):
        self.db=DB()

    def update(self,update_data):

        if 'message' in update_data:
            message=update_data['message']
            chat_id = update_data['message']['chat']['id']
            message_id = update_data['message']['message_id']
            # user_name = update_data['message']['from']['first_name'] + ' ' + update_data['message']['from']['last_name']
            # user_id = update_data['message']['from']['id']
            
            callback_data = None
            if 'photo' in update_data['message']:
                photo=message['photo']
                file_id=photo[0]['file_id']  
                
                data=file_id
            elif 'document' in update_data['message']:
                document=message['document']
                file_name=document['file_name']
                file_id=document['file_id']    

                data=file_id
            else:
                
                text = update_data['message']['text']

                data=text
            if chat_id != None:
                ad_group=self.db.getUser_byChatId("ad_group",chat_id)
                if ad_group=="god":
                    action.commands(data,chat_id,message_id,self.db,callback_data)
                elif ad_group=="teacher":
                    teacherAction.commands(data,chat_id,message_id,self.db,callback_data)
                else:
                    action.reg(data, chat_id, message_id, self.db, callback_data)
        elif 'callback_query' in update_data:
            data = update_data['callback_query']['data']
            # data - это callback_query!
            # если callback_query не задана, то text=callback_query=data
            cdmas1 = update_data['callback_query']['message']['reply_markup']['inline_keyboard']
            callback_data = None
            flag = False
            for cdmas2 in cdmas1:
                for cd in cdmas2:
                    if data != cd["text"] and data == cd["callback_data"] and cd['text'] != cd['callback_data']:
                        callback_data = data
                        data = cd["text"]
                        flag = True
                        break
                if flag == True:
                    break

            # сохраняем chat_id если он не сохранен или изменился
            chat_id = update_data['callback_query']['message']['chat']['id']
            message_id = update_data['callback_query']['message']['message_id']
            ad_group = self.db.getUser_byChatId("ad_group", chat_id)
            if ad_group == "god":
                action.commands(data, chat_id, message_id, self.db, callback_data)
            elif ad_group=="teacher":
                teacherAction.commands(data, chat_id, message_id, self.db, callback_data)

# # каждый день с 8 утра начинает проверять не проведенные группы      
class CheckThread(Thread):
    def __init__(self):
        super().__init__()
        self.savings=Savings()
        self.db=DB()
        
    def run(self):
        self.mcheck(self.db,self.savings)
        
    def mcheck(self,db,savings):
        try:
            date_old1=datetime.now()
            date_old2=date_old1
            date_old3=date_old2
            update_notify="False"
            is_notifyW=False
            notify_groups=[]
            koef=2
            koef=10
            while True:
                time.sleep(60/koef)
                date_new = datetime.now()
                delta1 = date_new - date_old1
                delta2 = date_new - date_old2
                delta3 = date_new - date_old3
                # каждые 5 минут делаем проверку отмечены ли группы
                if (delta1.seconds/60>=30):
                # if (delta1.seconds/60>=1/6):
                    date_old1=date_new
                    # если сейчас 8 часов утра или больше, но меньше 8 вечера
                    if (int(date_new.strftime('%H'))>=8) and (int(date_new.strftime('%H'))<20):
                    # if (delta1.seconds/60>=1/koef):
                        weekday=datetime.today().strftime('%a')
                        hour=datetime.today().strftime('%H')
                        minute=datetime.today().strftime('%M')
                        ngs,date_group=db.get_accomp_group(weekday,hour,minute)
                        mas=[]
                        if ngs!=[]:
                            for i in range(len(ngs)):
                                # смотрим кто ответственен за группу, им и высылаем уведомление
                                chat_ids=db.get_chatId_fromGroup(ngs[i])

                                if chat_ids!=None:
                                    # проверяем есть ли в этой группе дети
                                    pupil_group = db.pupil_group(ngs[i])
                                    if pupil_group != []:
                                        mas.append(ngs[i])
                            ngs=mas
                            # если есть дети в группе и есть привязка к преподавателю
                            if ngs!=[]:
                                
                                savings.stage = "group_accomp"
                                savings.my_date = date_group[0]
                                action.names_group = ngs
                                for chat_id in chat_ids:
                                    chat_id=chat_id[0]
                                    savings.update(chat_id,db,action.sit)
                                    savings.reset()
                                    keyb_in=action.my_btn.yes_no()
                                    answer=f"Занятие в группе {ngs[0]} вчера было?"
                                    action.bot.send_message(chat_id,answer,keyb_in.assign())
                # # отработки каждую неделю
                # elif (delta2.seconds/60)>=60*24*7:
                    # # если сейчас 8 часов утра или больше, но меньше 8 вечера
                    # if (int(date_new.strftime('%H'))>=8) and (int(date_new.strftime('%H'))<20):
                        # date_old2=date_new
                        # pupils=db.get_pupils_needw("names")
                        # if pupils!=None:
                            # chat_ids = db.get_chatId("admin","chat_id")
                            # if chat_ids!=None:
                                # for chat_id in chat_ids:
                                    # answer = f"{len(pupils)} ученик(ов) не отработал(и) занятия"
                                    # action.bot.send_message(chat_id, answer)
                
                # проверка напоминания занятия каждые 5 минут
                # elif (delta3.seconds/60)>=5:
                elif (delta3.seconds/60)>=1/10:
                    date_old3=date_new
                    # в час ночи один раз формируется 
                    # список из групп и отработок которые будут сегодня
                    # self.send_notify_group(db,date_new)
                    # self.send_notify_workout(db,date_new)
                    
                    
        except:
            print(traceback.format_exc())
    
    def send_notify_workout(self,db,date_new):
        update_notify=db.get_notifyFlag("workouts")
        if update_notify==None:
            update_notify="False"
            
        if int(date_new.strftime('%H'))==19 and update_notify=="False":
            notify_workouts=db.list_workout()
            update_notify="True"
            
            db.save_notifyGroups(notify_workouts,update_notify,"workouts")
        elif int(date_new.strftime('%H'))==2 and update_notify=="True":
            update_notify="False"
            db.save_notifyGroups(None,update_notify,"workouts")
        
        # получаем сохраненные группы из бд
        notify_workouts=db.get_notifyGroups("workouts")
        ###        
        if notify_workouts!=[] and notify_workouts!=None:
            
            # проходимся по группам в списке
            for name_workout in notify_workouts:
                
                # z-занятие
                # n-сейчас
                new_name=sit.searchWord(name_workout," ")
                ztime=sit.searchWord(new_name[1],":")
                zh=int(ztime[0])
                zm=int(ztime[1])
                
                nh=datetime.today().strftime('%H')
                nm=datetime.today().strftime('%M')
                
                d0=datetime(1,1,1,hour=int(nh),minute=int(nm))
                d1=datetime(1,1,1,hour=zh,minute=zm)
                delta=d1-d0
                # если времени до занятия осталось меньш 90 минут но больше нуля минут
                if delta.seconds/60<90 and delta.days>=0:
                    chat_ids=db.get_chatId_fromWorkout(name_workout)
                    if chat_ids!=None:
                        for chat_id in chat_ids:
                            chat_id=chat_id[0]
                            answer = f"Напоминание\nВ {zh}:{zm} будет отработка"
                            action.bot.send_message(chat_id, answer) 
                    # удаляем группу из списка
                    notify_workouts.remove(name_workout)
                    # обновляем список групп в бд
                    db.save_notifyGroups(notify_workouts,update_notify,"workouts")
                    ###
                    break
                elif delta.days<0:
                    # удаляем группу из списка
                    notify_workouts.remove(name_workout)
                    # обновляем список групп в бд
                    db.save_notifyGroups(notify_workouts,update_notify,"workouts")
                    ###
                    break
            
    
    def send_notify_group(self,db,date_new):
        update_notify=db.get_notifyFlag("groups")
        if update_notify==None:
            update_notify="False"
        if int(date_new.strftime('%H'))==1 and update_notify=="False":
            notify_groups=db.list_group()
            new_ngs=[]
            for name_group in notify_groups:
                name_group=name_group[0]
                zday=db.options_group(name_group, "day")
                nday=datetime.today().strftime('%a')
                if nday==zday:
                    new_ngs.append(name_group)
            notify_groups=new_ngs
            # сохраняем список групп и флаг в бд
            update_notify="True"
            db.save_notifyGroups(notify_groups,update_notify,"groups")
            ###
        elif int(date_new.strftime('%H'))==2 and update_notify=="True":
            update_notify="False"
            # сохраняем флаг в бд
            db.save_notifyGroups(None,update_notify,"groups")
            
        # получаем сохраненные группы из бд
        notify_groups=db.get_notifyGroups("groups")
        ###
        if notify_groups!=[]:
            # проходимся по группам в списке
            for name_group in notify_groups:
                # z-занятие
                # n-сейчас
                ztime=db.options_group(name_group, "time")
                ztime=action.sit.searchWord(ztime,":")
                zh=int(ztime[0])
                zm=int(ztime[1])
                
                nh=datetime.today().strftime('%H')
                nm=datetime.today().strftime('%M')
                
                d0=datetime(1,1,1,hour=int(nh),minute=int(nm))
                d1=datetime(1,1,1,hour=zh,minute=zm)
                delta=d1-d0
                
                # если времени до занятия осталось меньш 90 минут но больше нуля минут
                if delta.seconds/60<90 and delta.days>=0:
                    
                    name_pupils=db.get_withoutPayPupil(name_group)
                    
                    chat_ids=db.get_chatId_fromGroup(name_group)
                    
                    if zm<=10:
                            zm="0"+str(zm)
                            
                    for chat_id in chat_ids:
                        chat_id=chat_id[0]

                        answer = f"Напоминание\nВ {zh}:{zm} будет занятие в группе {name_group}"
                        action.bot.send_message(chat_id, answer)
                        
                        if name_pupils!=None:
                            answer = f"Напомнить об оплате:\n"
                            for np in name_pupils:
                                answer+=f"{np}\n"
                            action.bot.send_message(chat_id, answer)
                        
                            
                    # удаляем группу из списка
                    notify_groups.remove(name_group)
                    # обновляем список групп в бд
                    db.save_notifyGroups(notify_groups,update_notify,"groups")
                    ###
                    break
                elif delta.days<0:
                    # удаляем группу из списка
                    notify_groups.remove(name_group)
                    # обновляем список групп в бд
                    db.save_notifyGroups(notify_workouts,update_notify,"workouts")
                    ###
                    break

class WebhookServer(object):
    def __init__(self):
        global action
        global teacherAction
        
        locale.setlocale(locale.LC_ALL, 'ru_RU.UTF-8')
        self.myBot=BotFather(cfg.token)
        cherrypy.engine.subscribe('start', self.start)
        cherrypy.engine.subscribe('stop', self.stop)
        action=Action(myBot)
        teacherAction=TeacherAction(myBot)
        check=CheckThread()
        check.start()
        
        # db=DB()
        # savings=Savings()
        # thread2=Thread(target=checkThread,args=(db,))
        # thread2.start()
        
    @cherrypy.expose
    def index(self):
        content = ""
        if 'content-length' in cherrypy.request.headers and \
           'content-type' in cherrypy.request.headers and \
           cherrypy.request.headers['content-type'] == 'application/json':
            length = int(cherrypy.request.headers['content-length'])
            json_string = cherrypy.request.body.read(length).decode("utf-8")
            update_data = json.loads(json_string)
            print(f"Получен запрос, запускаем поток")  # лог
            def process():
                try:
                    handler.update(update_data)
                    print("Обработка завершена")
                except Exception as e:
                    print(f"Ошибка в потоке: {traceback.format_exc()}")
            threading.Thread(target=process).start()
        else:
            print("Не JSON запрос")
        return content

    
    def start(self):
        self.running = True

    def stop(self):
        resp=myBot.delete_webhook(cfg.WEBHOOK_URL_BASE+cfg.WEBHOOK_URL_PATH)
        print(resp)
            
#cherrypy.config.update({
#    'server.socket_host': cfg.WEBHOOK_LISTEN,
#    'server.socket_port': cfg.WEBHOOK_PORT,
#    'server.ssl_module': 'builtin',
#    'server.ssl_certificate': cfg.WEBHOOK_SSL_CERT,
#    'server.ssl_private_key': cfg.WEBHOOK_SSL_PRIV
#})

#cherrypy.config.update({
#    'server.socket_host': cfg.WEBHOOK_LISTEN,   # '127.0.0.1'
#    'server.socket_port': cfg.WEBHOOK_PORT,     # 8443
#})

cherrypy.config.update({
    'server.socket_host': cfg.WEBHOOK_LISTEN,
    'server.socket_port': cfg.WEBHOOK_PORT,
    'server.thread_pool': 10,   # 10 одновременных запросов
})

#if __name__=='__main__':
#    global myBot
#    myBot=BotFather(cfg.token)
#    handler=Handler()
#    resp=myBot.delete_webhook(cfg.WEBHOOK_URL_BASE+cfg.WEBHOOK_URL_PATH)
#    print(resp)
#    time.sleep(1)
#    resp=myBot.set_webhook(cfg.WEBHOOK_URL_BASE+cfg.WEBHOOK_URL_PATH)
#    print(resp)
#    time.sleep(1)
#    cherrypy.quickstart(WebhookServer(), cfg.WEBHOOK_URL_PATH, {'/': {}})
#


if __name__ == '__main__':
    # Инициализация глобальных объектов
    global myBot, handler, action, teacherAction
    
    myBot = BotFather(cfg.token)
    handler = Handler()
    
    # Инициализация action и teacherAction (раньше это делалось в WebhookServer)
    locale.setlocale(locale.LC_ALL, 'ru_RU.UTF-8')
    action = Action(myBot)
    teacherAction = TeacherAction(myBot)
    
    # Запуск фонового потока CheckThread (для напоминаний и проверок)
    check = CheckThread()
    check.start()
    
    # Удаляем предыдущий вебхук, если он был
    myBot.delete_webhook(cfg.WEBHOOK_URL_BASE + cfg.WEBHOOK_URL_PATH)
    print("Webhook deleted (if existed). Starting polling...")
    
    # Polling loop
    last_update_id = 0
    print("Бот запущен в режиме polling. Ожидание сообщений...")
    
    while True:
        try:
            # Запрашиваем обновления, начиная с last_update_id+1
            url = f"https://api.telegram.org/bot{cfg.token}/getUpdates"
            params = {
                'offset': last_update_id + 1,
                'timeout': 30,  # long polling: ждём до 30 секунд
                'allowed_updates': ['message', 'callback_query']  # только нужные типы
            }
            resp = requests.get(url, params=params, timeout=35)
            data = resp.json()
            
            if not data.get('ok'):
                print(f"Ошибка от Telegram API: {data}")
                time.sleep(5)
                continue
            
            for update in data.get('result', []):
                last_update_id = update['update_id']
                # Передаём обновление в ваш обработчик
                handler.update(update)
            
        except requests.exceptions.Timeout:
            # Таймаут запроса — нормально, продолжаем
            continue
        except Exception as e:
            print(f"Ошибка в polling цикле: {e}")
            traceback.print_exc()
            time.sleep(5)  # пауза перед повтором
