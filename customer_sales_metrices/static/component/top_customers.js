odoo.define('customer_sales_metrices.customer_dashboard', function (require) {
   'use strict';
   var AbstractAction = require('web.AbstractAction');
   var core = require('web.core');
   var rpc = require('web.rpc');
   var QWeb = core.qweb;
   var SaleCustom = AbstractAction.extend({
   template: 'topcustomer',
       events: {
       },
       init: function(parent, action) {
           this._super(parent, action);
       },
       start: function() {
           var self = this;
           self.load_data();
       },
       load_data: function () {
           var self = this;
                   var self = this;
                   self._rpc({
                       model: 'res.partner.customer_metrics',
                       method: 'get_top_customers',
                       args: [],
                   }).then(function(datas) {
                       self.$('.table_view').html(QWeb.render('customer_sales_metrices.CustomerKanbanDashboard', {
                customers : datas,
                       }));
                   });
           },
   });
   core.action_registry.add("customer_dashboard", SaleCustom);
   return SaleCustom;
});
