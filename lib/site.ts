import site from "@/content/site.json";

/** The one address search engines see: canonical links, the sitemap, Open Graph (content/site.json). */
export const SITE_URL = (site.canonical ?? site.url).replace(/\/$/, "");

export const absolute = (path: string) => `${SITE_URL}${path === "/" ? "" : path}`;

/**
 * A page's Open Graph tags. Next.js replaces (doesn't merge) the parent's openGraph, so every page
 * that sets its own passes the shared fields again through this.
 */
export const openGraph = (o: { locale: string; url: string; title: string; description: string; type?: "website" | "article"; modifiedTime?: string }) => ({
  type: o.type ?? "website",
  siteName: o.locale === "ar" ? "بلبل" : "Balbal",
  locale: o.locale === "ar" ? "ar_SA" : "en_US",
  url: o.url,
  title: o.title,
  description: o.description,
  images: [{ url: "/opengraph-image", width: 1200, height: 630, alt: o.locale === "ar" ? "بلبل" : "Balbal" }],
  ...(o.modifiedTime ? { modifiedTime: o.modifiedTime } : {}),
});
