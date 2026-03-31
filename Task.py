import time
import os
from datetime import datetime, timedelta

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from webdriver_manager.chrome import ChromeDriverManager



URL = "https://finviz.com/screener.ashx"

INTERVAL_MINUTES = 1        # screenshot-nei interval
TOTAL_DURATION_MIN = 10     # @ndhanur tevoxutyun

BASE_FOLDER = "screenshots" #Folder vortex gtnvelu en screener@



def setup_driver(): # bacum e browser@, talis chaps@, texadrum driver@
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    return driver


def get_total_pages(driver): # gtnum e qani ej ka
    try:
        pages = driver.find_elements(By.CSS_SELECTOR, "a.screener-pages")
        if pages:
            return int(pages[-1].text)
        return 1
    except:
        return 1


def go_to_page(driver, page_number): # mtnum e mer @ntrac ej@ , gtnum hamapatasxan eji button@ ev click anum
    try:
        if page_number == 1:
            return

        page_link = driver.find_element(By.XPATH, f"//a[@class='screener-pages' and text()='{page_number}']")
        page_link.click()

        time.sleep(3)

    except Exception as e:
        print(f"Page navigation error: {e}")


def take_screenshot(driver, page_number, folder): # screenshot e anum @ntrelov miayn tvyalneri axyusak@
    try:
        wait = WebDriverWait(driver, 10)

        table = wait.until(                        #spasum e minchev axyusak@ haytnvi
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "table.screener_table")
            )
        )

        timestamp = datetime.now().strftime("%H-%M-%S")

        filename = os.path.join(
            folder, f"page_{page_number}_{timestamp}.png"
        )

        table.screenshot(filename)
        print(f"Saved: {filename}")

    except Exception as e:
        print(f"Screenshot error: {e}")


def main():

    if not os.path.exists(BASE_FOLDER):
        os.makedirs(BASE_FOLDER)


    session_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    session_folder = os.path.join(BASE_FOLDER, session_time)
    os.makedirs(session_folder)

    driver = setup_driver()
    driver.get(URL)

    time.sleep(5)

    end_time = datetime.now() + timedelta(minutes=TOTAL_DURATION_MIN) # verjnakan jamanak = nerkayis jam + mer @ntrvac (10 min)

    while datetime.now() < end_time:
        print("\n--- New cycle ---")

        total_pages = get_total_pages(driver)
        print(f"Total pages: {total_pages}")

        for page in range(1, total_pages + 1):
            go_to_page(driver, page)
            take_screenshot(driver, page, session_folder)

        print(f"Sleeping {INTERVAL_MINUTES} minutes...\n")
        time.sleep(INTERVAL_MINUTES * 60)

        driver.get(URL)
        time.sleep(5)

    driver.quit()
    print("Finished.")


if __name__ == "__main__":
    main()