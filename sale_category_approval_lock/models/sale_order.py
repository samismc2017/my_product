from odoo import api, fields, models, _
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = "sale.order"

    approval_state = fields.Selection([
        ("not_required", "Not Required"),
        ("to_approve", "To Approve"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
    ], string="Approval Status", default="not_required", tracking=True, copy=False)

    approval_required = fields.Boolean(string="Approval Required", compute="_compute_approval_required", store=True)
    approval_requested_by = fields.Many2one("res.users", string="Requested By", readonly=True, tracking=True, copy=False)
    approval_requested_on = fields.Datetime(string="Requested On", readonly=True, tracking=True, copy=False)
    approval_rejected_reason = fields.Text(string="Rejection Reason", readonly=True, tracking=True, copy=False)

    @api.depends("order_line.product_id", "order_line.product_id.categ_id", "order_line.product_id.categ_id.require_sale_manager_approval")
    def _compute_approval_required(self):
        for order in self:
            required = any(
                line.product_id
                and line.product_id.categ_id
                and line.product_id.categ_id.require_sale_manager_approval
                for line in order.order_line
            )
            order.approval_required = required

            # Keep state consistent when approval is not required
            if not required and order.approval_state != "not_required":
                order.approval_state = "not_required"
                order.approval_requested_by = False
                order.approval_requested_on = False
                order.approval_rejected_reason = False

            # If approval becomes required again and state was not_required, keep it as not_required
            # until user requests approval.

    def _is_manager_or_admin(self):
        self.ensure_one()
        return (
            self.env.user.has_group("sales_team.group_sale_manager")
            or self.env.user.has_group("base.group_system")
        )

    def _restricted_product_names(self):
        self.ensure_one()
        restricted_lines = self.order_line.filtered(
            lambda l: l.product_id
            and l.product_id.categ_id
            and l.product_id.categ_id.require_sale_manager_approval
        )
        return ", ".join(restricted_lines.mapped("product_id.display_name"))

    def action_request_approval(self):
        for order in self:
            if not order.approval_required:
                order.write({"approval_state": "not_required"})
                continue

            # If already approved, no need to request again
            if order.approval_state == "approved":
                continue

            order.write({
                "approval_state": "to_approve",
                "approval_requested_by": self.env.user.id,
                "approval_requested_on": fields.Datetime.now(),
                "approval_rejected_reason": False,
            })

            # Post to chatter
            order.message_post(
                body=_("Approval requested by <b>%s</b>.") % (self.env.user.name),
                subtype_xmlid="mail.mt_note",
            )

            # Schedule activities for Sales Managers
            managers = self.env.ref("sales_team.group_sale_manager").users
            if managers:
                activity_type = self.env.ref("mail.mail_activity_data_todo")
                note = _("This quotation contains restricted product categories and requires your approval.")
                if order._restricted_product_names():
                    note += "<br/><br/><b>%s</b><br/>%s" % (_("Restricted Products:"), order._restricted_product_names())

                for u in managers:
                    order.activity_schedule(
                        activity_type_id=activity_type.id,
                        user_id=u.id,
                        summary=_("Sale Order Approval Required"),
                        note=note,
                    )

        return True

    def action_open_reject_wizard(self):
        self.ensure_one()
        if not self._is_manager_or_admin():
            raise UserError(_("Only Sales Managers can reject approval requests."))

        return {
            "type": "ir.actions.act_window",
            "name": _("Reject Approval"),
            "res_model": "sale.order.reject.wizard",
            "view_mode": "form",
            "target": "new",
            "context": {"default_order_id": self.id},
        }

    def action_approve(self):
        for order in self:
            if not order._is_manager_or_admin():
                raise UserError(_("Only Sales Managers can approve requests."))

            order.write({
                "approval_state": "approved",
                "approval_rejected_reason": False,
            })

            # Close manager activities
            order.activity_feedback(["mail.mail_activity_data_todo"])

            order.message_post(
                body=_("Approved by <b>%s</b>.") % (self.env.user.name),
                subtype_xmlid="mail.mt_note",
            )

        return True

    def action_reject(self, reason=None):
        for order in self:
            if not order._is_manager_or_admin():
                raise UserError(_("Only Sales Managers can reject requests."))

            order.write({
                "approval_state": "rejected",
                "approval_rejected_reason": reason or "",
            })

            order.activity_feedback(["mail.mail_activity_data_todo"])

            msg = _("Rejected by <b>%s</b>.") % (self.env.user.name)
            if reason:
                msg += "<br/><br/><b>%s</b><br/>%s" % (_("Reason:"), (reason or ""))
            order.message_post(body=msg, subtype_xmlid="mail.mt_note")

        return True

    def action_confirm(self):
        for order in self:
            if order.approval_required:
                # If rejected, block confirmation for everyone (until re-request & approved)
                if order.approval_state == "rejected":
                    raise UserError(_("This quotation is rejected. Please request approval again after changes."))

                # Non managers must have approved state
                if not order._is_manager_or_admin():
                    if order.approval_state != "approved":
                        restricted = order._restricted_product_names()
                        raise UserError(_(
                            "Manager approval is required before confirming this Sales Order."
                            "\n\nRestricted Products: %s"
                            "\n\nPlease click 'Request Approval'."
                        ) % (restricted or "-"))

                # Managers/Admin can confirm directly; mark as approved automatically for traceability
                if order._is_manager_or_admin() and order.approval_state not in ("approved", "not_required"):
                    order.approval_state = "approved"

        return super().action_confirm()
