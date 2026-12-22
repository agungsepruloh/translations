# -*- coding: utf-8 -*-
{
    'name': "Account Translations",

    'summary': "Provide translated terms/labels for Accounting apps (Odoo 17)",

    'description': """
Offer translated strings for Odoo Accounting (Invoices, Journal Entries, etc.) to improve user experience in non-English languages. Includes .po files you can load/enable per language.
    """,

    'author': "Agung Sepruloh",
    'website': "https://github.com/agungsepruloh",
    'maintainers': ['agungsepruloh'],
    'license': 'AGPL-3',

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Accounting/Accounting',
    'version': '17.0.1.0.0',
    'price': 5.0,
    'currency': 'USD',

    # any module necessary for this one to work correctly
    'depends': ['base', 'account'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
    ],
    # only loaded in demonstration mode
    'demo': [],

    'images': ['static/description/banner.gif'],
    'application': True,
}

