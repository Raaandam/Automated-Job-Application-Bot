# main.py

from selenium import webdriver
from login import login
import time
from config import USERNAME, PASSWORD, job_title
from Search import search_jobs
from Search import apply_jobs

def main():
    driver = webdriver.Chrome()  # Make sure you have the ChromeDriver installed and in your PATH

    try:
        login(driver, USERNAME, PASSWORD)

        search_jobs(driver, job_title)

        apply_jobs(driver)

        
        # Add an indefinite loop to keep the browser open
        print("Keeping the browser open. Press Ctrl+C to exit.")
        while True:
            time.sleep(1)
    finally:
        driver.quit()

if __name__ == '__main__':
    main()
