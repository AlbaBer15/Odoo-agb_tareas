#  Módulo Odoo – agb_tareas

**Proyecto final del módulo SGE (2º DAM)**  
Desarrollado por **Alba G. Bernal**  

---

##  Descripción

`agb_tareas` es un módulo personalizado para **Odoo 16** que permite gestionar proyectos, tareas, miembros y etiquetas dentro de una empresa o equipo de trabajo.  
Incluye funcionalidades avanzadas como vistas Kanban personalizadas, chatter para comunicación interna, cálculo de días restantes, control de permisos y más.

Este proyecto forma parte del **módulo de Sistemas de Gestión Empresarial (SGE)**, desarrollado dentro del entorno Docker con PostgreSQL y Odoo.

---

## Tecnologías utilizadas

-  **Python 3**
-  **Odoo 16**
-  **PostgreSQL**
-  **Docker / Docker Compose**
-  **Visual Studio Code**
-  **Git y GitHub**

---

##  Funcionalidades principales

- Creación y gestión de **proyectos** y **tareas**
- Asignación de **miembros** con imagen tipo avatar
- Clasificación por **prioridad** y **etiquetas de color**
- Vista **Kanban avanzada** con arrastrar y soltar
- Integración con **Chatter** para comentarios y seguimiento
- **Restricciones SQL y Python** para evitar errores de datos
- **Permisos por rol** (usuario / administrador)
- **Cálculo automático** de días restantes y tareas por proyecto
- Icono personalizado del módulo

##  Ejecución con Docker

1. Clona este repositorio:
   ```bash
   git clone https://github.com/tuusuario/SGE-Odoo-agb_tareas.git
   cd SGE-Odoo-agb_tareas

2. Levanta el entorno con:
  docker-compose up -d

3. Accede desde del navegador a : http://localhost:8069

4. Crea una base de datos y activa el módulo agb_tareas desde la vista de Apps.

## Documentación

Consulta el desarrollo completo (metodología SCRM, requisitos, diagramas y extras) en el apartado de documentación con un archivo PDF completo.

## Autoría
Alba G. Bernal
2º DAM - Sistemas de Gestión Empresarial
Curso 2024-2025

## Licencia 
Este proyecto se distribuye bajo la Licencia Pública General GNU v3.0.
Consultar archivo [LICENSE](./LICENSE) para más información.


