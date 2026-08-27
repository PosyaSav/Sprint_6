from selenium.webdriver.common.by import By

class HomePageLocators:
    LOGO_SCOOTER = [By.CLASS_NAME, 'Header_LogoScooter__3lsAR']                                     # Локатор логотипа Самокат
    LOGO_YANDEX = [By.CLASS_NAME, 'Header_LogoYandex__3TSOI']                                       # Локатор логотипа Яндекс
    COOKIE_BUTTON = [By.XPATH, ".//button[text()='да все привыкли']"]                               # Локатор кнопки принятия куки

    def accordion_item(number):                                                                     # Метод возвращает локатор элемента выпадающео списка в зависимости от номера
        return [By.ID, f"accordion__heading-{str(number)}"]

    def accordion_text(number):                                                                     # Метод возвращает локатор  элемента содержащего текст выпадающео списка в зависимости от номера
        return [By.ID, f"accordion__panel-{str(number)}"]

    def order(position):                                                                                # Метод возвращает локатор кнопки "Заказать" в зависимости от номера: 0 - верхняя кнопка, 1 - на странице
        dict_class_name = {
           'header' : 'Button_Button__ra12g', 
           'middle' : 'Button_Button__ra12g Button_Middle__1CSJM'}
        return [By.XPATH, f".//*[@class='{dict_class_name[position]}']"]
