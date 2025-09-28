from db_config import Message

def create_message():  
    message = Message(user="Bob", content="hello Tom!")
    message.save()

    Message.create(user="Tom", content="hello Bob!")


if __name__ == "__main__":
    create_message()

