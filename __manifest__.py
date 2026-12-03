# -*- coding: utf-8 -*-
{
	'name': 'Associated Products',
	'version': '20.0.1.0.0',
	'depends': ['base','sale'],
	'summary': 'Add associated products automaticallly to sale order',
	'author': 'Taarzan',
	'category': 'Sale',
	'license': 'LGPL-3',
	'sequence': 2,
	'installable': True,
	'description': 'Automatically add associated products to the sale order',
	'data': [
		'security/ir.access.csv',
		'views/res_partner_views.xml',
		'views/sale_order_views.xml',
	]
}