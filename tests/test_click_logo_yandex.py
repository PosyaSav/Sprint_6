import allure
from data import Data
from pages.home_page import HomePage
from urls import Urls

class TestHomePageLogoYandex:
    
    @allure.title('Проверка нажатия на логотип Яндекса, в новом окне через редирект откроется главная страница Дзена')
    @allure.description(Data.TEST_CLICK_LOGO_YANDEX)
    def test_click_logo_yandex(self, driver):
        home_page = HomePage(driver)
        
        assert home_page.click_logo_yandex() == Urls.DZEN_URL
