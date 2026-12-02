-- Books as the product: activation codes, the books each learner can open, and which book and unit
-- a flashcard comes from. Additive only (tests/migrations.test.ts): the old course's tables stay.

-- AlterTable
ALTER TABLE "VocabCard" ADD COLUMN "book" TEXT;
ALTER TABLE "VocabCard" ADD COLUMN "unit" TEXT;

-- CreateTable
CREATE TABLE "ActivationCode" (
    "code" TEXT NOT NULL,
    "books" TEXT[],
    "batch" TEXT,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "redeemedAt" TIMESTAMP(3),
    "userId" TEXT,

    CONSTRAINT "ActivationCode_pkey" PRIMARY KEY ("code"),
    CONSTRAINT "ActivationCode_userId_fkey" FOREIGN KEY ("userId") REFERENCES "User"("id") ON DELETE SET NULL ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "BookAccess" (
    "id" TEXT NOT NULL,
    "userId" TEXT NOT NULL,
    "book" TEXT NOT NULL,
    "code" TEXT,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "BookAccess_pkey" PRIMARY KEY ("id"),
    CONSTRAINT "BookAccess_userId_fkey" FOREIGN KEY ("userId") REFERENCES "User"("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateIndex
CREATE INDEX "ActivationCode_userId_idx" ON "ActivationCode"("userId");

-- CreateIndex
CREATE UNIQUE INDEX "BookAccess_userId_book_key" ON "BookAccess"("userId", "book");

-- CreateIndex
CREATE INDEX "VocabCard_userId_book_idx" ON "VocabCard"("userId", "book");
