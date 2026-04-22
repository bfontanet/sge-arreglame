# -*- coding: utf-8 -*-
{
    'name': "Gestión de Exámenes A - Cambiado",
    'summary': "Módulo para gestionar exámenes y calificaciones",
    'description': "Registro de exámenes, alumnos, módulos impartidos y calificaciones.",
    'author': "Bego Fontanet",
    'website': "",
    'application': True,
    'category': 'Education',
    'version': '0.1',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'data/sample.xml',
    ]
}
