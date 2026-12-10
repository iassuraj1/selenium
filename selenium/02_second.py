# from selenium import webdriver;
# from selenium.webdriver.common.by import By

# #Lunch chrome

# driver = webdriver.Chrome()

# #open website
# driver.get("https://attoemail.com")

# #get website title
# print("website title", driver.title)

# #find-textbox

# text_box = driver.find_element(By.NAME , "attoemail")
# print("text box", text_box)


import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("http://127.0.0.1:5500/python/selenium/form.html")
time.sleep(1)

title = driver.title
print(title)

current_url = driver.current_url
print(current_url)

# eg -  <input type="text" id="firstname" name="firstname" placeholder="First Name" value="firstname" required/>

textbox = driver.find_element(By.NAME ,"firstname" )
# textbox = driver.find_element(By.ID ,"firstname" )   // you can also use ID to find the element


print("textbox", textbox.tag_name)
print("textbox", textbox.get_attribute("name"))
print("textbox", textbox.get_attribute("value"))
print("textbox", textbox.get_attribute('id'))
print("textbox", textbox.get_attribute('type'))

driver.get("https://youtube.com")
time.sleep(1)

driver.back()
time.sleep(5)

driver.refresh()

driver.forward()
time.sleep(5)



driver.quit()