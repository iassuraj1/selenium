from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("http://127.0.0.1:5500/python/selenium/form.html")

element1 = driver.find_elements(By.TAG_NAME , "input")
print(element1)
print(len(element1))