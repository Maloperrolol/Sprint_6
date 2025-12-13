from selenium.webdriver.common.by import By

class MainPageLocators:
    #Локатор кнопки "Заказать" в шапке страницы
     ORDER_BUTTON_TOP = (By.XPATH, "//*[@class='Button_Button__ra12g']")
    #Локатор кнопки "Заказать" внизу страницы
     ORDER_BUTTON_BOTTOM = (By.XPATH, "//*[@class='Button_Button__ra12g Button_UltraBig__UU3Lp']")
    #Локаторы вопросов в разделе "Вопросы о важном"
     QUESTION_1 = (By.ID, "accordion__heading-0")
     QUESTION_2 = (By.ID, "accordion__heading-1")
     QUESTION_3 = (By.ID, "accordion__heading-2")
     QUESTION_4 = (By.ID, "accordion__heading-3")
     QUESTION_5 = (By.ID, "accordion__heading-4")
     QUESTION_6 = (By.ID, "accordion__heading-5")
     QUESTION_7 = (By.ID, "accordion__heading-6")
     QUESTION_8 = (By.ID, "accordion__heading-7")
    #Локаторы ответов в разделе "Вопросы о важном"
     ANSWER_1 = (By.XPATH, "//*[@id='accordion__panel-0']/p")
     ANSWER_2 = (By.XPATH, "//*[@id='accordion__panel-1']/p")
     ANSWER_3 = (By.XPATH, "//*[@id='accordion__panel-2']/p")
     ANSWER_4 = (By.XPATH, "//*[@id='accordion__panel-3']/p")
     ANSWER_5 = (By.XPATH, "//*[@id='accordion__panel-4']/p")
     ANSWER_6 = (By.XPATH, "//*[@id='accordion__panel-5']/p")
     ANSWER_7 = (By.XPATH, "//*[@id='accordion__panel-6']/p")
     ANSWER_8 = (By.XPATH, "//*[@id='accordion__panel-7']/p")