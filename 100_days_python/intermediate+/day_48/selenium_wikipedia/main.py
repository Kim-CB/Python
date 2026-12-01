from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://pt.wikipedia.org/wiki/Wikip%C3%A9dia:P%C3%A1gina_principal")
driver.maximize_window()

number_asked = driver.find_element(By.XPATH, '/html/body/div[3]/div/div[3]/main/div[3]/div[2]/div[1]/section/div[1]/div/div[1]/table/tbody/tr/td[2]/div/p/b[1]').text
articles = driver.find_element(By.XPATH, '/html/body/div[3]/div/div[3]/main/div[3]/div[2]/div[1]/section/div[1]/div/div[1]/table/tbody/tr/td[2]/div/p/a[1]')

# Finding element by the Link Text
link_text = driver.find_element(By.LINK_TEXT, value="Eurásia")
# link_text.click()

# Find the "Search" <input> by Name
search = driver.find_element(By.NAME, value="search")
# Sending keyboard input to Selenium 
search.send_keys("Python")
search.send_keys(Keys.ENTER)

# driver.close()