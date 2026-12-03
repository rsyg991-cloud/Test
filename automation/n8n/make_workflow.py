"""Writes balbal-new-order.json: the n8n workflow that turns a WhatsApp sale into an activation code.

    python automation/n8n/make_workflow.py

Reads the site address, prices and book names from content/, so run it again after changing
content/site.json (prices, address) and import the new file into n8n. See README.md here.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
site = json.loads((REPO / "content" / "site.json").read_text(encoding="utf-8"))

SLUGS = ["a0", "b1", "b2", "b3", "b4", "b5", "b6", "b7"]
books = []
for slug in SLUGS:
    b = json.loads((REPO / "content" / "books" / f"{slug}.audio.json").read_text(encoding="utf-8"))["book"]
    label = f"A0 · {b['titleAr']}" if slug == "a0" else f"كتاب {b['n']} · {b['level']} · {b['titleAr']}"
    books.append({"slug": slug, "label": label})

# The Code node. Every value that reaches the SQL comes from this file (book slugs, the code's
# alphabet, the batch name), never from what was typed in the form, so the query is safe to build here.
CODE = r"""
const BOOKS = __BOOKS__;
const SITE = __SITE__;
const PRICE = __PRICES__;
const ALPHABET = "23456789ABCDEFGHJKMNPQRSTUVWXYZ"; // lib/access.ts: no 0/O, 1/I/L

const form = $input.first().json;
const picked = [].concat(form["الكتب"] || []);
const chosen = BOOKS.filter((b) => picked.includes(b.label));
if (chosen.length === 0) throw new Error("اختر كتابًا واحدًا على الأقل.");

// The customer's WhatsApp number in international form: 05xxxxxxxx → 9665xxxxxxxx.
let phone = String(form["رقم واتساب العميل"] || "").replace(/\D/g, "");
if (phone.startsWith("00")) phone = phone.slice(2);
if (phone.length === 10 && phone.startsWith("05")) phone = "966" + phone.slice(1);
if (phone.length === 9 && phone.startsWith("5")) phone = "966" + phone;
if (phone.length < 9 || phone.length > 15) throw new Error("رقم الواتساب غير صحيح: " + form["رقم واتساب العميل"]);

// One code opens every book in the order. Its first part names the book, or BB for several.
const bytes = new Uint8Array(8);
crypto.getRandomValues(bytes);
const r = Array.from(bytes, (x) => ALPHABET[x % ALPHABET.length]).join("");
const prefix = chosen.length === 1 ? chosen[0].slug.toUpperCase() : "BB";
const code = `${prefix}-${r.slice(0, 4)}-${r.slice(4)}`;

const n = chosen.length;
const total = Math.floor(n / 3) * PRICE.threeLevels + (n % 3) * PRICE.level;
const month = new Date().toISOString().slice(0, 7);
const batch = `n8n-${month}`;
const slugs = chosen.map((b) => `'${b.slug}'`).join(", ");
const sql = `INSERT INTO "ActivationCode" ("code", "books", "batch") VALUES ('${code}', ARRAY[${slugs}], '${batch}') RETURNING "code"`;

const name = String(form["اسم العميل"] || "").trim();
const message = [
  name ? `هلا ${name}، شكرًا لطلبك من بلبل.` : "هلا، شكرًا لطلبك من بلبل.",
  "",
  "كتبك:",
  ...chosen.map((b) => `- ${b.label}`),
  `المجموع: ${total} ريال`,
  "",
  `كود التفعيل: ${code}`,
  "",
  "طريقة فتح الكتب على الموقع:",
  `1. ادخل ${SITE.replace(/^https?:\/\//, "")} وسوّ حسابك برقم جوالك.`,
  "2. اضغط «تفعيل» واكتب الكود.",
  "3. تنفتح لك الكتب: كل كلمة بصوتها، والتسجيلات، والبطاقات، والتمارين.",
  "",
  "ملفات الكتب (PDF) راح أرسلها لك هنا.",
].join("\n");

