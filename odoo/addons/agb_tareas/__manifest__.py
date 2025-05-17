# -*- coding: utf-8 -*-
{
    'name': "agb_tareas",

    'summary': "Gestión de proyectos, tareas y miembros para la optimización de recursos y planificación.",

    'description': """
Este módulo tiene la capacidad de gestionar diferentes labores de organización de forma visual, facilitando la adaptación y visualización de tareas a realizar, su importancia y adaptación para crear un plan de acción
    """,

    'author': "Alba Bernal",
    'website': "https://github.com/AlbaBer15/SGE-devV-16/tree/develop",
    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Services',
    'version': '17.0.0.1',

    # any module necessary for this one to work correctly
    'depends': ['base', 'mail', 'web'],

    # always loaded
    'data': [
        
        'security/ir.model.access.csv',
        'views/etiqueta_views.xml',
        'views/menu.xml',
        'views/miembro_views.xml',
        'views/proyecto_views.xml',
        'views/tarea_views.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    
    'license': 'LGPL-3',
    'installable': True,
    'application': True,
    'auto_install': False,
    'images': ['static/description/icon.png'],
}

