import time
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains


class Testing:
    @pytest.fixture
    def test_setup(self):
        global driver
        global action

        driver = webdriver.Chrome()
        driver.get("https://practicetestautomation.com/")
        driver.maximize_window()
        driver.implicitly_wait(3)

        action = ActionChains(driver)

        yield

        time.sleep(2)
        driver.close()
        driver.quit()

        print("Successfully executed.")

    def test_nav_practice(self, test_setup):
        practice_link = driver.find_element(By.XPATH, '//*[@id="menu-item-20"]/a')
        action.move_to_element(practice_link).perform()
        time.sleep(0.5)
        practice_link.click()
        driver.implicitly_wait(2)

        assert driver.title == 'Practice | Practice Test Automation'
        driver.save_screenshot("test_nav_practice.png")

    def test_clck_login(self, test_setup):
        driver.find_element(By.XPATH, '//*[@id="menu-item-20"]/a').click()
        test_login_link = driver.find_element(By.LINK_TEXT, 'Test Login Page')
        action.move_to_element(test_login_link).perform()
        time.sleep(0.5)
        test_login_link.click()
        driver.implicitly_wait(2)

        assert driver.title == 'Test Login | Practice Test Automation'
        driver.save_screenshot("test_clck_login.png")

    def test_positive_login(self, test_setup):
        driver.find_element(By.XPATH, '//*[@id="menu-item-20"]/a').click()
        driver.find_element(By.LINK_TEXT, 'Test Login Page').click()
        username = driver.find_element(By.ID, 'username')
        password = driver.find_element(By.ID, 'password')
        submit_btn = driver.find_element(By.ID, 'submit')

        username.click()
        time.sleep(0.5)
        username.send_keys('student')
        time.sleep(0.5)

        password.click()
        time.sleep(0.5)
        password.send_keys('Password123')
        time.sleep(0.5)

        submit_btn.click()
        time.sleep(0.5)

        assert 'practicetestautomation.com/logged-in-successfully/' in driver.current_url
        print("Page contains expected text.")

        congrats_msg = driver.find_element(By.CLASS_NAME, 'post-content')
        msg_txt= congrats_msg.text
        assert 'Congratulations' in msg_txt
        print("Congratulation is displayed.")

        logout_btn = driver.find_element(By.XPATH, '//*[@id="loop-container"]/div/article/div[2]/div/div/div/a')
        assert logout_btn is not None
        print("Logout button is displayed.")

        logout = driver.find_element(By.XPATH, '//*[@id="loop-container"]/div/article/div[2]/div/div/div/a')
        logout.click()

        time.sleep(0.5)

        assert driver.title == 'Test Login | Practice Test Automation'
        print("Logout Success.")
        driver.save_screenshot("test_positive_login.png")

    def test_negative_username(self, test_setup):
        driver.find_element(By.XPATH, '//*[@id="menu-item-20"]/a').click()
        driver.find_element(By.LINK_TEXT, 'Test Login Page').click()
        username = driver.find_element(By.ID, 'username')
        password = driver.find_element(By.ID, 'password')
        submit_btn = driver.find_element(By.ID, 'submit')

        username.click()
        time.sleep(0.5)
        username.send_keys('incorrectUser')
        time.sleep(0.5)

        password.click()
        time.sleep(0.5)
        password.send_keys('Password123')
        time.sleep(0.5)

        submit_btn.click()
        time.sleep(0.5)

        error = driver.find_element(By.ID, 'error')
        assert error is not None
        print("Error element is present.")

        error_msg = error.text
        assert error_msg == 'Your username is invalid!'
        print("Error message text is Your username is invalid!")
        driver.save_screenshot("test_negative_username.png")

    def test_negative_password(self, test_setup):
        driver.find_element(By.XPATH, '//*[@id="menu-item-20"]/a').click()
        driver.find_element(By.LINK_TEXT, 'Test Login Page').click()
        username = driver.find_element(By.ID, 'username')
        password = driver.find_element(By.ID, 'password')
        submit_btn = driver.find_element(By.ID, 'submit')

        username.click()
        time.sleep(0.5)
        username.send_keys('student')
        time.sleep(0.5)

        password.click()
        time.sleep(0.5)
        password.send_keys('incorrectPassword')
        time.sleep(0.5)

        submit_btn.click()
        time.sleep(0.5)

        error = driver.find_element(By.ID, 'error')
        assert error is not None
        print("Error element is present.")

        error_msg = error.text
        assert error_msg == 'Your password is invalid!'
        print("Error message text is Your password is invalid!")
        driver.save_screenshot("test_negative_password.png")


