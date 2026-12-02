import { LanguageSwitch } from "@/components/LanguageSwitch";
import { Logo } from "@/components/ui";

/** The books' audio pages: open to everyone, no account needed. */
export default function BooksLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="overflow-x-hidden">
      <header className="mx-auto flex max-w-6xl items-center justify-between gap-3 px-4 py-5 sm:px-6">
        <Logo />
        <LanguageSwitch />
      </header>
      {children}
    </div>
  );
}
