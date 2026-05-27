from selenium import webdriver
from selenium.webdriver.common.by import By
import time

USERNAME = "YOUR_BROWSERSTACK_USERNAME"
ACCESS_KEY = "YOUR_BROWSERSTACK_ACCESS_KEY"

URL = f"https://{USERNAME}:{ACCESS_KEY}@hub-cloud.browserstack.com/wd/hub"

browsers = [
    {
        "browserName": "Chrome",
        "browserVersion": "latest",
        "os": "Windows",
        "osVersion": "11"
    },
    {
        "browserName": "Firefox",
        "browserVersion": "latest",
        "os": "Windows",
        "osVersion": "11"
    },
    {
        "browserName": "Edge",
        "browserVersion": "latest",
        "os": "Windows",
        "osVersion": "11"
    }
]

for caps in browsers:

    print(f"\nRunning Test on {caps['browserName']}")

    options = webdriver.ChromeOptions()

    options.set_capability("browserName", caps["browserName"])
    options.set_capability("browserVersion", caps["browserVersion"])

    bstack_options = {
        "os": caps["os"],
        "osVersion": caps["osVersion"],
        "sessionName": f"{caps['browserName']} Login Test"
    }

    options.set_capability("bstack:options", bstack_options)

    driver = webdriver.Remote(
        command_executor=URL,
        options=options
    )

    driver.get("https://www.saucedemo.com/")

    time.sleep(2)

    username = driver.find_element(By.ID, "user-name")
    password = driver.find_element(By.ID, "password")

    username.send_keys("standard_user")
    password.send_keys("secret_sauce")

    driver.find_element(By.ID, "login-button").click()

    time.sleep(3)

    current_url = driver.current_url

    if "inventory" in current_url:
        print("✅ Login Successful")
    else:
        print("❌ Login Failed")

    driver.quit()

print("\nAll Tests Completed")