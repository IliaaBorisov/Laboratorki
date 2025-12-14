class UserAccount:
    def __init__(self,username , email, password):
        self.username = username
        self.__password = password
        self.email = email

    def set_password(self,new_password):
        self.__password = new_password

    def check_password(self, password):
        return password == self.__password