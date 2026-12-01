from time import sleep, time

from selenium import webdriver
from selenium.webdriver.common.by import By

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)

driver.get("https://ozh.github.io/cookieclicker/")
driver.maximize_window()

sleep(2)
driver.find_element(By.ID, value="langSelect-EN").click()
sleep(1)
driver.find_element(By.XPATH, value="/html/body/div[1]/div/a[1]").click()


cookie = driver.find_element(By.ID, "bigCookie")

products_ = [f"product{n}" for n in range(20)]

upgrade_interval = 5
upgrades_checks = time() + upgrade_interval

tempo_para_parar = time() + 300


while True:
    
    cookie.click()
    if (time() - upgrades_checks) >= 0:
        products = driver.find_elements(By.CSS_SELECTOR, value="#products .product.unlocked.enabled")
        print(products)


        if products:
            melhor_produto = products[-1]
            melhor_produto.click()

        upgrades_time = time() + upgrade_interval
        print(upgrades_time)

        if time() >= tempo_para_parar:
            break

        # for product in reversed(products_):
        #     try:
        #         melhor_produto = driver.find_element(By.ID, value=product)

        #         element_class = melhor_produto.get_attribute("class").split()[2]

        #     except:
        #         cookie.click()
        #     else:
        #         if element_class == "enabled":
        #             melhor_produto.click()
        #             break
print(driver.find_element(By.XPATH, "//*[@id='cookies']/div").text)

driver.quit()
