from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Launch the browser
driver = webdriver.Chrome()
driver.implicitly_wait(10)

driver.get("https://www.saucedemo.com")

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

time.sleep(2)  # wait for the page to load

title = driver.title
print("Page Title:", title)

try:
    logo = driver.find_element(By.CLASS_NAME, "app_logo")
    if logo.is_displayed():
        print("Login Test Passed - Assertion Successful")
except:
    print("Login Test Failed")

driver.quit()