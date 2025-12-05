# -*- coding: utf-8 -*-
{
    'name': 'Adroc - Payment Warning',
    'version': '19.0.1.0.0',
    'category': 'Accounting',
    'summary': 'Banner de advertencia para clientes sin crédito',
    'description': """
        Módulo que agrega un banner de advertencia cuando el cliente tiene configurado
        un término de pago inmediato (100% a pagar en día 0).

        El banner se muestra en:
        - Embarques (mrdc.shipment)
        - Cuentas Ajenas (mrdc.external_account)
        - Facturas de Cliente (account.move)
    """,
    'author': 'Adroc',
    'depends': [
        'account',
        'mrdc_shipment_base',
        'mrdc_shipment_importer_exporter',
    ],
    'data': [
        'views/mrdc_shipment_views.xml',
        'views/mrdc_external_account_views.xml',
        'views/account_move_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
