from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
query="laptop"
for i in range(1,21):
    driver.get(f"https://www.amazon.in/s?k={query}&page={i}&crid=3KVI1N2XR4UT&sprefix={query}%2Caps%2C277&ref=nb_sb_noss_2")
    elems = driver.find_elements(By.CLASS_NAME, "puis-card-container")
    print(f"{len(elems)}-items found")
    for elem in elems:
        d = elem.get_attribute('outerHTML')
        with open(f"scraping/data/amazon_{query}_{i}.html","a",encoding="utf-8") as f:
            f.write(d)
            f.write("\n\n")
    # print(elem.text))

    time.sleep(3)   
driver.close()