class Notification:
    def send(self):
        print("Sending notification")


class EmailNotification(Notification):
    def send(self):
        print("Sending Email Notification")


class SMSNotification(Notification):
    def send(self):
        print("Sending SMS Notification")


notifications = [
    Notification(),
    EmailNotification(),
    SMSNotification(),
    EmailNotification()
]

for notification in notifications:
    notification.send()