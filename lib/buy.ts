import site from "@/content/site.json";

/** Prices in SAR, shown on the landing page (content/site.json). */
export const PRICES = site.prices;

/** The sales number as people read it, e.g. "057 531 6741". */
export const WHATSAPP_DISPLAY = site.whatsappDisplay;

/** The sales number in international form without "+", e.g. "966575316741". */
export const WHATSAPP_INTL = site.whatsapp;

/** A WhatsApp chat with the seller, with a ready message. */
export const buyLink = (message: string) => `https://wa.me/${site.whatsapp}?text=${encodeURIComponent(message)}`;

/** What n books cost: every three together at the three-level price, the rest at the single price. */
export const orderPrice = (n: number) => Math.floor(n / 3) * PRICES.threeLevels + (n % 3) * PRICES.level;
