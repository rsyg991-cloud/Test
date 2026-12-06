/**
 * Recordings anyone can play without an account: the free samples on the public learning pages
 * (app/learn). Every other recording stays behind a book's code. middleware.ts reads this list.
 * Keys are books, values are track ids (the QR codes), e.g. "/books/a0/T1.mp3".
 */
export const FREE_TRACKS: Record<string, string[]> = {
  a0: ["0.1", "LA", "LD", "LG", "LJ", "LM", "LP", "LS", "LV", "LY", "T1", "T2", "T14", "S"],
  b1: ["1.1", "1.2", "1.3", "1.4"],
  b2: ["4.1", "4.2", "4.3", "4.4"],
};

export const isFreeAudio = (pathname: string) => {
  const m = pathname.match(/^\/books\/([a-z0-9]+)\/([A-Za-z0-9.]+)\.mp3$/);
  return !!m && (FREE_TRACKS[m[1]] ?? []).includes(m[2]);
};
