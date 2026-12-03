/** Where a book's PDF is kept in the private store, and the file name learners get: books/Balbal-Book-4.pdf. */
export const pdfPath = (slug: string) => `books/Balbal-${slug === "a0" ? "A0" : `Book-${slug.slice(1)}`}.pdf`;
