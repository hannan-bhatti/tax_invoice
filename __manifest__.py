{
    'name': 'Sale Tax Invoice Report',
    'version': '19.0.1.0.0',
    'summary': 'Adds a dedicated Tax Invoice report for customer invoices.',
    'description': """
Tax Invoice Report
==================

This module adds a dedicated **Tax Invoice** report for customer invoices.

Features:
----------
* Adds a new "Tax Invoice" option in the Print menu.
* Uses the standard Odoo invoice layout.
* Displays "Tax Invoice" as the report title.
* Maintains full compatibility with Odoo Accounting.
* No changes are made to the default Invoice report.

Compatible with:
----------------
* Odoo 19 Community
* Odoo 19 Enterprise
""",
    'author': 'Azentra Consulting',
    'website': 'https://azentraconsulting.vercel.app',
    'category': 'Accounting/Reporting',
    'license': 'LGPL-3',
    'depends': [
        'account',
    ],
    'data': [
        'report/tax_invoice_report.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}