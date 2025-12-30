from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()
#driver.get("https://demo.nopcommerce.com/")

driver.maximize_window()
time.sleep(2)
driver.get("https://demo.nopcommerce.com/register?returnUrl=%2F")

#tag and id combination tag#valueOfID or #valueofID
#driver.find_element(By.CSS_SELECTOR,"input#FirstName").send_keys("abc")
driver.find_element(By.CSS_SELECTOR,"#FirstName").send_keys("abc")

#tag and class syntax:tagname.valueofclass or .valueofclass
#driver.find_element(By.CSS_SELECTOR,"input.search-box-text").send_keys("Asus laptop")
driver.find_element(By.CSS_SELECTOR,".search-box-text").send_keys("Asus laptop")

#tag and attribute syntax:tagname[attribute="value"] or [attribute="value"]
#driver.find_element(By.CSS_SELECTOR,'input[data-val-regex="Wrong email"]').send_keys("abc")
driver.find_element(By.CSS_SELECTOR,'[data-val-regex="Wrong email"]').send_keys("abc")

#tag,class and attrubute
#syntax:- tagname.classvalue[attribute="value"] or .classvalue[attrubute="value"]\
#driver.find_element(By.NAME,'LastName').send_keys("patil")
#driver.find_element(By.CSS_SELECTOR,"input.search-box-text[autocomplete='off']").send_keys("Lanovo laptop")
driver.find_element(By.CSS_SELECTOR,".search-box-text[autocomplete='off']").send_keys("Lanovo laptop")

time.sleep(2)