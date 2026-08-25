from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def run_test(browser_name):
    print(f"\n--- Running test on {browser_name} ---")

    if browser_name == "Chrome":
        driver = webdriver.Chrome()
    elif browser_name == "Firefox":
        driver = webdriver.Firefox()
    elif browser_name == "Edge":
        driver = webdriver.Edge()

    driver.implicitly_wait(10)
    driver.maximize_window()

    start_time = time.time()
    driver.get("https://www.saucedemo.com")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    time.sleep(2)

    title = driver.title
    print(f"{browser_name} - Page Title:", title)

    try:
        logo = driver.find_element(By.CLASS_NAME, "app_logo")
        if logo.is_displayed():
            print(f"{browser_name} - Test Passed - Assertion Successful")
    except:
        print(f"{browser_name} - Test Failed")

    end_time = time.time()
    print(f"{browser_name} - Time Taken: {round(end_time - start_time, 2)} seconds")

    # Extra wait for screenshot - window will stay on screen
    print(f"{browser_name} - Window open for screenshot, waiting 4 seconds...")
    time.sleep(4)

    driver.quit()

run_test("Chrome")
run_test("Firefox")
run_test("Edge")
print("\nAll browser tests completed!")