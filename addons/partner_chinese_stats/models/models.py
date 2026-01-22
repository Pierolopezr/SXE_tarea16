# -*- coding: utf-8 -*-
import datetime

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
        for record in self:
            if  record.f_nac:
                record.edad = 130

    @api.depends('f_nac')
    def _calcular_chinada(self):
        for record in self:
            if record.f_nac:
                record.signo_chino = "Sin signo"




