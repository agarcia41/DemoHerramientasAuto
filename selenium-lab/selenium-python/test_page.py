import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_validar_formulario_login():

    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://www.demoblaze.com/index.html")

        driver.find_element(By.ID, "username").send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

        driver.find_element(By.XPATH, "//button[contains(., 'Login')]").click()

        wait = WebDriverWait(driver, 20)
        result_element = wait.until(
            EC.visibility_of_element_located((By.ID, "flash"))
        )

        assert "You logged into a secure area!" in result_element.text

        # ⏸️ Pausa para ver el resultado
        time.sleep(5)

    finally:
        driver.quit()
