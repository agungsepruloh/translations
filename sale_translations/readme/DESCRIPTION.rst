Use clearer English labels and terms across Odoo Sales without editing views or source code. The module ships translation overrides that load with the language data, so quotations, orders, and related screens read more naturally for users.

Key Features
^^^^^^^^^^^^

- Apply translated labels and terms to sales screens
- Load translation overrides through the standard Odoo loader
- Cover quotations, sales orders, and invoice links
- Keep business logic unchanged while improving wording
- Extend translation coverage by adding more PO entries

Notes
^^^^^

- Requires Odoo Sales
- Loads only translation data without changing schema or workflow

Screenshots
^^^^^^^^^^^

1. Quotation form — the validity field is relabelled 'Valid Until' (normal quotation staying valid until 31 Jan 2027)

   .. image:: static/description/screenshots/screenshot_1.png
      :alt: Quotation form with the Valid Until label
      :width: 100%

2. Sent quotation — the same 'Valid Until' label when the validity date has already passed (edge case)

   .. image:: static/description/screenshots/screenshot_2.png
      :alt: Sent quotation with a past Valid Until date
      :width: 100%

3. Printed quotation — the report also shows 'Valid Until' instead of 'Expiration'

   .. image:: static/description/screenshots/screenshot_3.png
      :alt: Printed quotation report with the Valid Until label
      :width: 100%
