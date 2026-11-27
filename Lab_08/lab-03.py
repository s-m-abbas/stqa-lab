from selenium import webdriver
from selenium.webdriver.common.by import By
import time 

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")

alert_button = driver.find_element(By.ID, "confirmButton")

alert_button.click()
time.sleep(9)

alert = driver.switch_to.alert

print("Alert text:", alert.text)

alert.accept()

print("Alert accepted.")

driver.quit()
