import requests
import op_sys.config as cfg


class BotFather:
    def __init__(self, token):
        self.url = f"https://api.telegram.org/bot{token}/"

#    def set_webhook(self, url):
#        method = 'setWebhook'
#        cert_file = {'certificate': open(cfg.WEBHOOK_SSL_CERT, 'rb')}
#        params = {'url': 'https://' + url}
#        resp = requests.post(self.url + method, data=params, files=cert_file)
#        resp = resp.json()
#        return resp
    def set_webhook(self, url):
        method = 'setWebhook'
        # url уже полный (например, "https://mrrob.ru/mrrobbot_11_04_2026/")
        params = {'url': url}
        resp = requests.post(self.url + method, data=params)
        resp = resp.json()
        return resp

    def get_webhook_info(self):
        method = 'getWebhookInfo'
        resp = requests.post(self.url + method)
        resp = resp.json()
        return resp

#    def delete_webhook(self, url):
#        method = 'deleteWebhook'
#        params = {'url': 'https://' + url}
#        resp = requests.post(self.url + method, json=params)
#        resp = resp.json()
#        return resp
    def delete_webhook(self, url):
        method = 'deleteWebhook'
        params = {'url': url}   # url уже полный
        resp = requests.post(self.url + method, json=params)
        resp = resp.json()
        return resp

    def send_message(self, chat_id, text, reply_markup={}):
        method = 'sendMessage'
        params = {'chat_id': chat_id, 'text': text, 'reply_markup': reply_markup}
        response = requests.post(self.url + method, json=params)
        return response
    
    # def send_photo(self,chat_id,photo):
        # method = 'sendPhoto'
        # params = {'chat_id': chat_id, 'photo': photo}
        # response = requests.post(self.url + method, json=params)
        # return response.json()
    
    def send_photo(self,chat_id,photo):
        method = 'sendPhoto'
        params = {'chat_id': chat_id}
        files = {'photo': photo}
        response = requests.post(self.url + method, data=params,files=files)
        return response.json()
    
    # def send_photo(self,chat_id,photo):
        # files = {'photo': photo}
        # response=requests.post(self.url+f"/sendPhoto?chat_id={chat_id}", files=files)
        # print(response)
        # return response.json()
        
    def send_document(self,chat_id,document):
        method = 'sendDocument'
        params = {'chat_id': chat_id}
        files = {'document': document}
        response = requests.post(self.url + method, json=params,files=files)
        return response
    
    # def send_document(self,chat_id,document):
        # method = 'sendDocument'
        # params = {'chat_id': chat_id, 'document': document}
        # response = requests.post(self.url + method, json=params)
        # return response.json()
    
    def get_file(self,file_id):
        method = 'getFile'
        params = {'file_id': file_id}
        response = requests.post(self.url + method, json=params)
        return response.json()

    def update_message(self, chat_id, message_id, text, reply_markup={}):
        method = 'editMessageText'
        params = {'chat_id': chat_id, 'message_id': message_id, 'text': text, 'reply_markup': reply_markup}
        response = requests.post(self.url + method, json=params)
        return response

    def update_replyMarkup(self, chat_id, message_id, reply_markup={}):
        method = 'editMessageReplyMarkup'
        params = {'chat_id': chat_id, 'message_id': message_id, 'reply_markup': reply_markup}
        response = requests.post(self.url + method, json=params)
        return response

    def delete_message(self, chat_id, message_id):
        method = 'deleteMessage'
        params = {'chat_id': chat_id, 'message_id': message_id}
        response = requests.post(self.url + method, json=params)
        return response