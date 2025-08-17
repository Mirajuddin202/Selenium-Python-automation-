import random
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains


# Open browser
driver = webdriver.Chrome()
driver.get('http://tutorialsninja.com/demo/')
driver.maximize_window()

# phones button
phones = driver.find_element(By.XPATH, '//a[text()="Phones & PDAs"]')
phones.click()

# iphone
iphone = driver.find_element(By.XPATH, '//a[text()="iPhone"]')
iphone.click()
time.sleep(1)

# first picture
first_pic = driver.find_element(By.XPATH, '//ul[@class="thumbnails"]/li[1]')
first_pic.click()
time.sleep(2)

# next picture
next_click = driver.find_element(By.XPATH, '//button[@title="Next (Right arrow key)"]')

for i in range(0, 5):
    next_click.click()
    time.sleep(2)

# save screenshot
driver.save_screenshot('screenshot#' + str(random.randint(0, 101)) + '.png')

# close
x_button = driver.find_element(By.XPATH, '//button[@title="Close (Esc)"]')
x_button.click()
time.sleep(1)

# quantity
quantity = driver.find_element(By.ID, 'input-quantity')
quantity.clear()
quantity.send_keys('2')
time.sleep(1)

# add to cart
add_to_button = driver.find_element(By.ID, 'button-cart')
add_to_button.click()
time.sleep(3)

# laptops menu hover
laptops = driver.find_element(By.XPATH, '//a[text()="Laptops & Notebooks"]')
action = ActionChains(driver)
action.move_to_element(laptops).perform()
time.sleep(2)

laptops_2 = driver.find_element(By.XPATH, '//*[@id="menu"]/div[2]/ul/li[2]/div/a')
laptops_2.click()
time.sleep(1)

# click on HP laptop
HP = driver.find_element(By.XPATH, '//a[text()="HP LP3065"]')
HP.click()

# scroll to add-to-cart button
add_to_button_2 = driver.find_element(By.XPATH, '//button[@id="button-cart"]')
driver.execute_script("arguments[0].scrollIntoView();", add_to_button_2)
time.sleep(1)

# calendar
calendar = driver.find_element(By.XPATH, '//i[@class="fa fa-calendar"]')
calendar.click()
time.sleep(1)

next_click_calendar = driver.find_element(By.XPATH, '//th[@class="next"]')
month_year = driver.find_element(By.XPATH, '//th[@class="picker-switch"]')

# year:2022 month:december
while month_year.text != 'December 2024':
    next_click_calendar.click()
    month_year = driver.find_element(By.XPATH, '//th[@class="picker-switch"]')
time.sleep(3)

# day 31
calendar_date = driver.find_element(By.XPATH, '//td[text()="31"]')
calendar_date.click()
time.sleep(2)
# add to button
add_to_button_2.click()
time.sleep(1)

# Checkout
go_to_cart = driver.find_element(By.ID, "cart-total")
go_to_cart.click()
time.sleep(1)

checkout=driver.find_element(By.XPATH,'//p[@class="text-right"]/a[2]')
checkout.click()
time.sleep(2)
driver.save_screenshot('screenshot#' + str(random.randint(0, 101)) + '.png')

driver.close()
