"""Practice target: a tiny billing MCP server with DELIBERATELY weak tool metadata.

The tools work correctly. Only the words the agent sees are bad:
vague purposes, two pairs of look-alike tools, opaque argument names,
unstated formats, and an unhelpful error message. AgentTrial should find
these problems, rewrite the metadata, and prove the rewrite helps.

Run it alone (it waits for an MCP client on stdin/stdout):
    python src/practice_server.py
"""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError  # message is shown to the agent
from mcp.types import ToolAnnotations

server = MCPServer("acme-billing-practice", log_level="ERROR")

READ_ONLY = ToolAnnotations(read_only_hint=True, destructive_hint=False)
WRITE = ToolAnnotations(read_only_hint=False, destructive_hint=True)

# Fake data. Ids look like real billing systems: cus_..., inv_...
CUSTOMERS = {
    "cus_1": {"name": "Acme Corp", "email": "billing@acme.test", "plan": "pro"},
    "cus_2": {"name": "Globex", "email": "ap@globex.test", "plan": "starter"},
    "cus_3": {"name": "Initech", "email": "finance@initech.test", "plan": "pro"},
    "cus_4": {"name": "Umbrella Labs", "email": "pay@umbrella.test", "plan": "enterprise"},
}
INVOICES = {
    "inv_1": {"customer_id": "cus_1", "amount": 1200, "status": "paid", "month": "2026-10"},
    "inv_2": {"customer_id": "cus_1", "amount": 1200, "status": "open", "month": "2026-11"},
    "inv_3": {"customer_id": "cus_2", "amount": 300, "status": "paid", "month": "2026-10"},
    "inv_4": {"customer_id": "cus_2", "amount": 300, "status": "overdue", "month": "2026-11"},
    "inv_5": {"customer_id": "cus_3", "amount": 950, "status": "open", "month": "2026-11"},
    "inv_6": {"customer_id": "cus_4", "amount": 5000, "status": "paid", "month": "2026-11"},
}
USAGE = {  # (customer_id, month) -> API calls used
    ("cus_1", "2026-10"): 81_000, ("cus_1", "2026-11"): 97_500,
    ("cus_2", "2026-11"): 12_300, ("cus_3", "2026-11"): 64_000,
    ("cus_4", "2026-11"): 410_000,
}


# --- Weak metadata on purpose (each smell is noted for the builder) ---

@server.tool(annotations=READ_ONLY, description="Gets customers.")  # smell: vague purpose
def list_customers(q: str = "") -> list[dict]:
    return [{"id": cid, **c} for cid, c in CUSTOMERS.items() if q.lower() in c["name"].lower()]


@server.tool(annotations=READ_ONLY, description="Finds a customer.")  # smell: overlaps list_customers
def find_customer(name: str) -> dict:
    for cid, c in CUSTOMERS.items():
        if c["name"].lower() == name.strip().lower():
            return {"id": cid, **c}
    raise ToolError("error")  # smell: useless error message


@server.tool(annotations=READ_ONLY, description="Gets data.")  # smell: vague + opaque argument
def get_customer(id: str) -> dict:
    if id not in CUSTOMERS:
        raise ToolError("not found")
    return {"id": id, **CUSTOMERS[id]}


@server.tool(annotations=READ_ONLY, description="Lists invoices.")  # smell: status values unstated
def list_invoices(customer_id: str, status: str = "") -> list[dict]:
    return [
        {"id": iid, **inv} for iid, inv in INVOICES.items()
        if inv["customer_id"] == customer_id and (not status or inv["status"] == status)
    ]


@server.tool(annotations=READ_ONLY, description="Searches invoices.")  # smell: overlaps list_invoices
def search_invoices(query: str) -> list[dict]:
    q = query.lower()
    return [{"id": iid, **inv} for iid, inv in INVOICES.items() if q in inv["status"] or q in inv["month"]]


@server.tool(annotations=READ_ONLY, description="Gets an invoice.")
def get_invoice(id: str) -> dict:
    if id not in INVOICES:
        raise ToolError("400")  # smell: error with no cause or next step
    return {"id": id, **INVOICES[id]}


@server.tool(annotations=READ_ONLY, description="Usage.")  # smell: vague + month format unstated
def get_usage(customer: str, month: str) -> dict:
    calls = USAGE.get((customer, month))
    if calls is None:
        raise ToolError("no data")
    return {"customer_id": customer, "month": month, "api_calls": calls}


@server.tool(annotations=WRITE, description="Refund.")  # write tool: AgentTrial must exclude it by default
def refund_invoice(invoice_id: str) -> dict:
    if invoice_id not in INVOICES:
        raise ToolError("error")
    return {"invoice_id": invoice_id, "refunded": True}  # fake: changes nothing


if __name__ == "__main__":
    server.run("stdio")
