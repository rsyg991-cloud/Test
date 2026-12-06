import type { MetadataRoute } from "next";
import { GUIDES, LEARN_UPDATED } from "@/content/learn/guides";
import { absolute } from "@/lib/site";

/** Every public page: the home page, the order page and the free lessons. */
export default function sitemap(): MetadataRoute.Sitemap {
  const updated = new Date(LEARN_UPDATED);
  return [
    { url: absolute("/"), lastModified: updated, changeFrequency: "weekly", priority: 1 },
    { url: absolute("/learn"), lastModified: updated, changeFrequency: "weekly", priority: 0.9 },
    ...GUIDES.map((g) => ({ url: absolute(`/learn/${g.slug}`), lastModified: updated, changeFrequency: "monthly" as const, priority: 0.8 })),
    { url: absolute("/buy"), lastModified: updated, changeFrequency: "monthly", priority: 0.7 },
  ];
}
