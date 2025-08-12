# main.py

from selenium import webdriver
from config import USERNAME, PASSWORD, JOB_TITLE, LOCATION
from login import login
from search_and_apply import search_jobs, apply_for_jobs
import time

def main():
    driver = webdriver.Chrome()  # Make sure you have the ChromeDriver installed and in your PATH

    try:
        login(driver, USERNAME, PASSWORD)
        
        # Perform job search
        search_jobs(driver, JOB_TITLE, LOCATION)
        
        # Apply for jobs
        apply_for_jobs(driver)
        
        # Add an indefinite loop to keep the browser open
        print("Keeping the browser open. Press Ctrl+C to exit.")
        while True:
            time.sleep(1)
    finally:
        driver.quit()

if __name__ == '__main__':
    main()
