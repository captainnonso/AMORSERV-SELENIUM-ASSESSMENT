from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

def test_login_valid_credentials():
    driver = webdriver.Chrome()
    driver.get("/login")
    driver.find_element(By.ID, "username").send_keys("validUser")
    driver.find_element(By.ID, "password").send_keys("validPass")
    driver.find_element(By.ID, "loginButton").click()
    assert "dashboard" in driver.current_url
    print(" Valid login test passed")
    driver.quit()
   
def test_invalid_login():
    driver = webdriver.Chrome()
    driver.get("/login")
    driver.find_element(By.ID, "username").send_keys("invalidUser")
    driver.find_element(By.ID, "password").send_keys("InvalidPass")
    driver.find_element(By.ID, "loginButton").click()
    error_message = driver.find_element(By.ID, "errorMessage").text
    # Validate error message or failed login
    assert "invalid" in error_message.lower()
    print(" Invalid login test passed")
    driver.quit()
