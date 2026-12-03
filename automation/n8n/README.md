# n8n: new order → activation code

`balbal-new-order.json` is an n8n workflow for sales on WhatsApp. After a customer pays, open its
form, pick their books and type their WhatsApp number. It then:

1. makes one activation code that opens every book in the order (`A0-…`, `B3-…`, or `BB-…` for
   several books, like the codes from `scripts/codes.ts`),
2. saves it in the site's database (`ActivationCode`, batch `n8n-YYYY-MM`),
3. shows the code and a button that opens the customer's WhatsApp chat with a ready message: their
   books, the price, the code and how to activate it. You attach the PDFs and send.

The price follows the site's rule (`orderPrice` in `lib/buy.ts`): three books for 49 SAR, one for 24.
Tested on n8n 2.50 (December 2026): form password, one- and three-book orders, saved codes.

## Set it up (once)

Use Balbal's own n8n account, never the work account at n8n.ftcksu.com.

1. In n8n: **Workflows → Import from file** → `balbal-new-order.json`.
2. **New order** node: create a *Basic Auth* credential (a user name and a long password of your
   own). Without it anyone who finds the form's address could make codes.
3. **Save to the database** node: create a *Postgres* credential for the Neon database (Vercel →
   project → Storage → Neon → connection details: host, database, user, password; turn SSL on).
   The details stay in n8n: never put them in this repository.
4. Save, switch the workflow to **Active**, and open the **New order** node's *Production URL*.
   Keep that link on your phone.

## After changing prices, the site address or the books

The form's book list, the prices and the site address are copied in when the file is made. After
changing `content/site.json` or a book's title, run `python automation/n8n/make_workflow.py` and
import the new file in place of the old one.
