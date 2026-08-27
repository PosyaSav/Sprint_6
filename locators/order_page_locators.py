from selenium.webdriver.common.by import By

from data import Data


class OrderPageLocators:
    LOGO_SCOOTER = [By.CLASS_NAME, 'Header_LogoScooter__3lsAR']                                     # Локатор логотипа Самокат
    LOGO_YANDEX = [By.CLASS_NAME, 'Header_LogoYandex__3TSOI']                                       # Локатор логотипа Яндекс
    INPUT_FIELD_FIRST_NAME = [By.XPATH, ".//input[@placeholder='* Имя']"]                           # Локатор поля ввода имени
    INPUT_FIELD_LAST_NAME = [By.XPATH, ".//input[@placeholder='* Фамилия']"]                        # Локатор поля ввода фамилии
    INPUT_FIELD_ADDRESS = [By.XPATH, ".//input[@placeholder='* Адрес: куда привезти заказ']"]       # Локатор поля ввода адреса
    INPUT_FIELD_METRO = [By.XPATH, ".//input[@placeholder='* Станция метро']"]                      # Локатор поля ввода станции метро
    INPUT_FIELD_PHONE = [By.XPATH, ".//input[@placeholder='* Телефон: на него позвонит курьер']"]   # Локатор поля ввода телефона
    BUTTON_NEXT = [By.XPATH, ".//button[text()='Далее']"]                                           # Локатор кнопки "Далее"
    INPUT_FIELD_DATE = [By.XPATH, ".//input[@placeholder='* Когда привезти самокат']"]              # Локатор поля ввода даты доставки
    RENTAL_PERIOD = [By.XPATH, ".//div[text()='* Срок аренды']"]                                    # Локатор поля ввода срока аренды
    BUTTON_ORDER = [By.XPATH, ".//button[last()][text()='Заказать']"]                               # Локатор кнопки "Заказать"
    BUTTON_YES = [By.XPATH, ".//button[text()='Да']"]                                               # Локатор кнопки "Да"
    BUTTON_STATUS = [By.XPATH, ".//button[text()='Посмотреть статус']"]                             # Локатор кнопки "Посмотреть статус"

    def period(number):                                                                             # Метод возвращает локатор срока аренды в зависимости от номера: 1-7 суток
        list_period = [ '',
                        'сутки',
                        'двое суток',
                        'трое суток',
                        'четверо суток',
                        'пятеро суток',
                        'шестеро суток',
                        'семеро суток']        
        return [By.XPATH, f".//div[text()='{list_period[number]}']"]

    def scooter_color(color):                                                                       # Метод возвращает локатор выбора цвета самоката в зависимости от номера: 0 - 'чёрный жемчуг', 1 - 'серая безысходность'
            list_color = ['чёрный жемчуг', 
                        'серая безысходность']
            return [By.XPATH, f".//label[text()='{list_color[color]}']/input"]

    def metro_station(station):
         return [By.XPATH, f".//button/div[contains(text(), {station})]"]

    def date(ddmmyyyy):                                                                             # Метод возвращает локатор выбора даты: дату вводить в формате dd.mm.yyyy
         lst_date = ddmmyyyy.split('.')
         month = Data.MONTHS[int(lst_date[1])]
         return [By.XPATH, f".//div[contains(@aria-label, '{lst_date[0]}') and contains(@aria-label, '{month}') and contains(@aria-label, '{lst_date[2]}')]"]
