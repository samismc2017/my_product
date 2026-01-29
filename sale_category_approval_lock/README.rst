Sale Product Category Lock
==========================

Sale Product Category Lock adds a simple approval workflow on Sales Orders when products belong to restricted
product categories.

When a quotation contains products from categories marked as **Require Sales Manager Approval**:

- Normal users cannot confirm the quotation.
- Users can click **Request Approval** from the quotation.
- Sales Managers receive a notification (activity) and can **Approve** or **Reject** (with reason).
- Confirmation is blocked until approved.

Key Features
------------
* Category-based approval control (Product Categories)
* Request Approval button for normal users
* Approve / Reject actions for Sales Managers (Reject includes reason)
* Activity notification sent to Sales Managers
* Chatter messages for traceability
* Compatible with Odoo 17 and Odoo 18 (Single Company)

Installation
------------
1. Copy the module folder to your addons path.
2. Update the Apps list.
3. Install **Sale Product Category Lock**.

Configuration
-------------
1. Go to **Sales → Products → Product Categories**
2. Open a category and enable **Require Sales Manager Approval**

Usage
-----
1. Create a Quotation (Sales → Orders → Quotations)
2. Add products belonging to a restricted category
3. Click **Request Approval**
4. Sales Manager opens the quotation and clicks **Approve** or **Reject**
5. After approval, confirm the quotation

Security / Access
-----------------
- **Approve / Reject** is limited to Sales Managers / Administrators.
- Normal users can request approval but cannot confirm until approved.

Screenshots
-----------
All screenshots are located in:

```
sale_category_approval_lock/static/description/
```

Procedure screenshots (sequence):
- 1.png
- 2.png
- 3.png
- 4.png
- 5.png
- 6.png
- 7.png
- 8.png
- 9.png
- 10.png
- 11.png
- 12.png
- 13.png
- 14.png
- 15.png
- 16.png
- 17.png
- 18.png
- 19.png

Other App Store images:
- banner.png
- icon.png

Compatibility
-------------
* Odoo 17 Community / Enterprise
* Odoo 18 Community / Enterprise
* Single Company

License
-------
OPL-1

Support
-------
For support or customization, contact the author.
