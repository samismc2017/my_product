from odoo import models, fields

class ProductCategory(models.Model):
    _inherit = "product.category"

    # Boolean field to mark category as restricted
    require_sale_manager_approval = fields.Boolean(
        string="Require Sales Manager Approval",
        help="If enabled, only Sales Managers can confirm Sales Orders with products from this category."
    )
