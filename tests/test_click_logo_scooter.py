import allure
from data import Data
from pages.home_page import HomePage
from pages.order_page import OrderPage
from urls import Urls

class TestOrderPageLogoScooter:

    @allure.title('Проверка нажатия на логотип «Самоката», попадёшь на главную страницу «Самоката»')
    @allure.description(Data.TEST_CLICK_LOGO_SCOOTER)
    def test_click_logo_scooter(self, driver):
        home_page = HomePage(driver)
        order_page = OrderPage(driver)
        home_page.click_button_order()
        order_page.click_logo_scooter()

        assert order_page.check_url_to_be_home_page_url() == Urls.HOME_URL
