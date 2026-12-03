# -*- coding: utf-8 -*-
from odoo import fields,models,api
from odoo.exceptions import ValidationError
from odoo.orm.commands import Command


class SaleOrder(models.Model):
	_inherit = 'sale.order'
	
	add_products = fields.Boolean(string='Add Associated Products', default=False, copy=False)
	
	@api.onchange('add_products')
	def _onchange_add_products(self):
		records = self.sudo().partner_id.associated_product_ids
		if not self.partner_id.associated_product_ids and self.add_products:
			raise ValidationError('This Customer does not have any Associated Products.')

		elif self.add_products and self.partner_id.associated_product_ids:
			print('in elif')
			self.order_line = [
				Command.create({
					'product_id': rec.id,
					'product_uom_qty': 1,
					'price_unit': rec.lst_price,
				})
				for rec in records
			]

		else:
			print('in else')

			products = self.env['sale.order.line'].search([('product_id','in',self.partner_id.associated_product_ids),('order_id.partner_id','=',self.partner_id)])
			self.order_line = [
				Command.unlink(record.id)
				for record in products
			]
	