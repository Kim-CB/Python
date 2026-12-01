from selenium import webdriver
from selenium.webdriver.common.by import By

# Keeping Chrome browser open after script execution
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://www.python.org/")

# price_dollar = driver.find_element(By.CLASS_NAME, "a-price-whole")
# price_cents = driver.find_element(By.CLASS_NAME, "a-price-fraction")
# print(f"The price is {price_dollar.text}.{price_cents.text}")

# search_bar = driver.find_element(By.NAME, value="q")
# print(search_bar.get_attribute("placeholder"))
# button = driver.find_element(By.ID, value="submit")
# print(button.size)
# documentation_link = driver.find_element(By.CSS_SELECTOR, value=".documentation-widget a")
# print(documentation_link.text)
# bug_link = driver.find_element(By.XPATH, value='/html/body/div/footer/div[2]/div/ul/li[3]/a')
# print(bug_link.text)

events = {}
events_time = driver.find_elements(By.CSS_SELECTOR, value=".event-widget time")
events_name = driver.find_elements(By.CSS_SELECTOR, value=".event-widget li a")

for n in range(len(events_time)):
    events[n] = {
        "time": events_time[n].text,
        "name": events_name[n].text
    }

print(events)

driver.close()
# driver.quit()