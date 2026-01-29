{
    "name": "Sale Product Category Lock",
    "version": "18.0.2.0.0",
    "category": "Sales",
    "summary": "Request and manage approval for restricted product categories in Sales Orders.",
    "description": """\
This module adds category-based approval control to Odoo Sales.
- Mark product categories as requiring Sales Manager approval
- Normal users can request approval from the quotation
- Sales Managers can approve or reject (with reason)
- Confirmation is blocked until approved
""",
    "author": "NerithonX Technologies (Pvt.) Ltd",
    "license": "OPL-1",
    "price": 5.0,
    "currency": "USD",
    "depends": ["sale", "product", "mail"],
    "data": [
        "security/ir.model.access.csv",
        "views/product_category_views.xml",
        "views/sale_order_views.xml"
    ],
    "images": [
        "static/description/banner.png",
    ],
    # "icon": "static/description/icon.png",
    "installable": True,
    "application": False
}
