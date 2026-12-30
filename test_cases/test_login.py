#testcase1:
#openbrowser
# Enter url
# Enter valid credentials
#Username --->valid Username
# Password ---> valid password
# Click on login buttonHo
# expected result ----> inventery page open /home page should open
# Close the browser


# from foldername .filename import function/class

from pages.loginpage import login
from time import sleep

def testcase1(sample):
    ob=login(sample)
    ob.enter_username('standers_username')
    ob.enter_password('standers_password')
    ob.click_login()
    sleep(2)
    assert sample.current_url=='',sample.save_screenshot('screenshot_framework.png')  #expected result (home page)













#testcase2:
#openbrowser
# Enter url
# Enter valid credentials
#Username --->valid Username
# Password ---> invalid password
# Click on login buttonHo
# expected result ----> Error message


#testcase3:
#openbrowser
# Enter url
# Enter valid credentials
#Username ---> invalid Username(6756$%^&**)
# Password ---> valid password
# Click on login buttonHo
# expected result ----> Error message
