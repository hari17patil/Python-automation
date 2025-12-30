from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()

driver.get("https://demo.nopcommerce.com/")
time.sleep(3)
#here we have added sleep(3) becoz elemnet are need to load for locate

driver.find_element(By.XPATH,"//*[@id='small-searchterms' and @class='search-box-text ui-autocomplete-input']").send_keys("Hp laptop")
driver.find_element(By.XPATH,"//button[@type='submit' and @class='button-1 search-box-button']").click()
#another way
#//*[@id="small-search-box-form"]/button
time.sleep(3)