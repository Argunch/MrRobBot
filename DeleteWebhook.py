from BotFather import BotFather
import op_sys.config as cfg

myBot=BotFather(cfg.token)

resp=myBot.delete_webhook(cfg.WEBHOOK_URL_BASE+cfg.WEBHOOK_URL_PATH)
print(resp)