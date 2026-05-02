#user program

class User():
    def __init__(self,user_id,name,mail,phone):
        self.user_id=user_id
        self.name=name
        self.mail=mail
        self.phone=phone
    
    def __str__(self):
        return f"{self.user_id} {self.name} {self.mail} {self.phone}"