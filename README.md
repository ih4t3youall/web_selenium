# Página Web para Ejemplos de Selenium

Esta es una aplicación web desarrollada con Flask que incluye dos páginas (Home y Contacto) ideales para practicar automatización con Selenium.

## Características

### Página Home
- Título principal identificable con ID
- Descripción de bienvenida
- 3 tarjetas de características
- Botón con enlace a la página de contacto

### Página Contacto
Formulario completo con diversos tipos de campos:
- **Campos de texto**: Nombre, Empresa
- **Campos de email**: Correo Electrónico
- **Campos numéricos**: Edad, Presupuesto
- **Campos de teléfono**: Teléfono (con validación)
- **Campo select**: Asunto
- **Campo textarea**: Mensaje
- **Checkbox**: Aceptar términos
- **Botones**: Enviar y Limpiar

Todos los campos tienen IDs únicos para facilitar la selección con Selenium.

## Instalación

1. Navega al directorio del proyecto:
```bash
cd web_selenium
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Ejecución

Para ejecutar la aplicación:
```bash
python app.py
```

La aplicación estará disponible en: `http://localhost:5000`

## Estructura del Proyecto

```
web_selenium/
├── app.py                 # Aplicación Flask principal
├── requirements.txt       # Dependencias de Python
├── README.md             # Este archivo
├── templates/            # Plantillas HTML
│   ├── base.html         # Plantilla base con navbar y footer
│   ├── home.html         # Página de inicio
│   └── contacto.html     # Página de contacto con formulario
└── static/               # Archivos estáticos
    └── style.css         # Estilos CSS
```

## Ejemplos de Uso con Selenium

### Navegar a Home
```python
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("http://localhost:5000")

# Encontrar elementos
title = driver.find_element(By.ID, "home-title")
button = driver.find_element(By.ID, "contact-button")
```

### Rellenar Formulario
```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
driver.get("http://localhost:5000/contacto")

# Rellenar campos
driver.find_element(By.ID, "nombre").send_keys("Juan Pérez")
driver.find_element(By.ID, "email").send_keys("juan@ejemplo.com")
driver.find_element(By.ID, "edad").send_keys("30")
driver.find_element(By.ID, "telefono").send_keys("+34 123 456 789")
driver.find_element(By.ID, "empresa").send_keys("Mi Empresa")
driver.find_element(By.ID, "presupuesto").send_keys("5000")

# Seleccionar opción
select = Select(driver.find_element(By.ID, "asunto"))
select.select_by_value("consulta")

# Escribir mensaje
driver.find_element(By.ID, "mensaje").send_keys("Este es mi mensaje de contacto")

# Aceptar términos
driver.find_element(By.ID, "terminos").click()

# Enviar formulario
driver.find_element(By.ID, "submit-btn").click()
```

## Notas para Pruebas

- Todos los elementos tienen IDs únicos y descriptivos
- Los campos tienen atributos como `name`, `type`, `placeholder` para mayor flexibilidad
- El formulario incluye validación tanto en HTML como en JavaScript
- La respuesta del servidor es en formato JSON para facilitar validaciones
