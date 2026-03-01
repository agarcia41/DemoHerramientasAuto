from playwright.sync_api import sync_playwright


def test_place_order():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False, slow_mo=400)

        page = browser.new_page()

        # aceptar alerts JS
        page.on("dialog", lambda dialog: dialog.accept())

        # =============================
        # OPEN PAGE
        # =============================

        page.goto("https://www.demoblaze.com/index.html")

        page.wait_for_selector("#nava")


        # =============================
        # ADD SONY VAIO
        # =============================

        page.click("text=Laptops")

        page.click("text=Sony vaio i5")

        page.click("text=Add to cart")

        page.wait_for_timeout(2500)

        page.click("#nava")


        # =============================
        # ADD SAMSUNG
        # =============================

        page.click("text=Phones")

        page.click("text=Samsung galaxy s6")

        page.click("text=Add to cart")

        page.wait_for_timeout(2500)


        # =============================
        # CART
        # =============================

        page.click("#cartur")

        # esperar filas carrito
        page.wait_for_selector("#tbodyid tr")


        # =============================
        # DELETE SOLO SONY VAIO
        # =============================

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


        # ⭐ IMPORTANTE:
        # esperar refresh DOM carrito

        page.wait_for_timeout(3000)

        page.wait_for_selector("#tbodyid tr")


        # =============================
        # PLACE ORDER (FIX)
        # =============================

        place_order = page.locator(
            "button[data-target='#orderModal']"
        )

        place_order.wait_for(state="visible")

        place_order.click()


        # =============================
        # FORMULARIO
        # =============================

        page.wait_for_selector("#name")

        page.fill("#name", "Ana QA")

        page.fill("#country", "Bolivia")

        page.fill("#city", "La Paz")

        page.fill("#card", "123456789")

        page.fill("#month", "02")

        page.fill("#year", "2026")


        # =============================
        # PURCHASE
        # =============================

        page.click("button[onclick='purchaseOrder()']")

        page.wait_for_selector(".sweet-alert")

        confirmation = page.locator(".sweet-alert").inner_text()

        print("Confirmación compra:")

        print(confirmation)


        # browser.close()


test_place_order()