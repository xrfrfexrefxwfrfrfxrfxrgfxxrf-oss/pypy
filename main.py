from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import random

# Proxy details
PROXY_IP = "198.105.121.200"
PROXY_PORT = 6462
PROXY_USERNAME = "mvtzaapw"
PROXY_PASSWORD = "zyqqe06ha67w"

# Target URL
TARGET_URL = "https://guns.lol/gqt"

# Set up Chrome options
chrome_options = Options()
chrome_options.add_argument(f'--proxy-server={PROXY_IP}:{PROXY_PORT}')
chrome_options.add_argument(f'--proxy-auth={PROXY_USERNAME}:{PROXY_PASSWORD}')
chrome_options.add_argument("--headless")  # Run headless
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

# Set path to chromedriver as per your configuration
webdriver_service = ChromeService(executable_path='/path/to/chromedriver')

# Choose Chrome Browser
driver = webdriver.Chrome(service=webdriver_service, options=chrome_options)

def visit_site():
    try:
        driver.get(TARGET_URL)
        time.sleep(5)  # Wait for the page to load and CAPTCHA to appear
        print(f"Visited {TARGET_URL} using proxy {PROXY_IP}:{PROXY_PORT}")
    except Exception as e:
        print(f"Error: {e}")

while True:
    visit_site()
    # Wait for a random time between 1 to 5 seconds before the next visit
    time.sleep(random.uniform(1, 5))

# Close the browser when done
driver.quit()
