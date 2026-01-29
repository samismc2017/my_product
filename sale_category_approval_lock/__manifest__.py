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
    "author": "Sami Khan",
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
        "static/description/icon.png",
        "static/description/1.png",
        "static/description/2.png",
        "static/description/3.png",
        "static/description/4.png",
        "static/description/5.png",
        "static/description/6.png",
        "static/description/7.png",
        "static/description/8.png",
        "static/description/9.png",
        "static/description/10.png",
        "static/description/11.png",
        "static/description/12.png",
        "static/description/13.png",
        "static/description/14.png",
        "static/description/15.png",
        "static/description/16.png",
        "static/description/17.png",
        "static/description/18.png",
        "static/description/19.png"
    ],
    # "icon": "static/description/icon.png",
    "installable": True,
    "application": False
}
