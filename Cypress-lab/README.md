# Demo Cypress – Ejecución Local con JavaScript y TypeScript

Este laboratorio muestra cómo instalar y ejecutar **Cypress de forma local**, usando **JavaScript** y **TypeScript**, orientado a un curso práctico de automatización Front-End.

---

## 1️⃣ Requisitos Previos

Antes de iniciar, asegúrate de tener instalado:

- **Node.js (LTS recomendado)**
  - Incluye `npm`
  - Verificar instalación:
    ```bash
    node -v
    npm -v
    ```

- **Navegador Chrome** (o Chromium)

---

## 2️⃣ Crear el proyecto base

```bash
mkdir demo-cypress
cd demo-cypress
npm init -y
```

Esto generará el archivo `package.json`.

---

## 3️⃣ Instalación de Cypress

```bash
npm install cypress --save-dev
```

Abrir Cypress por primera vez:

```bash
npx cypress open
```

Esto creará automáticamente la estructura:

```
cypress/
 ├── e2e/
 ├── fixtures/
 ├── support/
cypress.config.js
```

---

## 4️⃣ Demo con JavaScript

### 📄 Estructura

```
cypress/e2e/login_js.cy.js
```

### 🧪 Test de ejemplo (JavaScript)

```javascript
describe('Login exitoso - JavaScript', () => {
  it('Debe autenticar correctamente', () => {
    cy.visit('https://the-internet.herokuapp.com/login')

    cy.get('#username').type('tomsmith')
    cy.get('#password').type('SuperSecretPassword!')
    cy.contains('Login').click()

    cy.get('#flash')
      .should('be.visible')
      .and('contain.text', 'You logged into a secure area!')
  })
})
```

---

## 5️⃣ Configuración para TypeScript

### 📦 Instalar dependencias adicionales

```bash
npm install typescript @types/node --save-dev
```

### 🧾 Inicializar TypeScript

```bash
npx tsc --init
```

### 📄 Archivo de configuración Cypress + TS

Cypress detecta automáticamente TypeScript si usas extensión `.cy.ts`.

---

## 6️⃣ Demo con TypeScript

### 📄 Estructura

```
cypress/e2e/login_ts.cy.ts
```

### 🧪 Test de ejemplo (TypeScript)

```typescript
describe('Login exitoso - TypeScript', () => {
  it('Debe autenticar correctamente', () => {
    cy.visit('https://the-internet.herokuapp.com/login')

    cy.get('#username').type('tomsmith')
    cy.get('#password').type('SuperSecretPassword!')
    cy.contains('Login').click()

    cy.get('#flash')
      .should('be.visible')
      .and('contain.text', 'You logged into a secure area!')
  })
})
```

---

## 7️⃣ Ejecución de las pruebas

### Modo interactivo (recomendado para demos)

```bash
npx cypress open
```

### Modo headless

```bash
npx cypress run
```

---

## 8️⃣ Puntos clave para explicar en clase

- Cypress **no necesita waits manuales**
- Esperas automáticas integradas
- Acceso directo al DOM y a la red
- Ideal para **apps React, Angular y Vue**
- JavaScript y TypeScript conviven sin configuración compleja

---

## 9️⃣ Buenas prácticas

- No usar `cy.wait(5000)`
- Usar `should()` para sincronización
- Separar tests por feature
- Usar `fixtures` para datos

---

🚀 Este demo está listo para evolucionar a:
- Page Object Model
- Mocks con `cy.intercept`
- Reportes
- CI/CD

