# search_and_apply.py

import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def search_jobs(driver, job_title, location):
    try:
        # Click on the search bar placeholder
        search_placeholder = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, 'nI-gNb-sb__placeholder'))
        )
        search_placeholder.click()
        print("Clicked on the search bar placeholder")

        # Wait for the actual search input to be available
        search_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'body > div.nI-gNb-header > div.nI-gNb-header__wrapper > div.nI-gNb-search-bar > div > div > div.nI-gNb-sb__keywords > div > div > div > input'))  # replace 'search-bar' with actual class name if different
        )
        search_input.clear()
        search_input.send_keys(job_title)
        print(f"Entered job title: {job_title}")

        # Wait for the location bar to be available and click on its placeholder
        location_placeholder = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'body > div.nI-gNb-header > div.nI-gNb-header__wrapper > div.nI-gNb-search-bar > div > div > div.nI-gNb-sb__locations > div'))
        )
        location_placeholder.click()
        print("Clicked on the location bar placeholder")

        # Wait for the actual location input to be available
        location_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'body > div.nI-gNb-header > div.nI-gNb-header__wrapper > div.nI-gNb-search-bar > div > div > div.nI-gNb-sb__locations > div > div > div > input'))  # replace 'location-bar' with actual class name if different
        )
        location_input.clear()
        location_input.send_keys(location)
        
        # Click on the search button
        search_button = driver.find_element(By.CSS_SELECTOR, 'body > div.nI-gNb-header > div.nI-gNb-header__wrapper > div.nI-gNb-search-bar > div > button > span.ni-gnb-icn.ni-gnb-icn-search')  # replace 'search-btn' with actual class name if different
        search_button.click()
        print("Clicked search button")

        # Wait for the job listings to load
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, 'jobTuple bgWhite br4 mb-8'))  # replace with actual class name if different
        )
        print("Search completed and job listings loaded.")
    except Exception as e:
        print(f"Error in search_jobs: {e}")

def apply_for_jobs(driver):
    # Continuously find and apply to job listings until there are none left on the page
    page_number = 1
    while True:
        print(f"Fetching job listings from page {page_number}...")
        # Find all job listings
        job_cards = driver.find_elements(By.CLASS_NAME, 'srp-jobtuple-wrapper')

        if not job_cards:
            print("No more jobs found.")
            break
        print(f"Found {len(job_cards)} job listings on page {page_number}:")
        for job in job_cards:
            try:
                # Click on the job title to go to the job details page
                job_title = job.find_element(By.CSS_SELECTOR, '.title')
                job_title.click()

                # Wait for the new tab to open and switch to it
                WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))
                driver.switch_to.window(driver.window_handles[1])

                try:
                    apply_on_company_site = driver.find_elements(By.XPATH, '//*[@id="company-site-button"]')
                    if apply_on_company_site:
                        print("Redirected to company site. Returning to job list.")
                        driver.close()
                        driver.switch_to.window(driver.window_handles[0])
                        break
                    
                    # Check if the job is already applied
                    applied_check = driver.find_elements(By.CSS_SELECTOR, '#already-applied')
                    if not applied_check:
                        # Wait for the Apply button to be available and click it
                        apply_button = WebDriverWait(driver, 10).until(
                            EC.presence_of_element_located((By.XPATH, '//*[@id="apply-button"]'))
                        )
                        apply_button.click()
                        print("Applied to job successfully.")
                    else:
                        print("Job already applied.")

                except Exception as e:
                    print(f"Could not apply to job: {e}")

                finally:
                    # Close the new tab and switch back to the original tab
                    driver.close()
                    driver.switch_to.window(driver.window_handles[0])

            except Exception as e:
                print(f"Could not process job: {e}")

        # After processing all jobs on the current page, try to go to the next page
        try:
            next_page_button = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, '//*[@class="pagination"]//a[@title="Next"]'))
            )
            next_page_button.click()
            # Wait for the next page to load and display job listings
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, 'jobTuple'))
            )
        except Exception as e:
            print("No more pages or error in navigation:", e)
            break



