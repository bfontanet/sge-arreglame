import json
from odoo import http
from odoo.http import request, Response

class ExamenController(http.Controller):

    @http.route('/api/examenes', auth="public", type='http', methods=['GET'])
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
        return Response(json.dumps(data), content_type='application/json', status=200)
