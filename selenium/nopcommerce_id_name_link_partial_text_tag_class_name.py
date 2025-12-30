from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()
driver.get("https://demo.nopcommerce.com/")

driver.maximize_window()
time.sleep(2)
#ID
driver.find_element(By.ID,"small-searchterms").send_keys("Asus Laptop")
time.sleep(3)
#link text
#driver.find_element(By.LINK_TEXT,"Register").click()
driver.find_element(By.PARTIAL_LINK_TEXT,"Reg").click()

#tagname
lenth=driver.find_elements(By.TAG_NAME,"a")
print(len(lenth))
time.sleep(3)

