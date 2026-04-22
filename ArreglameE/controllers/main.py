import json
from odoo import http
from odoo.http import request

class Main(http.Controller):

    @http.route('/api/examenes', type='http', auth="none")
    def obtener_examenes(self):
        examenes = request.env['examen.examen_e'].sudo().search([])
        data = {
            "examenes": [
                {
                    "nombre_alumno": examen.nombre_alumno,
                    "apellidos_alumno": examen.apellidos_alumno,
                    "modulo": examen.modulo,
                    "nota": examen.nota
                } 
                for examen in examenes
            ]
        }
        json_result=json.dumps(data)

        return request.make_response(json_result, headers=[('Content-Type', 'application/json')])