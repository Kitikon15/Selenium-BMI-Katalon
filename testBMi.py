# -*- coding: utf-8 -*-
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import NoAlertPresentException
import unittest, time, re

class UntitledTestCase(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome(executable_path=r'')
        self.driver.implicitly_wait(30)
        self.base_url = "https://www.google.com/"
        self.verificationErrors = []
        self.accept_next_alert = True
    
    def test_untitled_test_case(self):
        driver = self.driver
        driver.get("https://www.calculator.net/bmi-calculator.html")
        driver.find_element_by_id("cheightmeter").click()
        driver.find_element_by_id("cage").click()
        driver.find_element_by_id("cage").clear()
        driver.find_element_by_id("cage").send_keys("21")
        driver.find_element_by_id("cheightmeter").click()
        driver.find_element_by_id("cheightmeter").clear()
        driver.find_element_by_id("cheightmeter").send_keys("180")
        driver.find_element_by_id("ckg").click()
        driver.find_element_by_id("ckg").clear()
        driver.find_element_by_id("ckg").send_keys("111")
        driver.find_element_by_name("x").click()
        driver.get("https://www.calculator.net/bmi-calculator.html?cage=21&csex=m&cheightfeet=5&cheightinch=10&cpound=160&cheightmeter=180&ckg=111&printit=0&ctype=metric&x=Calculate")
    
    def is_element_present(self, how, what):
        try: self.driver.find_element(by=how, value=what)
        except NoSuchElementException as e: return False
        return True
    
    def is_alert_present(self):
        try: self.driver.switch_to_alert()
        except NoAlertPresentException as e: return False
        return True
    
    def close_alert_and_get_its_text(self):
        try:
            alert = self.driver.switch_to_alert()
            alert_text = alert.text
            if self.accept_next_alert:
                alert.accept()
            else:
                alert.dismiss()
            return alert_text
        finally: self.accept_next_alert = True
    
    def tearDown(self):
        self.driver.quit()
        self.assertEqual([], self.verificationErrors)

if __name__ == "__main__":
    unittest.main()
