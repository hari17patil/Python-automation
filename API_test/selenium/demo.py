from selenium import webdriver
import time

driver= webdriver.Chrome()
driver.get("https://www.bing.com/search?q=google&gs_lcrp=EgRlZGdlKgcIBBBFGMIDMgcIABAAGOoCMgcIARAuGOoCMgcIAhAuGOoCMgcIAxAuGOoCMgcIBBBFGMIDMgcIBRBFGMIDMgcIBhBFGMIDMgcIBxBFGMID0gEIMzQyNGowajmoAgiwAgE&FORM=ANAB01&PC=U531")
driver.maximize_window()
time.sleep(2)
print(driver.title)
print(driver.current_url)