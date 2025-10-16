import pygraphviz as pgv

# Create directed graph
G = pgv.AGraph(strict=False, directed=True, splines=True)

# ===========================
# MODULE: Accounts
# ===========================
with G.subgraph(name="cluster_accounts") as c:
    # FIX: Using c.graph_attr.update(...) to set subgraph cluster attributes
    c.graph_attr.update(label="Accounts Module", style="dashed", color="blue")
    G.add_node("AccountType", shape="record",
               label="{AccountType|+ id : PK\l+ name\l+ report_type\l}", style="filled", fillcolor="#F0F8FF")
    G.add_node("Account", shape="record",
               label="{Account|+ id : PK\l+ name\l+ code\l+ type\l+ user_type_id : FK -> AccountType\l+ reconcile\l+ company_id\l}", style="filled", fillcolor="#F5F5DC")

# ===========================
# MODULE: Journals
# ===========================
with G.subgraph(name="cluster_journals") as c:
    c.graph_attr.update(label="Journals Module", style="dashed", color="green")
    G.add_node("Journal", shape="record",
               label="{Journal|+ id : PK\l+ name\l+ code\l+ type\l+ company_id\l+ default_debit_account_id : FK -> Account\l+ default_credit_account_id : FK -> Account\l}", style="filled", fillcolor="#E6E6FA")
    G.add_node("JournalEntry", shape="record",
               label="{JournalEntry|+ id : PK\l+ journal_id : FK -> Journal\l+ date\l+ ref\l+ partner_id : FK -> Partner\l+ state\l+ company_id\l+ move_type\l}", style="filled", fillcolor="#E0FFFF")
    G.add_node("JournalEntryLine", shape="record",
               label="{JournalEntryLine|+ id : PK\l+ move_id : FK -> JournalEntry\l+ account_id : FK -> Account\l+ partner_id : FK -> Partner\l+ debit\l+ credit\l+ name\l+ analytic_account_id : FK -> AnalyticAccount\l+ tax_ids\l}", style="filled", fillcolor="#FFE4E1")

# ===========================
# MODULE: Partners / Customers / Vendors
# ===========================
with G.subgraph(name="cluster_partners") as c:
    c.graph_attr.update(label="Partners Module", style="dashed", color="orange")
    G.add_node("Partner", shape="record",
               label="{Partner|+ id : PK\l+ name\l+ email\l+ customer_rank\l+ supplier_rank\l+ company_id\l+ property_account_receivable_id : FK -> Account\l+ property_account_payable_id : FK -> Account\l>}", style="filled", fillcolor="#FFFACD")

# ===========================
# MODULE: Products / Sales (Invoice Removed)
# ===========================
with G.subgraph(name="cluster_products") as c:
    c.graph_attr.update(label="Products / Sales Module", style="dashed", color="purple")
    G.add_node("ProductCategory", shape="record",
               label="{ProductCategory|+ id : PK\l+ name\l+ parent_id : FK -> ProductCategory\l}", style="filled", fillcolor="#E6E6FA")
    G.add_node("Product", shape="record",
               label="{Product|+ id : PK\l+ name\l+ type\l+ list_price\l+ expense_account_id : FK -> Account\l+ income_account_id : FK -> Account\l+ category_id : FK -> ProductCategory\l>}", style="filled", fillcolor="#AFEEEE")
    # Invoice node removed
    G.add_node("Payment", shape="record",
               label="{Payment|+ id : PK\l+ partner_id : FK -> Partner\l+ journal_id : FK -> Journal\l+ payment_type\l+ amount\l+ payment_date\l+ state\l}", style="filled", fillcolor="#FFE4B5")

# ===========================
# MODULE: Analytic (Taxes Removed)
# ===========================
with G.subgraph(name="cluster_analytic") as c:
    c.graph_attr.update(label="Analytic Module", style="dashed", color="red") # Label updated
    G.add_node("AnalyticAccount", shape="record",
               label="{AnalyticAccount|+ id : PK\l+ name\l+ code\l+ parent_id : FK -> AnalyticAccount\l+ plan_id\l}", style="filled", fillcolor="#D8BFD8")
    # Tax node removed

# ===========================
# RELATIONSHIPS / FK (Invoice and Tax relationships removed)
# ===========================
G.add_edge("AccountType", "Account", label="1:N", arrowhead="crow")
G.add_edge("Account", "JournalEntryLine", label="1:N", arrowhead="crow")
G.add_edge("Journal", "JournalEntry", label="1:N", arrowhead="crow")
G.add_edge("Partner", "JournalEntry", label="0..N", arrowhead="crow")
G.add_edge("Partner", "JournalEntryLine", label="0..N", arrowhead="crow")
G.add_edge("JournalEntry", "JournalEntryLine", label="1:N", arrowhead="crow")
G.add_edge("AnalyticAccount", "JournalEntryLine", label="0..N", arrowhead="crow")
G.add_edge("Account", "Product", label="1:N", arrowhead="crow")  # expense/income accounts
G.add_edge("ProductCategory", "Product", label="1:N", arrowhead="crow")
# Invoice relationships removed:
# G.add_edge("Partner", "Invoice", label="1:N", arrowhead="crow")
# G.add_edge("Journal", "Invoice", label="1:N", arrowhead="crow")
G.add_edge("Partner", "Payment", label="1:N", arrowhead="crow")
G.add_edge("Journal", "Payment", label="1:N", arrowhead="crow")
# Tax relationship removed:
# G.add_edge("Tax", "JournalEntryLine", label="0..N", arrowhead="crow")

# ===========================
# LAYOUT & EXPORT PDF
# ===========================
G.layout(prog="dot")
G.draw("accounting_simplified_erd.pdf")
print("✅ Simplified accounting ER diagram (Invoice and Tax removed) saved as accounting_simplified_erd.pdf")