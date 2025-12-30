from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()
driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()
time.sleep(2)

"""#Asolute xpath
driver.find_element(By.XPATH,"/html/body/div[6]/header/div[2]/div[2]/form/input").send_keys("Asus laptop")
driver.find_element(By.XPATH,"/html/body/div[6]/header/div[2]/div[2]/form/button").click()
time.sleep(3)"""

#Relative xapth
driver.find_element(By.XPATH,"//*[@id='small-searchterms']").send_keys("Asus laptop")
driver.find_element(By.XPATH,"//button[@class='button-1 search-box-button']").click()
time.sleep(3)