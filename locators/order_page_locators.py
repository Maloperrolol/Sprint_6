from selenium.webdriver.common.by import By

class OrderPageLocators:
    #Локатор поля "Имя"
    NAME_FIELD = (By.XPATH, "//*[@placeholder='* Имя']")
    #Локатор поля "Фамилия"
    SURNAME_FIELD = (By.XPATH, "//*[@placeholder='* Фамилия']")
    #Локатор поля "Адрес"
    ADDRESS_FIELD = (By.XPATH, "//*[@placeholder='* Адрес: куда привезти заказ']")
    #Локатор поля "Станция метро"
    METRO_FIELD = (By.XPATH, "//*[@placeholder='* Станция метро']")
    #Локатор для станции "Чистые пруды"
    METRO_STATION_1 = (By.XPATH, '//div[text() = "Чистые пруды"]')
    #Локатор для станции "Охотный ряд"
    METRO_STATION_1 = (By.XPATH, '//div[text() = "Охотный ряд"]')
    #Локатор поля "Телефон"
    PHONE_FIELD = (By.XPATH, "//*[@placeholder='* Телефон: на него позвонит курьер']")
    #Локатор кнопки "Далее"
    NEXT_BUTTON = (By.XPATH, "//*[@class='Button_Button__ra12g Button_Middle__1CSJM']")


    #Локатор поля "Когда привезти самокат"
    DATE_FIELD = (By.XPATH, "//*[@placeholder='* Когда привезти самокат']")
    #Локатор поля "Срок аренды"
    RENTAL_PERIOD_FIELD = (By.XPATH, "//*[@class='Dropdown-placeholder']")
    #Локатор выбора цвета самоката 'черный жемчуг'
    BLACK_CHECK_BOX = (By.ID, "black")
    #Локатор выбора цвета самоката 'серая безысходность'
    GREY_CHECK_BOX = (By.ID, "grey")
    #Локатор поля "Комментарий для курьера"
    COMMENT_FIELD = (By.XPATH, "//*[@placeholder='Комментарий для курьера']")

    #Локатор для выбранной даты в календаре
    SELECTED_DATE = (By.XPATH, '//*[@aria-lebel="Choose понедельник, 15-е декабря 2025 г."]')
    #Локатор для сроки "Сутки"
    RENTAL_PERIOD_1 = (By.XPATH, '//div[text() = "сутки"]')

    #Локатор кнопки "Заказать" 
    ORDER_BUTTON = (By.XPATH, "//*[@class='Button_Button__ra12g Button_Middle__1CSJM']") 

    #Локатор окна подтверждения заказа кнопки "Да"
    CONFIRM_ORDER_BUTTON = (By.XPATH, './/button[text()="Да"]')
    #Локатор окна подтверждения заказа кнопки "Нет"
    CANCEL_ORDER_BUTTON = (By.XPATH, './/button[text()="Нет"]')

    #Локатор на всплывающее окно о подтверждении заказа
    #Локатор текста "Заказ оформлен"
    ORDER_COMPLETED = (By.XPATH, './/div[text()="Заказ оформлен"]')
    #Локатор кнопки "Посмотреть статус"
    VIEW_STATUS_BUTTON = (By.XPATH, './/button[text()="Посмотреть статус"]')

    #Локатор логотипа "Самоката"
    SCOOTER_LOGO = (By.XPATH, ".//img[@alt='Scooter']")
    #Локатор логотипа "Яндекса"
    YANDEX_LOGO = (By.XPATH, ".//img[@alt='Yandex']")