return [{ json: {
  code, books: chosen.map((b) => b.slug), labels: chosen.map((b) => b.label), total, sql, phone,
  whatsapp: `https://wa.me/${phone}?text=${encodeURIComponent(message)}`,
} }];
""".replace("__BOOKS__", json.dumps(books, ensure_ascii=False)) \
   .replace("__SITE__", json.dumps(site["url"] or "https://balbalbook.vercel.app")) \
   .replace("__PRICES__", json.dumps(site["prices"])).strip()

DONE = """<div style="font-family:system-ui,sans-serif;direction:rtl;text-align:center">
<p style="margin:0 0 8px">كود التفعيل</p>
<p style="font-family:monospace;font-size:32px;font-weight:700;letter-spacing:2px;margin:0 0 8px">{{ $('Make the code').item.json.code }}</p>
<p style="margin:0 0 20px">{{ $('Make the code').item.json.labels.join(' + ') }}<br>المجموع: {{ $('Make the code').item.json.total }} ريال</p>
<p><a href="{{ $('Make the code').item.json.whatsapp }}" target="_blank" style="display:inline-block;background:#25D366;color:#fff;padding:14px 22px;border-radius:12px;font-weight:700;text-decoration:none">افتح محادثة العميل في واتساب</a></p>
<p style="color:#667;font-size:14px">الرسالة جاهزة فيها الكود وطريقة التفعيل. أرفق معها ملفات الـ PDF.</p>
</div>"""

workflow = {
    "name": "Balbal: new order → activation code",
    "nodes": [
        {
            "id": "a1b2c3d4-0001-4000-8000-000000000001",
            "name": "New order",
            "type": "n8n-nodes-base.formTrigger",
            "typeVersion": 2.2,
            "position": [0, 0],
            "webhookId": "b5a1c0de-0001-4000-8000-00000000b001",
            "parameters": {
                "authentication": "basicAuth",
                "formTitle": "طلب جديد من بلبل",
                "formDescription": "بعد ما يدفع العميل: اختر كتبه واكتب رقمه، ويطلع لك كود التفعيل ورسالة واتساب جاهزة.",
                "formFields": {"values": [
                    {"fieldLabel": "الكتب", "fieldType": "dropdown", "multiselect": True, "requiredField": True,
                     "fieldOptions": {"values": [{"option": b["label"]} for b in books]}},
                    {"fieldLabel": "رقم واتساب العميل", "placeholder": "05xxxxxxxx", "requiredField": True},
                    {"fieldLabel": "اسم العميل", "placeholder": "اختياري"},
                ]},
                "options": {"appendAttribution": False, "buttonLabel": "اعمل الكود"},
            },
        },
        {
            "id": "a1b2c3d4-0002-4000-8000-000000000002",
            "name": "Make the code",
            "type": "n8n-nodes-base.code",
            "typeVersion": 2,
            "position": [240, 0],
            "parameters": {"jsCode": CODE},
        },
        {
            "id": "a1b2c3d4-0003-4000-8000-000000000003",
            "name": "Save to the database",
            "type": "n8n-nodes-base.postgres",
            "typeVersion": 2.6,
            "position": [480, 0],
            "parameters": {"operation": "executeQuery", "query": "={{ $json.sql }}", "options": {}},
        },
        {
            "id": "a1b2c3d4-0004-4000-8000-000000000004",
            "name": "Show the code",
            "type": "n8n-nodes-base.form",
            "typeVersion": 1,
            "position": [720, 0],
            "webhookId": "b5a1c0de-0004-4000-8000-00000000b004",
            "parameters": {
                "operation": "completion",
                "respondWith": "showText",
                "responseText": "=" + DONE,
            },
        },
    ],
    "connections": {
        "New order": {"main": [[{"node": "Make the code", "type": "main", "index": 0}]]},
        "Make the code": {"main": [[{"node": "Save to the database", "type": "main", "index": 0}]]},
        "Save to the database": {"main": [[{"node": "Show the code", "type": "main", "index": 0}]]},
    },
    "settings": {"executionOrder": "v1"},
    "pinData": {},
}

out = HERE / "balbal-new-order.json"
out.write_text(json.dumps(workflow, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {out.relative_to(REPO)}")
