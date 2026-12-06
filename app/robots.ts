import type { MetadataRoute } from "next";
import { absolute } from "@/lib/site";

/** Public pages are open to search engines; the learner's pages and the admin aren't. Login and register stay crawlable so their noindex is seen. */
export default function robots(): MetadataRoute.Robots {
  return {
    rules: [{ userAgent: "*", allow: "/", disallow: ["/admin", "/download", "/library", "/review", "/activate", "/books/"] }],
    sitemap: absolute("/sitemap.xml"),
  };
}
