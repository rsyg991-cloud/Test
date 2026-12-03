/**
 * The owner's dashboard (app/admin): helpers shared by the page and its tests. No server-only code here.
 */
import type { BookSlug } from "@/content/books";

export interface Subscriber {
  id: string;
  name: string;
  phone: string | null; // E.164, e.g. "+966575316741"
  email: string | null;
  books: BookSlug[];
  joined: string; // ISO date
  lastActive: string | null; // YYYY-MM-DD
}

/** Who the message goes to: everyone, those with no book yet, or those who own (or lack) one book. */
export type Audience = "all" | "none" | `has:${BookSlug}` | `lacks:${BookSlug}`;

export function inAudience(s: Subscriber, audience: Audience): boolean {
  if (audience === "all") return true;
  if (audience === "none") return s.books.length === 0;
  const [kind, slug] = audience.split(":") as ["has" | "lacks", BookSlug];
  return kind === "has" ? s.books.includes(slug) : !s.books.includes(slug);
}

/** Search by name, number (with or without 0/+966) or email. */
export function matchesSearch(s: Subscriber, query: string): boolean {
  const q = query.trim().toLowerCase();
  if (!q) return true;
  const digits = q.replace(/\D/g, "");
  if (digits.length >= 3 && s.phone) {
    const local = s.phone.replace(/^\+966/, "0");
    if (s.phone.replace(/\D/g, "").includes(digits) || local.replace(/\D/g, "").includes(digits)) return true;
  }
  return s.name.toLowerCase().includes(q) || (s.email ?? "").toLowerCase().includes(q);
}

/** The number as wa.me wants it: digits only, country code first. */
export const waNumber = (phone: string) => phone.replace(/\D/g, "");

/** The message for one person: {name} becomes their first name. */
export function fillMessage(template: string, s: Pick<Subscriber, "name">): string {
  const first = s.name.trim().split(/\s+/)[0] || "";
  return template.replace(/\{name\}/g, first).replace(/[ \t]+\n/g, "\n").trim();
}

export const waLink = (s: Pick<Subscriber, "name" | "phone">, template: string) =>
  s.phone ? `https://wa.me/${waNumber(s.phone)}?text=${encodeURIComponent(fillMessage(template, s))}` : null;

/** A short, stable fingerprint of a message, so "sent" ticks belong to that message only. */
export function messageKey(template: string): string {
  let h = 5381;
  for (let i = 0; i < template.length; i++) h = ((h << 5) + h + template.charCodeAt(i)) | 0;
  return (h >>> 0).toString(36);
}

/** A spreadsheet of the list (Excel opens UTF-8 with the BOM, so Arabic names read right). */
export function toCsv(rows: Subscriber[]): string {
  const cell = (v: string) => (/[",\n]/.test(v) ? `"${v.replace(/"/g, '""')}"` : v);
  const lines = [["name", "phone", "email", "books", "joined", "last active"].join(",")];
  for (const s of rows) {
    lines.push([s.name, s.phone ?? "", s.email ?? "", s.books.join(" "), s.joined.slice(0, 10), s.lastActive ?? ""].map(cell).join(","));
  }
  return "﻿" + lines.join("\n") + "\n";
}
