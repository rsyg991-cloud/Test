"use client";

import { useRouter } from "next/navigation";
import { useEffect } from "react";

/**
 * A QR code in a book opens /books/<book>#<track> (e.g. #3.2). The server never sees the "#…", so
 * this sends the learner on to the unit that holds the track, with that recording open.
 * After a login on the way, the track arrives as ?qr=3.2 instead.
 */
export function QrJump({ book, tracks }: { book: string; tracks: Record<string, string> }) {
  const router = useRouter();
  useEffect(() => {
    // "#3.2" straight from the QR code, or "?qr=3.2" after logging in on the way (lib/auth.ts safeNext).
    const id = new URLSearchParams(window.location.search).get("qr") ?? decodeURIComponent(window.location.hash.slice(1));
    const unit = tracks[id];
    if (unit) router.replace(`/books/${book}/${unit}?tab=listen#${encodeURIComponent(id)}`);
  }, [book, tracks, router]);
  return null;
}
