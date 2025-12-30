from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()

#driver.get("https://selectorshub.com/xpath-practice-page/")
driver.get("https://money.rediff.com/sectors")
driver.maximize_window()
time.sleep(2)

#self syntax: //tagname[attriibute=value]/self::tagname
#txt=driver.find_element(By.XPATH,"//a[contains(text(),'Garry.White')]//self::a").text
#print(txt)#Garry.White

#parent syntax: //tagname[attriibute=value]/parent::tagname
#txt=driver.find_element(By.XPATH,"//a[contains(text(),'Garry.White')]/parent::td").text
#print(txt)#Garry.White becoz td does not contains any attribute

#child syntax: //tagname[attriibute=value]/child::tagname
#child=driver.find_elements(By.XPATH,"//a[contains(text(),'Garry.White')]/ancestor::tr/child::td[2]")
#print(len(child))#1

#acestor syntax: //tagname[attriibute=value]/ancestor::tagname
#txt=driver.find_element(By.XPATH,"//a[contains(text(),'BSE PSU')]/ancestor::tr").text
#print(txt)#BSE PSU 19915.01 20097.39 +182.38 +0.92 View

#Descendant //tagname[attriibute=value]/descendant::tagname
#txt=driver.find_elements(By.XPATH,"//a[contains(text(),'BSE PSU')]/ancestor::tr/descendant::*")
#print(len(txt))
#print(txt)


#following //tagname[attriibute=value]/following::tagname
#txt=driver.find_elements(By.XPATH,"//a[contains(text(),'BSE PSU')]/ancestor::tr/following::*")
#print(len(txt))#405
#print(txt)data of 405


#following-sibling //tagname[attriibute=value]/following-sbling::[attribute=val]
#txt=driver.find_elements(By.XPATH,"//a[contains(text(),'BSE PSU')]/ancestor::tr/following-sibling::tr")
#print(len(txt))#0
#txt=driver.find_elements(By.XPATH,"//a[contains(text(),'BSE PSU')]/ancestor::tr/following-sibling::*")
#print(len(txt))#13

#preceding
#txt=driver.find_elements(By.XPATH,"//a[contains(text(),'BSE PSU')]/ancestor::tr/preceding::*")
#print(len(txt))#268

#preceding-sibling
txt=driver.find_elements(By.XPATH,"//a[contains(text(),'BSE PSU')]/ancestor::tr/preceding-sibling::*")
print(len(txt))#9