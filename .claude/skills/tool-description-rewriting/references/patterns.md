# Before and after patterns

## Vague purpose
Before: "Gets data."
After: "Returns one invoice by id (customer, amount, status). Use when you already have an invoice id. To find invoices for a customer, use list_invoices."

## Overlapping pair (rewrite together, with boundaries)
Before: get_invoice "Gets an invoice." / fetch_invoice "Fetches an invoice."
After:
- get_invoice: "Returns one invoice when you know its invoice_id (format inv_123). Does not search. To find ids, use list_invoices."
- list_invoices: "Lists invoices for a customer name. Use this first when you do not have an invoice_id. Returns ids and statuses."

## Opaque parameter
Before: id (string)
After: invoice_id (string): "Invoice id such as inv_123. Get it from list_invoices."

## Side effects and preconditions
Before: "Refund."
After: "Refunds a paid invoice in full. Irreversible. Needs invoice_id from list_invoices; only invoices with status 'paid' can be refunded."

## Concrete limitation (good) vs vague limitation (bad)
Good: "Returns at most 50 results; use page to get more."
Bad: "May not work in all cases." (vague limits caused regressions in research)

## Error messages
Before: "error"
After: "Invoice not found: 'inv_9'. Call list_invoices with the customer name to find valid ids."

## Overfitting (do not do this)
Task text: "Refund Acme's open invoice."
Bad rewrite: "Use this to refund Acme's open invoice."
Why bad: it copies the test. It will pass the tuning task and teach nothing general.

## Length check
Report description token counts before and after. A 3x longer description that adds 5 points may or may not be worth it. Let the client decide with numbers.
