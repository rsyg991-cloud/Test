import Link from "next/link";
import { PlayButton } from "@/components/books/WordList";
import type { Clip } from "@/lib/books";

/** A lesson section: an H2 (with an id for links) and its content. */
export function Section({ id, title, children }: { id?: string; title: string; children: React.ReactNode }) {
  return (
    <section id={id} className="mt-12 scroll-mt-24">
      <h2 className="font-display mb-4 text-3xl leading-tight sm:text-4xl">{title}</h2>
      <div className="space-y-4 text-lg leading-relaxed">{children}</div>
    </section>
  );
}

/** English lines with their Arabic meaning and, when free, the book's recording. */
export function Lines({ lines, label }: { lines: { en: string; ar: string | null; speaker?: string; clip?: Clip }[]; label: (en: string) => string }) {
  return (
    <ol className="grid gap-2">
      {lines.map((l, i) => (
        <li key={i} className="card flex items-center gap-3 p-3">
          {l.speaker && (
            <span className="num grid size-8 shrink-0 place-items-center rounded-full text-sm font-bold" style={{ background: "var(--surface-2)" }} aria-hidden="true">
              {l.speaker}
            </span>
          )}
          <div className="min-w-0 flex-1">
            <p className="text-lg font-bold" lang="en" dir="ltr">
              {l.en}
            </p>
            {l.ar && (
              <p className="ar text-base" lang="ar" dir="rtl" style={{ color: "var(--muted)" }}>
                {l.ar}
              </p>
            )}
          </div>
          <PlayButton clip={l.clip} label={label(l.en)} />
        </li>
      ))}
    </ol>
  );
}

/** A simple table; English cells read left to right. */
export function Table({ head, rows, en = [] }: { head?: string[]; rows: (string | React.ReactNode)[][]; en?: number[] }) {
  return (
    <div className="card overflow-x-auto p-0">
      <table className="w-full border-collapse text-start text-base">
        {head && (
          <thead>
            <tr style={{ background: "var(--surface-2)" }}>
              {head.map((h, i) => (
                <th key={i} scope="col" className="p-3 text-start font-bold">
                  {h}
                </th>
              ))}
            </tr>
          </thead>
        )}
        <tbody>
          {rows.map((r, i) => (
            <tr key={i} className={i || head ? "border-t" : undefined} style={{ borderColor: "var(--line)" }}>
              {r.map((c, j) => (
                <td key={j} className="p-3 align-top" {...(en.includes(j) ? { lang: "en", dir: "ltr" } : {})}>
                  {c}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

/** A link to another lesson, inline in the text. */
export function L({ to, children }: { to: string; children: React.ReactNode }) {
  return (
    <Link href={to} className="font-bold underline decoration-2 underline-offset-4" style={{ color: "var(--brand)" }}>
      {children}
    </Link>
  );
}

/** A short highlighted note. */
export function Tip({ children }: { children: React.ReactNode }) {
  return (
    <div className="rounded-[10px] border-s-4 p-4 text-base" style={{ borderColor: "var(--brand)", background: "var(--brand-soft)" }}>
      {children}
    </div>
  );
}
