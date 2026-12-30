class login:
    un= "id","user_name"
    pwd="id","password"
    login="id","login-button"
    def __init__(self,driver):
        self.driver = driver

    def enter_username(self):
        self.driver.find_element(*login.un).send_keys(u)

    def enter_password(self):
        self.driver.find_element(login.pwd).send_keys(p)


    def click_login(self):
        self.driver.find_element(*login.login).click()


