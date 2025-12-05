# -*- coding: utf-8 -*-

from odoo import models, fields, api


class AccountMove(models.Model):
    _inherit = 'account.move'

    is_immediate_payment = fields.Boolean(
        string='Es Pago Inmediato',
        compute='_compute_is_immediate_payment',
        store=False,
        help='Indica si el cliente tiene un término de pago inmediato (100% en día 0)'
    )

    @api.depends('partner_id', 'invoice_payment_term_id', 'move_type')
    def _compute_is_immediate_payment(self):
        """
        Calcula si el término de pago es 'Pago Inmediato':
        - Sin término de pago definido
        - O una sola línea con nb_days = 0 y value = 'percent' (100%)

        Solo aplica a facturas de cliente (out_invoice, out_refund)
        """
        for record in self:
            record.is_immediate_payment = False

            if record.move_type not in ('out_invoice', 'out_refund'):
                continue

            if not record.partner_id:
                continue

            payment_term = record.invoice_payment_term_id or record.partner_id.property_payment_term_id

            if not payment_term:
                record.is_immediate_payment = True
                continue

            lines = payment_term.line_ids
            if not lines:
                record.is_immediate_payment = True
                continue

            if len(lines) == 1:
                line = lines[0]
                if line.nb_days == 0 and line.value == 'percent':
                    record.is_immediate_payment = True
