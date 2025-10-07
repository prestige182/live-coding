import pytest
from config.data import Data
from pages.login import LoginPage
from pages.personal_page import PersonalPage
from pages.dashboard_page import Dashboard_page

class BaseTest:
	
	data = Data()
	
	login_page = LoginPage
	dashboard_page = Dashboard_page
	personal_page = PersonalPage
	
	
	@pytest.fixture(autouse=True)
	def setup(self, request, driver):
		request.cls.driver = driver
		request.cls.data = Data()
		request.cls.login_page = LoginPage(driver)
		request.cls.dashboard_page = Dashboard_page(driver)
		request.cls.personal_page = PersonalPage(driver)
		
		
		