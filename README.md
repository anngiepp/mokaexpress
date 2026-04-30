# ☕ MokaExpress — API & Web App

<p align="center">
  <img src="https://img.shields.io/badge/Django-6.0-green?style=for-the-badge&logo=django">
  <img src="https://img.shields.io/badge/DRF-API-red?style=for-the-badge&logo=django">
  <img src="https://img.shields.io/badge/Python-3.14-blue?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge">
</p>

---

## ✨ Descripción

**MokaExpress** es un sistema web + API REST para la gestión de una cafetería.

Permite:

* Gestión de postres
* Clasificación por categorías
* Etiquetas (muchos a muchos)
* Registro de pedidos
* Consumo vía API REST

---

## 🚀 Tecnologías

* 🐍 Python
* 🌿 Django
* 🔌 Django Rest Framework
* 🗄️ SQLite
* 🎨 HTML + CSS

---

## ⚙️ Instalación y ejecución

```bash
git clone https://github.com/anngiepp/mokaexpress.git
cd mokaexpress

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate
python manage.py runserver
```

---

## 🌐 Rutas principales

### 🖥️ Frontend

* http://127.0.0.1:8000/postres/
* http://127.0.0.1:8000/pedidos/

### ⚙️ Panel Admin

* http://127.0.0.1:8000/admin/

### 🔌 API REST

* http://127.0.0.1:8000/api/v1/postres/
* http://127.0.0.1:8000/api/v1/categorias/
* http://127.0.0.1:8000/api/v1/etiquetas/

---

## 📸 Evidencias del funcionamiento

![📸](./img/evidencia01.png)

### 🧁 Lista de Postres

![Postres](./img/evidencia02.png)

---

### 🏷️ Postres con Categoría

![Categoría](./img/evidencia03.png)

---

### 🔄 CRUD en funcionamiento

![CRUD](./img/evidencia04.png)

---

### 🔌 API REST funcionando

![API](img/evidencia05.png)

---

### ⚙️ Panel Admin

![Admin](img/evidencia06.png)

---

### 🗄️ Registros en base de datos

![DB](img/evidencia07.png)

---

### 🛒 Vista de Pedidos

![Pedidos](img/evidencia08.png)

---

## 🧠 Modelo de datos (resumen)

* **Postre**
* **Categoria** (1:N)
* **Etiqueta** (N:M)
* **Pedido** (N:M con Postre)

---

## 🔥 Funcionalidades

✔ CRUD completo de Postres
✔ CRUD de Categorías
✔ Etiquetas (ManyToMany)
✔ API REST (GET, POST, PUT, DELETE)
✔ Filtros básicos
✔ Gestión de pedidos
✔ Carga automática de datos

---

## 📦 Ejemplo JSON

```json
{
  "id": 1,
  "nombre": "Torta de Chocolate",
  "precio": "15.00",
  "categoria": 1,
  "categoria_nombre": "Tortas",
  "etiquetas": [1, 2],
  "etiquetas_detalle": [
    { "id": 1, "nombre": "Vegano" },
    { "id": 2, "nombre": "Premium" }
  ]
}
```

---

## ✩⋆ Conclusión

Se desarrolló un sistema completo integrando frontend, backend y API REST, aplicando buenas prácticas básicas.
El proyecto demuestra cómo estructurar una aplicación real escalable para gestión de productos y pedidos.

---

<p align="center">
  ✨ Proyecto desarrollado con Django + DRF ✨
</p>
