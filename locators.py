from selenium.webdriver.common.by import By

class Locators:

    # Главная страница
    MAIN_LOGIN_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")  # Кнопка Войти в аккаунт
    MAIN_PERSONAL_ACCOUNT_LINK = (By.XPATH, "//p[text()='Личный Кабинет']")  # Ссылка Личный Кабинет
    MAIN_CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']")  # Ссылка Конструктор
    MAIN_LOGO_LINK = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]")  # Логотип Stellar Burgers

    # Страница входа
    LOGIN_FORM_INPUTS = (By.TAG_NAME, "input")  # Поля ввода email и пароля
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")  # Кнопка Войти

    # Страница регистрации
    REGISTER_FORM_INPUTS = (By.TAG_NAME, "input")  # Поля ввода имени, email и пароля
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")  # Кнопка Зарегистрироваться
    REGISTER_LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")  # Ссылка Войти в форме регистрации
    REGISTER_PASSWORD_ERROR = (By.XPATH, "//p[text()='Некорректный пароль']")  # Ошибка некорректного пароля

    # Страница восстановления пароля
    FORGOT_PASSWORD_LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")  # Ссылка Войти в форме восстановления пароля

    # Личный кабинет
    ACCOUNT_LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")  # Кнопка Выход

    # Раздел Конструктор
    CONSTRUCTOR_BUNS_TAB = (By.XPATH, "//span[text()='Булки']")  # Вкладка Булки
    CONSTRUCTOR_SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")  # Вкладка Соусы
    CONSTRUCTOR_FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")  # Вкладка Начинки
    CONSTRUCTOR_BUNS_TITLE = (By.XPATH, "//h2[text()='Булки']")  # Заголовок раздела Булки
    CONSTRUCTOR_SAUCES_TITLE = (By.XPATH, "//h2[text()='Соусы']")  # Заголовок раздела Соусы
    CONSTRUCTOR_FILLINGS_TITLE = (By.XPATH, "//h2[text()='Начинки']")  # Заголовок раздела Начинки
