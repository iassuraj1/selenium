from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("http://127.0.0.1:5500/python/selenium/form.html")

element1 = driver.find_element(By.NAME, "firstname")
print(element1)
print(element1.tag_name)
# print(element1.get_attribute("id"))
# print(element1.get_attribute('value'))
# print(element1.get_attribute('type'))
# print(element1.get_attribute('placeholder'))


element2 = driver.find_element(By.ID, "firstname")

element3 = driver.find_element(By.CLASS_NAME , "firstname-input" )

# print(element3.get_attribute('id'))


element4 = driver.find_element(By.TAG_NAME,"label")
# print(element4.tag_name)

# element5 = driver.find_element(By.LINK_TEXT,"Link")

# element6 = driver.find_element(By.XPATH , "input[@name='my-text']")



