import org.junit.jupiter.api.*; // Importa anotaciones de JUnit 5
import org.openqa.selenium.*; // Importa WebDriver y By
import org.openqa.selenium.chrome.ChromeDriver; // Importa el driver de Chrome
import org.openqa.selenium.support.ui.WebDriverWait; // Importa WebDriverWait para esperas explícitas
import org.openqa.selenium.support.ui.ExpectedConditions; // Importa condiciones de espera
import java.time.Duration; // Importa Duration para definir tiempos de espera

/**
 * Clase de prueba con Selenium y JUnit 5.
 * Valida el login en la página de ejemplo "the-internet.herokuapp.com".
 */
public class TestSeleniumDemoblaze {

    WebDriver driver;
    WebDriverWait wait;
    /**
     * Configuración inicial antes de cada test.
     * Se abre el navegador Chrome y se carga la URL de login.
     */
    @BeforeEach
    void setUp() {
        driver = new ChromeDriver();
        
        wait = new WebDriverWait(driver, Duration.ofSeconds(15)); //abre el navegador y espera 15 seg
        driver.manage().window().maximize();
        driver.get("https://www.demoblaze.com/index.html");
    }

    /**
     * Caso de prueba: validar el formulario de login.
     * - Ingresa credenciales no válidas
     * - Hace clic en el botón Login
     * - Espera explícitamente a que aparezca el mensaje de éxito
     * - Verifica que la pagina contenga ...welcome anahigl3
     */
    @Test
    void validarFormulario() {
        
        // ======================
        // LOGIN
        // ======================
        WebElement loginMenu = wait.until(
            ExpectedConditions.elementToBeClickable(
                By.id("login2"))); // ...espera hasta que el elemento login 2 este visible
        loginMenu.click();

        WebElement username = wait.until(
            ExpectedConditions.visibilityOfElementLocated(
                By.id("loginusername")));
        username.sendKeys("anahigl3");
        driver.findElement(By.id("loginpassword")).sendKeys("123");

        WebElement loginButton = wait.until(
            ExpectedConditions.elementToBeClickable(
                By.xpath("//button[text()='Log in']")));
        loginButton.click();
        // ======================
        // VALIDAR LOGIN EXITOSO
        // ======================
        WebElement usuarioLogueado=wait.until(
            ExpectedConditions.visibilityOfElementLocated(
                By.id("nameofuser")));
        System.out.println("Usuario logueado: "+ usuarioLogueado.getText());

        // ======================
        // IR A LAPTOPS
        // ======================

        WebElement laptopsMenu = wait.until(
                ExpectedConditions.elementToBeClickable(
                        By.linkText("Laptops")));

        laptopsMenu.click();


        // =========================
        // SELECCIONAR SONY VAIO I5
        // =========================

        WebElement sonyVaio = wait.until(
                ExpectedConditions.elementToBeClickable(
                        By.linkText("Sony vaio i5")));

        sonyVaio.click();


        // ==============================
        // VALIDAR PRODUCTO SELECCIONADO
        // ==============================

        WebElement tituloProducto = wait.until(
                ExpectedConditions.visibilityOfElementLocated(
                        By.className("name")));

        System.out.println(
                "Producto seleccionado: "
                        + tituloProducto.getText());

        // ===========================
        // ========= ADD TO CART =====
        // ===========================
        WebElement addCart = wait.until(
        ExpectedConditions.elementToBeClickable(
                By.linkText("Add to cart")));

        addCart.click();

        // ===========================
         // ========= ALERT =========
         // ===========================

        wait.until(ExpectedConditions.alertIsPresent());

        driver.switchTo().alert().accept();

        System.out.println("Producto agregado al carrito correctamente");

        // =========================================
        // ========= OPCIONAL (ver carrito) ========
        // =========================================
        wait.until(ExpectedConditions
        .elementToBeClickable(By.id("cartur")))
        .click();

    }

    /**
     * Limpieza después de cada test.
     * Se cierra el navegador.
     */
   // @AfterEach
    // void tearDown() {
   //     driver.quit();
   // }*/
}
