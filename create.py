from email import message
from db_config import Message

message = Message(user="Bob", content="hello Tom!")
message.save()

Message.create(user="Tom", content="hello Bob!")

