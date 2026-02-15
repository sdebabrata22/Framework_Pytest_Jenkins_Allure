import time
import allure
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By


def test_login_001(setup):
    driver = setup   # 👈 Get driver from fixture

    # Login
    driver.find_element(By.ID, "username").send_keys("student123")
    driver.find_element(By.ID, "password").send_keys("Password123")
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)
    print("Testcase_001 Title is:", driver.title)


def test_login_002(setup):
    driver = setup  # 👈 Get driver from fixture

    # Login
    driver.find_element(By.ID, "username").send_keys("student")
    driver.find_element(By.ID, "password").send_keys("Password123456")
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)

    print("Testcase_001 Title is:", driver.title)


def test_login_003(setup):
    driver = setup  # 👈 Get driver from fixture

    # Login
    driver.find_element(By.ID, "username").send_keys(" ")
    driver.find_element(By.ID, "password").send_keys("Password123")
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)

    print("Testcase_001 Title is:", driver.title)

@pytest.mark.smoke
def test_login_004(setup):
    driver = setup  # 👈 Get driver from fixture

    # Login
    driver.find_element(By.ID, "username").send_keys("student")
    driver.find_element(By.ID, "password").send_keys(" ")
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)

    print("Testcase_001 Title is:", driver.title)

@pytest.mark.skip
def test_login_005(setup):
    driver = setup  # 👈 Get driver from fixture

    # Login
    driver.find_element(By.ID, "username").send_keys(" ")
    driver.find_element(By.ID, "password").send_keys(" ")
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)

    print("Testcase_001 Title is:", driver.title)

@pytest.mark.smoke
def test_login_006(setup):
    driver = setup  # 👈 Get driver from fixture

    # Login
    driver.find_element(By.ID, "username").send_keys("student")
    driver.find_element(By.ID, "password").send_keys("Password123")
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)
    # Attach screenshot manually
    allure.attach(
        driver.get_screenshot_as_png(),
        name="Login Screenshot",
        attachment_type=AttachmentType.PNG
    )

    assert "Logged In Successfully" in driver.page_source

    print("Testcase_001 Title is:", driver.title)