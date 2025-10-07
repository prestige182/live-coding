import allure
from base.base_page import BasePage
from config.links import Links
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException


class Dashboard_page(BasePage):
	
	PAGE_URL = Links.DASHBOARD_PAGE
	
	MY_INFO_BUTTON = ("xpath", "//span[text() = 'My Info')")
	
	@allure.step("Click on My info")
	def click_my_info_link(self):
		self.wait.until(EC.element_to_be_clickable(self.MY_INFO_BUTTON)).click()