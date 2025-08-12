# login.py

import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def login(driver, username, password):
    driver.get('https://www.naukri.com/nlogin/login')
    
    # Check if already logged in by looking for a profile icon or logout button
    try:
        profile_icon = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, '//a[@title="View Profile"]'))
        )
        print("Already logged in.")
        return
    except:
        print("Not logged in. Proceeding to log in.")

    # Add an explicit wait for the email input
    email_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, 'usernameField'))
    )
    email_input.send_keys(username)

    password_input = driver.find_element(By.ID, 'passwordField')
    password_input.send_keys(password)

    submit_button = driver.find_element(By.XPATH, '//button[text()="Login"]')
    submit_button.click()

    # Add a delay to observe the result after login
    time.sleep(10)
    print("Logged in successfully and waited for 10 seconds.")
