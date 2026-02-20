import requests
import time
import random

url = "https://cookiesmovie.netlify.app"

# format: http://username:password@ip:port
proxy_url = "http://zkomftmd:hcpbbrbuxmyf@64.137.96.74:6641"

proxies = {
    "http": proxy_url,
    "https": proxy_url
}

while True:
    try:
        response = requests.get(url, proxies=proxies, timeout=10)
        print(f"Status: {response.status_code}")
    except Exception as e:
        print("Error:", e)

    delay = random.uniform(1, 4)
    print(f"Waiting {delay:.2f} seconds...")
    time.sleep(delay)
