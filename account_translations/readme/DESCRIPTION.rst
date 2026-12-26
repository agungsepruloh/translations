Use clearer English labels and terms across Odoo Accounting without editing views or source code. The module ships translation overrides that load with the language data, so accounting screens read more naturally for users.

Key Features
^^^^^^^^^^^^

- Apply translated labels and terms to accounting screens
- Load translation overrides through the standard Odoo loader
- Cover invoices, journal entries, and payment views
- Keep business logic unchanged while improving wording
- Extend translation coverage by adding more PO entries

Notes
^^^^^

- Requires Odoo Accounting
- Loads only translation data without changing schema or workflow

Screenshots
^^^^^^^^^^^

1. Journal Items — item lines carry the clearer 'Line Description' label (stock: 'Label')

   .. image:: static/description/screenshots/screenshot_1.png
      :alt: Journal Items list with the Line Description column
      :width: 100%

2. Invoices list — the due date column reads 'Payment Due Date' (stock: 'Due Date')

   .. image:: static/description/screenshots/screenshot_2.png
      :alt: Invoices list with the Payment Due Date column
      :width: 100%

3. Customer payment — the memo field is labelled 'Payment Memo' (stock: 'Memo')

   .. image:: static/description/screenshots/screenshot_3.png
      :alt: Customer payment form with the Payment Memo label
      :width: 100%
