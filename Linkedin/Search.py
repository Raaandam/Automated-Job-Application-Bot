import time
import keyboard
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def search_jobs(driver, job_title):
    try:
        # Wait for the search bar to be clickable
        search_bar = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, '#global-nav-search > div'))
        )
        search_bar.click()
        print("Clicked on the search bar")

        # Clear the search bar and enter the job title
        search_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, '#global-nav-typeahead > input'))  
        )
        search_input.clear()
        search_input.send_keys(job_title)
        print(f"Entered job title: {job_title}")

        # Press Enter to search
        keyboard.press_and_release('enter')

    except Exception as e:
        print(f"Error in search_jobs: {e}")

def apply_jobs(driver):
    try:
        # Locate all elements with IDs that start with "ember"
        easy_apply_buttons_xpath = "#\/IbiZxOmRpecH\/NC\+dEpgQ\=\= > div > ul.reusable-search__entity-cluster--quick-filter-action-container > li:nth-child(2)"
        print(f"Trying to find Easy Apply buttons with XPath: {easy_apply_buttons_xpath}")

        easy_apply_buttons = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, easy_apply_buttons_xpath))
        )
        
        easy_apply_buttons.click()
        

        

    except Exception as e:
        print(f"Error in click_all_easy_apply_buttons: {e}")
        # Additional debugging informati
        page_source = driver.page_source
        with open("page_source.html", "w", encoding="utf-8") as f:
            f.write(page_source)
        print("Saved the current page source to page_source.html for debugging.")


