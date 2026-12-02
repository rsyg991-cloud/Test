import Link from "next/link";
import { Icon } from "@/components/icons";
import { ProgressBar } from "@/components/ui";
import type { BookContent } from "@/content/books";

/** A book on the library shelf: open, or locked until its code is activated. */
export function BookCard({
  book,
  label,
  title,
  subtitle,
  owned,
  progress,
  progressLabel,
  lockedLabel,
}: {
  book: BookContent["book"];
  label: string;
  title: string;
  subtitle: string;
  owned: boolean;
  progress?: number;
  progressLabel?: string;
  lockedLabel: string;
}) {
  const body = (
    <>
      <div className="flex items-start justify-between gap-3">
        <span className="chip num" style={{ background: owned ? "var(--brand-soft)" : "var(--surface-2)", color: owned ? "var(--brand)" : "var(--muted)" }}>
          {label}
        </span>
        {!owned && <Icon name="lock" size={18} style={{ color: "var(--muted)" }} />}
      </div>
      <h2 className="mt-3 font-display text-2xl leading-tight">{title}</h2>
      <p className="mt-1 text-sm" style={{ color: "var(--muted)" }}>
        {subtitle}
      </p>
      {owned && progress != null ? (
        <div className="mt-4">
          <ProgressBar value={progress} label={progressLabel} />
          <p className="mt-1.5 text-xs font-semibold" style={{ color: "var(--muted)" }}>
            {progressLabel}
          </p>
        </div>
      ) : (
        !owned && (
          <p className="mt-4 text-sm font-bold" style={{ color: "var(--brand)" }}>
            {lockedLabel}
          </p>
        )
      )}
    </>
  );
  return (
    <Link
      href={owned ? `/books/${book.slug}` : "/activate"}
      className="card block p-5 transition-transform hover:-translate-y-0.5"
      style={owned ? undefined : { opacity: 0.75 }}
    >
      {body}
    </Link>
  );
}
