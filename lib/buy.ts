import site from "@/content/site.json";

/** Prices in SAR, shown on the landing page (content/site.json). */
export const PRICES = site.prices;

/** The sales number as people read it, e.g. "057 531 6741". */
export const WHATSAPP_DISPLAY = site.whatsappDisplay;

/** A WhatsApp chat with the seller, with a ready message. */
export const buyLink = (message: string) => `https://wa.me/${site.whatsapp}?text=${encodeURIComponent(message)}`;
