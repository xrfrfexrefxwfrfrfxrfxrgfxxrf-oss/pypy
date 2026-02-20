import requests
import time
import random

# Proxy details
PROXY_IP = "198.105.121.200"
PROXY_PORT = 6462
PROXY_USERNAME = "mvtzaapw"
PROXY_PASSWORD = "zyqqe06ha67w"

# Target URL
TARGET_URL = "https://guns.lol/gqt"

# Authentication details for the target site (if needed)
AUTH = (PROXY_USERNAME, PROXY_PASSWORD)

# Proxy configuration
proxies = {
    "http": f"http://{PROXY_USERNAME}:{PROXY_PASSWORD}@{PROXY_IP}:{PROXY_PORT}",
    "https": f"http://{PROXY_USERNAME}:{PROXY_PASSWORD}@{PROXY_IP}:{PROXY_PORT}",
}

def visit_site():
    try:
        response = requests.get(TARGET_URL, proxies=proxies, auth=AUTH, timeout=10)
        if response.status_code == 200:
            print(f"Successfully visited {TARGET_URL} using proxy {PROXY_IP}:{PROXY_PORT}")
        else:
            print(f"Failed to visit {TARGET_URL}. Status code: {response.status_code}")
    except requests.RequestException as e:
        print(f"Request failed: {e}")

while True:
    visit_site()
    # Wait for a random time between 1 to 5 seconds before the next visit
    time.sleep(random.uniform(1, 5))
