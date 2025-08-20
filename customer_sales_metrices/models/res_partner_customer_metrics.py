from odoo import fields,api,models

class ResPartnerCustomerMetrices(models.Model):
    _name = 'res.partner.customer_metrics'
    customer_id=fields.Many2one('res.partner',required=True,String='Customer')
    total_sales=fields.Float('Total Sales',compute='_amount_total',store=True)
    order_count=fields.Integer('orders count')

    # In your res.partner.customer_metrics model file
    _sql_constraints = [
        ('customer_id_uniq', 'unique(customer_id)', 'A customer metrics record already exists for this partner!')
    ]

    @api.depends('customer_id.sale_order_ids.amount_total')
    def _amount_total(self):
        for rec in self:
            #get first all orders of this customer
            orders = self.env["sale.order"].search([("partner_id", "=", rec.customer_id.id)])
            #then get from amount_total value from this orders and sum them then store it in total_sales field
            rec.total_sales = sum(orders.mapped("amount_total"))
            rec.order_count = len(orders)

   # model method that we will use it in the js component
    @api.model
    def get_top_customers(self, limit=5):

        #get top 5 customers
        top_customers = self.search(
            [],
            order="total_sales desc",
            limit=limit
        )
        result = []

        #loop on the 5 records and return it's values in dic
        for rec in top_customers:
            result.append({
                "customer": rec.customer_id.name,
                "total_sales": rec.total_sales,
                "order_count": rec.order_count,
            })
        return result

