from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver=webdriver.Chrome()
driver.get("https://selectorshub.com/xpath-practice-page/")

#MAXIMIXZE window
driver.maximize_window()

#Name locator
driver.find_element(By.NAME,"email").send_keys("Harish@xyz.com")

#Id locator
driver.find_element(By.ID,"pass").send_keys("Harry@1")
driver.find_element(By.NAME,"company").send_keys("Apexon")
driver.find_element(By.NAME,"mobile number").send_keys("1234567890")

#Link_text locator
wait = WebDriverWait(driver, 10)

element = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "DownLoad Link")))
#element=driver.find_element(By.LINK_TEXT,"DownLoad Link")
driver.execute_script("arguments[0].scrollIntoView(true);", element)
driver.execute_script("arguments[0].scrollIntoView(true);", element)
element.click()

#driver.find_element(By.PARTIAL_LINK_TEXT," SelectorsHub").click()

