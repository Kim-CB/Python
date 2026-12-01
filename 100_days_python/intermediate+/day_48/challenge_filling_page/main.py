from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://appbrewery.github.io/fake-newsletter-signup/")
driver.maximize_window()

name = driver.find_element(By.NAME, value="fName")
name.send_keys("Kim Carvalho")
last_name = driver.find_element(By.NAME, value="lName")
last_name.send_keys("Buonocore")
email_address = driver.find_element(By.NAME, value="email")
email_address.send_keys("kim.carvalho@example.com")
submit_button = driver.find_element(By.TAG_NAME, "button")
submit_button.click()