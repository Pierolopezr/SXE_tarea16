# -*- coding: utf-8 -*-

from odoo import models, fields, api


class partner_chinese_stats(models.Model):
    #funciona "como un import"
    _inherit = 'res.partner'
    f_nac = fields.Date("Fecha de nacimiento")
    #NO SE DEBE ALMACENAR LA EDAD EN LA BD, ES MALA PRAXIS, PERO LO HACEMOS CON FINES DE APRENDIZAJE
    edad = fields.Integer(string="Edad", readonly=True, compute="_calcular_edad", store=True)
        #readonly : solo lectura
    signo_chino = fields.Char(string="Signo Chino", readonly=True, compute="_calcular_chinada", store=True)


    @api.depends('f_nac')
    def _calcular_edad(self):
     # Los métodos compute pueden recibir varios regustros a la vez.
     # Por eso SIEMPRE debemos iterar sobre self.
        for record in self:
         # Nos aseguramos que existe la fecha de nacimiento
            if record.f_nac:
             #Inserta aquí el código para calcular la edad
             record.edad = 130

    @api.depends('f_nac')
    def _calcular_chinada(self):
        for record in self:
            # Nos aseguramos que existe la fecha de nacimiento
            if record.f_nac:
                #Inserta aquí el código para calcular la edad
                record.signo_chino = "Sin signo"




