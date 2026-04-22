# -*- coding: utf-8 -*-
from odoo import models, fields

class Examen(models.Model):
    _name = 'examen.examen_e'
    _description = 'Modelo para gestionar exámenes'
    _rec_name = 'nombre_alumno'
    
    nombre_alumno = fields.Char(string="Nombre del Alumno", required=True)
    apellidos_alumno = fields.Char(string="Apellidos del Alumno", required=True)
    modulo = fields.Selection([
        ('add', 'Acceso a Datos'),
        ('dint', 'Desarrollo de Interfaces'),
        ('pmdm', 'Programación Multimedia y Dispositivos Móviles'),
        ('psp', 'Programación de Servicios y Procesos'),
        ('sge', 'Sistemas de Gestión Empresarial'),
        ('eie', 'Empresa e Iniciativa Emprendedora'),
        ('proyecto', 'Proyecto de Desarrollo de Aplicaciones Multiplataforma'),
        ('ingles', 'Horario Reservado para el Módulo en Inglés'),
        ('fct', 'Formación en Centros de Trabajo')
    ], string="Módulo", required=True)
    nota = fields.Float(string="Nota")
