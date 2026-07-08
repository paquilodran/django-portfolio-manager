# 📈 Dashboard de Portafolio de Inversiones

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![Django](https://img.shields.io/badge/Django-green?style=for-the-badge&logo=django)
![MySQL](https://img.shields.io/badge/MySQL-005C84?style=for-the-badge&logo=mysql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2CA5E0?style=for-the-badge&logo=docker&logoColor=white)

Plataforma Full-Stack diseñada para gestionar, visualizar y administrar un portafolio de inversiones y acciones. El sistema procesa transacciones (compras/ventas) y calcula en tiempo real métricas financieras clave.

---

## ✨ Características Principales

- **Gestión de Transacciones:** Registro preciso de compras y ventas de acciones.
- **Cálculos Financieros Robustos:** Cálculo del Precio Promedio Ponderado de compra sin verse afectado por ventas.
- **Reglas de Negocio Estrictas:** Prevención de ventas en corto (no se puede vender más de lo que se posee).
- **Entorno Estandarizado:** Orquestación completa con Docker y Docker Compose.
- **Arquitectura Limpia:** Separación estricta de la lógica de negocio (`services.py`) de la capa de presentación (vistas).

---

## 🚀 Requisitos Previos

Asegúrate de tener instalados los siguientes componentes en tu sistema:
- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/)

---

## 🛠️ Instalación y Configuración Local

Sigue estos pasos para desplegar el proyecto en tu entorno local:

**1. Clonar el repositorio:**
```bash
git clone https://github.com/paquilodran/django-portfolio-manager.git
cd django-portfolio-manager
```

**2. Configurar variables de entorno:**
```bash
cp .env.example .env
```

**3. Levantar los contenedores (Construcción y ejecución en segundo plano):**
```bash
docker compose up --build -d
```

**4. Aplicar las migraciones a la base de datos:**
```bash
docker compose exec web python manage.py makemigrations portafolio
docker compose exec web python manage.py migrate
```

**5. Crear usuario administrador:**
```bash
docker compose exec web python manage.py createsuperuser
```

**6. Ejecutar pruebas unitarias (Testing):**
```bash
docker compose exec web python manage.py test
```

---

## 🌐 Endpoints y URLs de Acceso

Una vez que los contenedores estén corriendo, puedes acceder a:

| Sección | URL |
|---------|-----|
| **Dashboard Principal** | [http://localhost:8000/](http://localhost:8000/) |
| **API: Transacciones** | [http://localhost:8000/api/transacciones/](http://localhost:8000/api/transacciones/) |
| **API: Resumen Portafolio** | [http://localhost:8000/api/portafolio/resumen/](http://localhost:8000/api/portafolio/resumen/) |
| **Panel de Administración** | [http://localhost:8000/admin/](http://localhost:8000/admin/) |

---

## 🧠 Decisiones Técnicas y Arquitectura

Para asegurar la calidad y escalabilidad del proyecto, se tomaron las siguientes decisiones:

1. **Precisión Financiera (Uso de `Decimal`):** 
   Se evita por completo el uso de tipos `float`. Todos los montos financieros se calculan con `Decimal` para garantizar precisión milimétrica en operaciones monetarias.
2. **Lógica de Negocio Aislada (`services.py`):** 
   Los cálculos del portafolio y validaciones residen en servicios independientes. Esto desacopla el código de las vistas, haciéndolo altamente testeable y reutilizable.
3. **Restricción de Ventas en Corto:** 
   El sistema valida rigurosamente que las órdenes de venta nunca superen las existencias reales guardadas en el portafolio.
4. **Precio Promedio Ponderado:** 
   El precio promedio de compra se calcula usando de manera exclusiva el histórico de transacciones de COMPRA, por lo que las ventas solo alteran la cantidad total, no el rendimiento histórico.

---
*Proyecto desarrollado para demostración técnica.*
