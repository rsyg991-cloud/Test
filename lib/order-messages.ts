/**
 * Ready WhatsApp messages for selling the books (the owner's /admin/order page): one set for an
 * order, from the first hello to the follow-up after delivery. The messages go to customers, so
 * they are Arabic (Saudi dialect) whatever language the dashboard is in; the page's own labels live
 * in lib/i18n. No server-only code here: the page and the tests both use it.
 */
import { PRICES, orderPrice } from "@/lib/buy";

export interface OrderBook {
  slug: string;
  n: number; // 0 = A0
  level: string;
  titleAr: string;
}

export type MessageId = "welcome" | "quote" | "upsell" | "reminder" | "delivery" | "howto" | "followup" | "codeHelp" | "next";
export type Stage = "before" | "after" | "later";

export interface OrderMessage {
  id: MessageId;
  stage: Stage;
  /** Why the message can't be sent yet: no books ticked, or no code made. */
  missing?: "books" | "code";
  text: string;
}

export interface OrderInput {
  name: string; // the customer's name, optional
  picked: OrderBook[]; // in the books' order
  all: OrderBook[];
  payment: string; // how to pay (the owner's bank details), set on the page
  code: string; // the activation code once made
  site: string; // e.g. "https://balbalbook.vercel.app"
  pdfs?: string[]; // books whose PDF is on the site: the customer downloads them instead of getting files in the chat
}

/** "كتاب 4 (B1+) · الأساس"; A0 is the zero level. A left-to-right mark keeps the + of "B1+" after it in Arabic text. */
export const bookLineAr = (b: OrderBook) => (b.n ? `كتاب ${b.n} (${b.level}\u200E) · ${b.titleAr}` : `كتاب المستوى الصفري (A0) · ${b.titleAr}`);

/** One book: its own code (B4-…); several: one code for all of them (BB-…). */
export const orderCodePrefix = (slugs: string[]) => (slugs.length === 1 ? slugs[0].toUpperCase() : "BB");

/** The book after the highest one picked that isn't picked already. */
export function nextBook(all: OrderBook[], picked: OrderBook[]): OrderBook | null {
  if (!picked.length) return null;
  const top = Math.max(...picked.map((b) => b.n));
  return all.find((b) => b.n > top && !picked.some((p) => p.slug === b.slug)) ?? null;
}

/** What adding books to reach the next three costs: worth saying when it is little. */
export function topUp(n: number, available: number): { add: number; total: number; extra: number } | null {
  if (n === 0 || n % 3 === 0) return null;
  const add = 3 - (n % 3);
  if (n + add > available) return null;
  return { add, total: orderPrice(n + add), extra: orderPrice(n + add) - orderPrice(n) };
}

/** The number as wa.me wants it, from what the owner typed: 05…, 5…, +966…, 00966… */
export function waTo(input: string): string | null {
  let d = input.replace(/\D/g, "");
  if (d.startsWith("00")) d = d.slice(2);
  if (/^05\d{8}$/.test(d)) d = "966" + d.slice(1);
  else if (/^5\d{8}$/.test(d)) d = "966" + d;
  return d.length >= 8 && d.length <= 15 ? d : null;
}

export const waUrl = (text: string, number: string | null) => `https://wa.me/${number ?? ""}?text=${encodeURIComponent(text)}`;

const riyal = (n: number) => `${n} ريال`;

