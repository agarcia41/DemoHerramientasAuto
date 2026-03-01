
# 🚀 Proyecto Playwright con Java y Gradle

Este proyecto explica paso a paso cómo crear y configurar un entorno de pruebas automatizadas usando:

- 🎭 Playwright
- ☕ Java 17
- 🐘 Gradle
- 🧪 JUnit Jupiter

Compatible con **Windows, Linux y macOS**.

---

## 📋 Requisitos previos

Antes de comenzar, asegúrate de tener instalado:

- Java JDK 17  
  👉 https://adoptium.net/temurin/releases/?version=17  
- Gradle (opcional, se puede usar wrapper)  
  👉 https://gradle.org/install/  
- Node.js (requerido para Playwright)  
  👉 https://nodejs.org

---

## 1️⃣ Instalar Java JDK 17

Descarga e instala JDK 17 desde el sitio oficial:

👉 https://adoptium.net/temurin/releases/?version=17

### Verificar instalación:

```bash
java -version
```

Debe mostrar algo similar a:

```
java version "17.x.x"
```

---

## 2️⃣ Crear proyecto con Gradle

En tu carpeta de trabajo ejecuta:

```bash
gradle init
```

Selecciona las siguientes opciones:

- Type: application  
- Language: Java  
- Build system: Gradle  
- Test framework: JUnit Jupiter  

Esto generará la estructura base del proyecto.

---

## 3️⃣ Ver tareas disponibles

### En Linux/macOS:

```bash
./gradlew tasks
```

### En Windows:

```bash
gradlew tasks
```

---

## 4️⃣ Instalar Playwright

Playwright necesita Node.js para descargar los navegadores.

Primero valida Node.js:

```bash
node -v
npm -v
```

Luego instala los navegadores de Playwright:

```bash
npx playwright install
```

Esto descargará Chromium, Firefox y WebKit.

---

## 📁 Estructura sugerida del proyecto

```
project-root/
├── src/
│   └── test/
│       └── java/
│           └── tests/
├── build.gradle
├── settings.gradle
├── gradlew / gradlew.bat
└── README.md
```

---

## ▶️ Ejecutar pruebas

Para correr las pruebas:

### Linux/macOS:

```bash
./gradlew test
```

### Windows:

```bash
gradlew test
gradlew test --rerun-tasks


```

---

## 📝 Notas importantes

- En Windows usa: `gradlew`
- En Linux/macOS usa: `./gradlew`
- Node.js es obligatorio para instalar Playwright
- Los navegadores se instalan una sola vez con:
  ```bash
  npx playwright install
  ```

---

## ✅ Resultado

Con estos pasos tendrás un proyecto listo para:

- Crear pruebas automatizadas con Playwright
- Ejecutarlas con Gradle
- Integrarlas en pipelines de CI/CD

