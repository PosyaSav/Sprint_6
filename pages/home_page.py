from data import Data
from urls import Urls
from pages.base_page import BasePage
from locators.home_page_locators import HomePageLocators

class HomePage(BasePage):
    def __init__(self, driver):
        # self.number = number
        super().__init__(driver)

    # ПРИНЯТЬ КУКИ
    def click_cookie_button(self):
        self.click_element_with_wait(HomePageLocators.COOKIE_BUTTON)

    #ОТКРЫТЬ ВЫПАДАЮЩИЙ СПИСОК, ПРОВЕРИТЬ СООТВ. ТЕКСТ
    def get_text_accordion_panel(self, number):
        self.scroll_page_until_find_element(HomePageLocators.accordion_item(number))
        self.click_cookie_button()
        self.click_element_with_wait(HomePageLocators.accordion_item(number))
        elm = self.find_element_with_wait(HomePageLocators.accordion_text(number))
        return elm.text

    def get_expected_text_according_panel(self, number):
        return Data.LIST_ACCORDION_ITEM_TEXT[number]

    # НАЖАТЬ КНОПКУ ЗАКАЗАТЬ 
    def click_button_order(self,position='header'):
        self.click_cookie_button()
        self.click_element_with_wait(HomePageLocators.order(position))

    # ПРОВЕРИТЬ URL СТРАНИЦЫ ЗАКАЗА
    def check_url_to_be_order_url(self):
        return self.check_url(Urls.ORDER_URL)
    
    # НАЖАТЬ ЛОГО ЯНДЕКСА, ПРОВЕРИТЬ ЧТО ПЕРЕКИНУЛО НА URL DZEN
    def click_logo_yandex(self):
        self.click_element_with_wait(HomePageLocators.LOGO_YANDEX)
        self.switch_to_new_window()
        return self.check_url(Urls.DZEN_URL)
