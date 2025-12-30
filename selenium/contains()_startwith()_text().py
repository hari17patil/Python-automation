from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common .by import By
import time

driver=webdriver.Chrome()
driver.get("https://demo.nopcommerce.com/")

driver.maximize_window()
time.sleep(2)

#contains(tagname, "substring")
#driver.find_element(By.XPATH,"//input[contains(@id, 'small-searchterms')]").send_keys("Hp laptop")
#driver.find_element(By.XPATH,"//button[contains(@class,'button-1 search-box-button')]").click()

#starts-with(tagname,"starting_string")
driver.find_element(By.XPATH,"//*[starts-with(@name, 'q')]").send_keys("Hp laptop")
driver.find_element(By.XPATH,"//button[starts-with(@type,'submit')]").click()


#text()="text"
driver.find_element(By.XPATH,"//a[text()='Register']").click()
time.sleep(3)