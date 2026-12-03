import type { NextConfig } from "next";
import site from "./content/site.json";

// Addresses of an older copy of the site (its own Vercel project and database). Every page there
// goes to the same page on the live site, so old links keep working and nobody signs up in the
// wrong place.
const OLD_HOSTS = ["balbaleng.vercel.app", "test-rayan-f6f5.vercel.app"];

const nextConfig: NextConfig = {
  poweredByHeader: false,
  async redirects() {
    return OLD_HOSTS.map((host) => ({
      source: "/:path*",
      has: [{ type: "host" as const, value: host }],
      destination: `${site.url}/:path*`,
      permanent: true,
    }));
  },
  async headers() {
    return [
      // Recordings are named by a hash of their voice and text (lib/audio/voices.ts): a file never changes.
      { source: "/audio/:path*", headers: [{ key: "Cache-Control", value: "public, max-age=31536000, immutable" }] },
    ];
  },
};

export default nextConfig;
