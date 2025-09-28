from db_config import Message

def display_all_message():
    messages =  Message.select()
    for msg in messages:
        print(msg.id, msg.user, msg.content, msg.pud_date)

#全件データの取得

if __name__=="__main__":
    messages = Message.select()
    for msg in messages:
        print(msg.id, msg.user, msg.content, msg.pud_date)
