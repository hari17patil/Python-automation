from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()

driver.get("https://demo.nopcommerce.com/")

driver.find_element(By.XPATH,"//*[@id='small-searchterms' or @class='search-box-text ui-autocomplete-input']").send_keys("Hp laptop")
driver.find_element(By.XPATH,"//button[@type='submit' or @class='button-1 search-box-button']").click()
time.sleep(3)