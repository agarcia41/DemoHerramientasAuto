import allure
from playwright.sync_api import sync_playwright


@allure.step("Abrir página Demoblaze")
def open_page(page):
    page.goto("https://www.demoblaze.com/index.html")
    page.wait_for_selector("#nava")


@allure.step("Agregar producto Sony Vaio i5")
def add_sony(page):
    page.click("text=Laptops")
    page.click("text=Sony vaio i5")
    page.click("text=Add to cart")
    page.wait_for_timeout(2500)
    page.click("#nava")


@allure.step("Agregar producto Samsung Galaxy S6")
def add_samsung(page):
    page.click("text=Phones")
    page.click("text=Samsung galaxy s6")
    page.click("text=Add to cart")
    page.wait_for_timeout(2500)


@allure.step("Abrir carrito")
def open_cart(page):
    page.click("#cartur")
    page.wait_for_selector("#tbodyid tr")


@allure.step("Eliminar Sony Vaio del carrito")
def delete_sony(page):

    filas = page.locator("#tbodyid tr")

    total = filas.count()

    print("Productos en carrito:", total)

    for i in range(total):

        fila = filas.nth(i)

        producto = fila.locator("td").nth(1).inner_text()

        print("Producto:", producto)

        if "Sony vaio i5" in producto:

            fila.locator("text=Delete").click()

            print("Sony eliminado")

            break

    page.wait_for_timeout(3000)
    page.wait_for_selector("#tbodyid tr")


@allure.step("Completar formulario de compra")
def fill_form(page):

    page.wait_for_selector("#name")

    page.fill("#name", "Ana QA")
    page.fill("#country", "Bolivia")
    page.fill("#city", "La Paz")
    page.fill("#card", "123456789")
    page.fill("#month", "02")
    page.fill("#year", "2026")


@allure.step("Realizar compra")
def purchase(page):

    place_order = page.locator(
        "button[data-target='#orderModal']"
    )

    place_order.wait_for(state="visible")

    place_order.click()

    fill_form(page)

    page.click("button[onclick='purchaseOrder()']")

    page.wait_for_selector(".sweet-alert")

    confirmation = page.locator(".sweet-alert").inner_text()

    print("Confirmación compra:")
    print(confirmation)


@allure.feature("Login")
@allure.story("Login existoso")
@allure.severity(allure.severity_level.CRITICAL)
def test_place_order():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False, slow_mo=400)

        page = browser.new_page()

        page.on("dialog", lambda dialog: dialog.accept())

        open_page(page)

        add_sony(page)

        add_samsung(page)

        open_cart(page)

        delete_sony(page)

        purchase(page)

        # browser.close()


test_place_order()