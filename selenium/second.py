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


from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("http://127.0.0.1:5500/selenium/form.html")

title = driver.title
print(title)

textbox = driver.find_element(By.NAME ,"firstname" )
print("textbox", textbox.tag_name)

driver.quit()