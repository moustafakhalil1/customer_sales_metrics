{
    'name': 'Customer sales metrics',
    'author': 'Moustafa Khalil',
    'depends': ['base', 'sale'],
    'data': [
        'security/ir.model.access.csv',
        'views/res_partner_customer_metrics_view.xml',
        'views/top_customers_view.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'customer_sales_metrices/static/**/*',
        ],
        'web.assets_qweb': [
            'customer_sales_metrices/static/**/*',
        ],
    }
}
