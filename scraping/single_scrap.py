from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
query="iphone"
driver.get(f"https://www.amazon.in/s?k={query}&crid=3KVI1N2XR4UT&sprefix={query}%2Caps%2C277&ref=nb_sb_noss_2")
assert "Amazon" in driver.title
elem = driver.find_element(By.CLASS_NAME, "puis-card-container")
# print(elem.text)
print(elem.get_attribute('innerHTML'))

time.sleep(5)
driver.close()