export function orderMessages({ name, picked, all, payment, code, site, pdfs = [] }: OrderInput): OrderMessage[] {
  const first = name.trim().split(/\s+/)[0] ?? "";
  const hi = first ? `هلا ${first}` : "هلا والله";
  const n = picked.length;
  const total = orderPrice(n);
  const saved = n * PRICES.level - total;
  const list = picked.map((b) => `- ${bookLineAr(b)}`).join("\n");
  const one = n === 1;
  const totalLine = `المجموع: ${riyal(total)}${saved > 0 ? ` (وفّرت ${riyal(saved)})` : ""}`;
  const pay = payment.trim() ? `طريقة الدفع:\n${payment.trim()}` : "وأرسل لك تفاصيل التحويل الحين.";
  const up = topUp(n, all.length);
  const next = nextBook(all, picked);
  const noBooks = n === 0 ? ("books" as const) : undefined;
  const online = n > 0 && picked.every((b) => pdfs.includes(b.slug)); // every book ticked can be downloaded

  const messages: OrderMessage[] = [
    {
      id: "welcome",
      stage: "before",
      text: [
        `${hi} 🌿`,
        "حيّاك الله في بلبل! كتبنا تعلّمك الإنجليزي خطوة بخطوة، من أول كلمة لين مستوى الآيلتس.",
        "",
        "الكتب:",
        all.map((b) => `- ${bookLineAr(b)}`).join("\n"),
        "",
        "الأسعار:",
        `- الكتاب الواحد: ${riyal(PRICES.level)}`,
        `- أي 3 كتب مع بعض: ${riyal(PRICES.threeLevels)} بدل ${riyal(3 * PRICES.level)}`,
        "",
        "كل كتاب PDF ومعه كود يفتح لك صفحاته في موقعنا: نطق كل كلمة، وتسجيلات الكتاب، وبطاقات للحفظ، وتمارين.",
        `اختر كتبك وشوف السعر من هنا: ${site}/buy`,
        "ومحتار من وين تبدأ؟ قل لي وش مستواك في الإنجليزي وأنصحك 👍",
      ].join("\n"),
    },
    {
      id: "quote",
      stage: "before",
      missing: noBooks,
      text: [`${hi} 🌿`, "طلبك:", list, totalLine, "", pay, "", `بعد ما تحوّل أرسل لي صورة الإيصال هنا، وأرسل لك ${one ? "الكتاب" : "الكتب"} وكود التفعيل على طول ✅`].join("\n"),
    },
    ...(up
      ? [
          {
            id: "upsell" as const,
            stage: "before" as const,
            text: [
              `${hi} 🌿`,
              `حبيت أقول لك: لو تضيف ${up.add === 1 ? "كتاب واحد بس" : "كتابين"} على طلبك يصير المجموع ${riyal(up.total)}، يعني ${riyal(up.extra)} زيادة بس، لأن أي 3 كتب مع بعض بـ ${riyal(PRICES.threeLevels)}.`,
              next ? `أنصحك بـ ${bookLineAr(next)}، يكمّل اللي طلبته.` : "",
              "تبي أضيفه لك؟",
            ]
              .filter(Boolean)
              .join("\n"),
          },
        ]
      : []),
    {
      id: "reminder",
      stage: "before",
      missing: noBooks,
      text: [`${hi} 🌿`, "طلبك لسا محجوز لك:", list, `المجموع: ${riyal(total)}`, "", "إذا حوّلت أرسل لي صورة الإيصال، وإذا عندك أي سؤال أنا موجود."].join("\n"),
    },
    {
      id: "delivery",
      stage: "after",
      missing: noBooks ?? (code ? undefined : "code"),
      text: [
        `وصل التحويل، شكرًا ${first || "لك"}! 🌿`,
        online ? "طلبك:" : `مرفق لك ${one ? "الكتاب" : "الكتب"} (PDF):`,
        list,
        "",
        `كود التفعيل: ${code || "—"}`,
        one ? "" : "(كود واحد يفتح لك كل الكتب اللي طلبتها)",
        "",
        "طريقة التفعيل:",
        `1. ادخل الموقع: ${site}/activate`,
        "2. سوّ حساب برقم جوالك (وإذا عندك حساب سجّل دخول)",
        "3. اكتب الكود واضغط «تفعيل»",
        ...(online
          ? [
              `4. حمّل ${one ? "الكتاب" : "الكتب"} PDF من ${one ? "هنا" : "هنا (رابط لكل كتاب)"}:`,
              ...picked.map((b) => (one ? `${site}/download/${b.slug}` : `- ${b.n ? `كتاب ${b.n}` : "A0"}: ${site}/download/${b.slug}`)),
              "(أو من «كتبي» في الموقع: افتح الكتاب واضغط «حمّل الكتاب PDF»)",
            ]
          : []),
        "",
        `وبعدها كل QR في ${one ? "الكتاب" : "الكتب"} يفتح لك تسجيله، وتسمع نطق كل كلمة في الموقع.`,
        "ملاحظة: الكود لحساب واحد بس، فاحتفظ فيه ولا تشاركه.",
        "بالتوفيق، وأي سؤال أنا موجود 🤍",
      ]
        .filter((l, i, a) => !(l === "" && a[i - 1] === ""))
        .join("\n"),
    },
    {
      id: "howto",
      stage: "after",
      text: [
        `${hi} 🌿 كيف تستفيد من ${one ? "الكتاب" : "الكتب"} صح:`,
        "1. امش وحدة وحدة بالترتيب، ولا تستعجل.",
        "2. امسح الـ QR أو افتح الوحدة في الموقع، واسمع كل كلمة وردّدها بصوت عالي.",
        "3. حلّ التمارين بالقلم، وصحّح من الإجابات في آخر الكتاب.",
        "4. راجع كلماتك كل يوم ببطاقات الحفظ في الموقع، 10 دقايق تكفي.",
        "5. قل الجمل والمحادثة بصوتك مع التسجيل لين تحس إنها طالعة منك بسهولة.",
        "",
        "شوي كل يوم أحسن من كثير مرة بالأسبوع 💪",
      ].join("\n"),
    },
    {
      id: "followup",
      stage: "later",
      text: [`${hi} 🌿`, "إن شاء الله وصلك كل شي تمام؟", "فعّلت الكود في الموقع؟ وإذا واجهتك أي مشكلة قل لي وأحلها لك.", "وكيف لقيت أول وحدة؟ 😊"].join("\n"),
    },
    {
      id: "codeHelp",
      stage: "later",
      text: [
        `ولا يهمك${first ? ` ${first}` : ""} 🌿 جرّب كذا:`,
        `1. تأكد إنك مسجّل دخول في ${site}`,
        `2. اكتب الكود ${code ? `زي ما هو: ${code}` : "زي ما وصلك"} (الحروف الكبيرة والصغيرة نفس الشي، والشرطات مو لازم)`,
        "3. إذا طلع لك إن الكود مستخدم: ادخل بنفس الحساب اللي فعّلته فيه أول مرة (نفس رقم الجوال).",
        "",
        "وإذا ما زبط أرسل لي صورة الشاشة وأحلها لك على طول.",
      ].join("\n"),
    },
  ];

  if (next) {
    messages.push({
      id: "next",
      stage: "later",
      text: [
        `${hi} 🌿 ما شاء الله عليك!`,
        `إذا خلصت ${one ? "كتابك" : "كتبك"} وجاهز للمستوى الجاي، الكتاب اللي بعده:`,
        `- ${bookLineAr(next)}`,
        `بـ ${riyal(PRICES.level)}، وأي 3 كتب مع بعض بـ ${riyal(PRICES.threeLevels)} بدل ${riyal(3 * PRICES.level)}.`,
        `اختر من هنا: ${site}/buy`,
      ].join("\n"),
    });
  }
  return messages;
}
