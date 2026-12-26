# -*- coding: utf-8 -*-
{
    'name': "Sale Translations",

    'summary': "Provide translated terms/labels for Sales apps (Odoo 19)",

    'description': """
Offer translated strings for Odoo Sales (Quotations, Orders, Invoices links, etc.) to improve user experience in non-English languages. Includes .po files you can load/enable per language.
    """,

    'author': "Agung Sepruloh",
    'maintainers': ['agungsepruloh'],
    'license': 'AGPL-3',

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Sales',
    'version': '19.0.1.0.0',

    # any module necessary for this one to work correctly
    'depends': ['base', 'sale'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
    ],
    # only loaded in demonstration mode
    'demo': ['demo/demo_data.xml'],

    'images': ['static/description/banner.gif'],
    'application': True,
    'price': 5.0,
    'currency': 'USD'
}
