from odoo import api, fields, models, _
from odoo.exceptions import UserError


class SaleOrderRejectWizard(models.TransientModel):
    _name = "sale.order.reject.wizard"
    _description = "Sale Order Reject Wizard"

    order_id = fields.Many2one("sale.order", required=True, readonly=True)
    reason = fields.Text(string="Rejection Reason", required=True)

    def action_reject(self):
        self.ensure_one()
        order = self.order_id

        # Only Sales Managers or Administrators can reject
        if not (self.env.user.has_group("sales_team.group_sale_manager") or self.env.user.has_group("base.group_system")):
            raise UserError(_("Only Sales Managers can reject approval requests."))

        order.action_reject(reason=self.reason)
        return {"type": "ir.actions.act_window_close"}
