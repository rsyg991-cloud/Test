/**
 * The free lessons at /learn: Arabic articles for Arabic speakers who search for how to learn English.
 * Everything they teach comes from the books (content/books/*.book.json): the words, sentences,
 * dialogs, grammar and recordings. Facts about levels and IELTS are the public CEFR and IELTS
 * descriptions. Don't add promises the books or the site don't keep (no placement test with a
 * certificate, no live speaking practice, no band score guarantee).
 *
 * The article text is content, not interface: it stays Arabic in both interface languages.
 */
import { GrammarPractice, MeaningQuiz } from "@/components/books/Practice";
import { WordList } from "@/components/books/WordList";
import { L, Lines, Section, Table, Tip } from "@/components/learn/Blocks";
import { LevelTest, type TestBook } from "@/components/learn/LevelTest";
import { BOOK_CONTENT, BOOK_SLUGS, type BookSlug } from "@/content/books";
import { bookStats, grammarMap, levelTest, sampleUnit } from "@/lib/learn";

export interface Guide {
  slug: string;
  /** The <title> (the site name is added after it). */
  title: string;
  h1: string;
  description: string;
  /** The opening paragraph, under the H1. */
  lead: string;
  icon: string;
  /** The book the lesson leads to. */
  book: BookSlug;
  related: string[];
  faq: { q: string; a: string }[];
  Body: (p: { listen: (en: string) => string; locale: string }) => React.ReactNode;
}

/** When the lessons were last reviewed (shown on the page and in the structured data). */
export const LEARN_UPDATED = "2026-12-06";

const n = (x: number) => x.toLocaleString("en-US");
const totalWords = BOOK_SLUGS.reduce((s, b) => s + bookStats(b).words, 0);

const LEVELS: { level: string; can: string; book: BookSlug }[] = [
  { level: "A0", can: "تبدأ من الصفر: الحروف وأصواتها، والأرقام، وأول 350 كلمة تقريبًا، وأول 20 جملة.", book: "a0" },
  { level: "A1", can: "تعرّف بنفسك، وتسأل وتجيب عن أشياء بسيطة مثل اسمك وبلدك وعملك ويومك.", book: "b1" },
  { level: "A2", can: "تتكلم عن حياتك اليومية والتسوق والسفر والعمل، وعن الماضي والخطط القادمة بجمل بسيطة.", book: "b2" },
  { level: "B1", can: "تتعامل مع أغلب مواقف السفر، وتحكي تجربة أو قصة، وتعطي رأيك وأسبابه.", book: "b3" },
  { level: "B1+", can: "تجيب إجابات أطول وأدق، وتنقل كلام غيرك، وتقارن وتستنتج.", book: "b4" },
  { level: "B2", can: "تتكلم بطلاقة وعفوية مع المتحدثين الأصليين، وتناقش موضوعات عامة ومعقدة بوضوح.", book: "b5" },
  { level: "C1", can: "تعبّر بدقة ومرونة في المواقف الاجتماعية والأكاديمية والمهنية، وتفهم النصوص الطويلة الصعبة.", book: "b6" },
];

const bookLabel = (slug: BookSlug) => {
  const b = BOOK_CONTENT[slug].book;
  return `${b.titleAr} (${b.level})`;
};

export const GUIDES: Guide[] = [
  {
    slug: "english-from-zero",
    title: "تعلّم الإنجليزية من الصفر: خطة واضحة للمبتدئين",
    h1: "تعلّم اللغة الإنجليزية من الصفر: من أين تبدأ؟",
    description:
      "خطة لتعلّم الإنجليزية من الصفر للناطقين بالعربي: المستويات من A0 إلى C1، وماذا تتعلّم في كل مستوى، وكيف تذاكر كل يوم، مع دروس مجانية بالصوت.",
    lead: "إذا كنت تبدأ من الصفر فأنت تحتاج ترتيبًا واضحًا أكثر مما تحتاج مصادر كثيرة. هذه الخطة تمشي معك خطوة خطوة: الأصوات، ثم الكلمات، ثم الجمل، ثم القواعد، إلى أن توصل للمستوى المتقدم والآيلتس.",
    icon: "🌱",
    book: "a0",
    related: ["english-alphabet", "beginner-words", "level-test"],
    faq: [
      { q: "هل أقدر أتعلّم الإنجليزي من الصفر وأنا كبير؟", a: "نعم. الكبار يتعلمون بطريقة مختلفة عن الأطفال لكنهم يتعلمون: يفهمون القواعد أسرع، ويستفيدون من الشرح بلغتهم. المهم أن تسمع وتكرر كل يوم ولو وقتًا قصيرًا." },
      { q: "من أي مستوى أبدأ؟", a: "إذا لا تعرف الحروف وأصواتها أو أول الكلمات فابدأ من A0. وإذا تعرف أشياء بسيطة فجرّب اختبار المستوى السريع في صفحة «اختبار تحديد المستوى» ليقترح عليك نقطة البداية." },
      { q: "هل أحتاج أحفظ القواعد قبل الكلام؟", a: "لا. ابدأ بالكلمات والجمل الجاهزة التي تستعملها كل يوم، وتعلّم القاعدة حين تحتاجها. في كتب بلبل تأتي القاعدة داخل الوحدة بعد الكلمات والمحادثة." },
      { q: "كم وقت أذاكر في اليوم؟", a: "الاستمرار أهم من طول الجلسة. عشرون دقيقة كل يوم أفضل من ثلاث ساعات مرة في الأسبوع." },
    ],
    Body: () => (
      <>
        <Section id="levels" title="المستويات من A0 إلى C1">
          <p>
            المستويات المستخدمة عالميًا في تعلّم اللغات هي مستويات «الإطار الأوروبي المرجعي» (CEFR): من A1 للمبتدئ إلى C2 للمتمكّن. ونسمّي البداية من الصفر، قبل A1، بالمستوى A0. هذا ما تقدر تسويه في كل مستوى، والكتاب الذي يغطيه من كتب بلبل:
          </p>
          <Table
            head={["المستوى", "ماذا تقدر تسوي", "الكتاب"]}
            rows={LEVELS.map((l) => [<span key="l" className="num font-bold">{l.level}</span>, l.can, bookLabel(l.book)])}
          />
          <p>
            مجموع الكتب الثمانية {n(totalWords)} كلمة تقريبًا، والكتاب الأخير «{BOOK_CONTENT.b7.book.titleAr}» يكمّل مستوى C1 بتدريب على محادثة الآيلتس بمستوى متقدم.
          </p>
        </Section>
        <Section id="step-1" title="الخطوة الأولى: الحروف وأصواتها">
          <p>
            الحرف الإنجليزي ليس له صوت واحد دائمًا: A في apple غير A في cake. لذلك ابدأ بأن تسمع كل حرف مع كلمات فيه، وتلاحظ الأصوات الجديدة على أذنك مثل P وV. ستجد الحروف كلها مع الأمثلة والنطق في درس <L to="/learn/english-alphabet">الحروف الإنجليزية ونطقها</L>.
          </p>
        </Section>
        <Section id="step-2" title="الخطوة الثانية: أول الكلمات">
          <p>
            ابدأ بالكلمات التي تراها وتقولها كل يوم: الألوان، والعائلة، والأيام، والأكل، والبيت. اسمع الكلمة، وقلها بصوت عالٍ، ثم استعملها في جملة قصيرة. جرّب ذلك في درس <L to="/learn/beginner-words">كلمات إنجليزية للمبتدئين مع النطق</L>.
          </p>
        </Section>
        <Section id="step-3" title="الخطوة الثالثة: جمل تقولها كل يوم">
          <p>
            الجمل الجاهزة مثل «Nice to meet you» و«Can you repeat, please?» تخليك تتكلم من أول أسبوع قبل أن تعرف قواعدها. تجد أول 20 جملة ومحادثة كاملة بالصوت في درس <L to="/learn/daily-conversation">المحادثة الإنجليزية اليومية</L>.
          </p>
        </Section>
        <Section id="step-4" title="الخطوة الرابعة: القواعد بالتدريج">
          <p>
            أول قاعدة تحتاجها هي فعل be (am / is / are)، ثم المضارع البسيط، ثم الماضي. خذ القاعدة حين تحتاجها في الكلام، لا قبل ذلك. شاهد الترتيب الكامل من A1 إلى C1 في درس <L to="/learn/grammar">قواعد اللغة الإنجليزية بالعربي</L>.
          </p>
        </Section>
        <Section id="daily" title="كيف تذاكر كل يوم">
          <ol className="list-decimal space-y-2 ps-6">
            <li>اسمع كلمات الدرس وكررها بصوت عالٍ، كلمة كلمة.</li>
            <li>اسمع المحادثة أكثر من مرة: مرة للفهم، ومرة وأنت تقرأ، ومرة تكرر بعد كل جملة.</li>
            <li>راجع الكلمات القديمة ببطاقات: الكلمة التي تعرفها ترجع لك بعد أيام، والتي نسيتها ترجع قريبًا.</li>
            <li>حل التمارين واكتب جملتين عن نفسك بالكلمات الجديدة.</li>
          </ol>
          <Tip>مع كل كتاب من كتب بلبل كود يفتح لك صفحاته في الموقع: كل الكلمات بالصوت، وكل تسجيلات الكتاب، وبطاقات للمراجعة، وتمارين.</Tip>
        </Section>
        <Section id="advanced" title="من الصفر إلى الاحتراف">
          <p>
            بعد A2 يصير هدفك أن تتكلم أطول وأدق: تحكي، وتقارن، وتعطي رأيك وأسبابه. من الكتاب الثالث (B1) فيه صفحة لمحادثة الآيلتس في كل وحدة. اقرأ عن ذلك في درس <L to="/learn/ielts">تعلّم الإنجليزية للآيلتس</L>.
          </p>
        </Section>
      </>
    ),
  },
  {
    slug: "english-alphabet",
    title: "الحروف الإنجليزية ونطقها بالعربي، مع الصوت",
    h1: "الحروف الإنجليزية ونطقها",
    description:
      "الحروف الإنجليزية الـ26 وأصواتها مشروحة بالعربي، مع أمثلة تسمعها بصوت الكتاب، وملاحظات على الأصوات التي ليست في العربية مثل P وV.",
    lead: "في الإنجليزية 26 حرفًا، لكن أصواتها أكثر من ذلك: بعض الحروف لها صوتان أو أكثر، وبعض الأصوات غير موجودة في العربية. هذا الدرس من كتاب «أول كلماتك»: كل حرف بأصواته وملاحظة بالعربي، ثم كلمات تسمعها.",
    icon: "🔤",
    book: "a0",
    related: ["beginner-words", "english-from-zero", "daily-conversation"],
    faq: [
      { q: "كم عدد الحروف الإنجليزية؟", a: "26 حرفًا. منها خمسة حروف علة هي A وE وI وO وU، وحرف Y يعمل أحيانًا كحرف علة كما في my." },
      { q: "ليش الحرف الواحد له أكثر من صوت؟", a: "لأن الكتابة الإنجليزية لا تطابق النطق دائمًا. مثلًا C تنطق «ك» في cat و«س» في city. لذلك تعلّم الكلمة مسموعة، لا مكتوبة فقط." },
      { q: "ما الأصوات التي يغلط فيها العرب غالبًا؟", a: "الخلط بين P وB، وبين V وF، وأصوات حروف العلة القصيرة. اسمع الأمثلة وكررها حتى تفرّق بينها." },
    ],
    Body: () => {
      const { unit, rows } = sampleUnit("a0", "abc");
      return (
        <>
          <Section id="letters" title="الحروف وأصواتها">
            <Table head={["الحرف", "الصوت ومثاله", "ملاحظة"]} rows={(unit.letters ?? []).map((l) => [<span key="l" className="font-display text-2xl" lang="en">{`${l.letter} ${l.letter.toLowerCase()}`}</span>, <span key="s" lang="en" dir="ltr">{l.sounds}</span>, l.ar ?? ""])} />
          </Section>
          <Section id="words" title="اسمع كل حرف في كلمات">
            <p>اضغط على الكلمة لتسمعها، وكررها بعده بصوت عالٍ.</p>
            <WordList words={rows} />
          </Section>
          <Section id="practice" title="اختبر نفسك">
            <MeaningQuiz words={rows.filter((w) => w.ar).map((w) => ({ en: w.en, ar: w.ar as string, clip: w.clip }))} />
          </Section>
          <Section id="next" title="بعد الحروف">
            <p>
              انتقل إلى <L to="/learn/beginner-words">أول الكلمات</L>: الألوان والعائلة والأيام.
            </p>
          </Section>
        </>
      );
    },
  },
  {
    slug: "beginner-words",
    title: "كلمات إنجليزية للمبتدئين مع النطق والمعنى",
    h1: "كلمات إنجليزية للمبتدئين، مع النطق",
    description:
      "تعلّم كلمات إنجليزية مع النطق والمعنى بالعربي: الألوان والعائلة وأيام الأسبوع والوقت، مع جمل قصيرة تسمعها وتكررها واختبار سريع.",
    lead: "ثلاث مجموعات من كتاب «أول كلماتك»: الألوان، والعائلة، والأيام والوقت. كل كلمة بمعناها وصوتها، وبعدها جمل قصيرة تستعملها فيها مباشرة.",
    icon: "🎨",
    book: "a0",
    related: ["english-alphabet", "daily-conversation", "level-test"],
    faq: [
      { q: "كم كلمة أتعلّم في اليوم؟", a: "ابدأ بخمس إلى عشر كلمات، بشرط أن تسمعها وتقولها وتستعملها في جملة. والأهم أن تراجعها بعد أيام حتى تثبت." },
      { q: "هل أكتب النطق بالعربي؟", a: "الأفضل أن تسمع الكلمة من صوت حقيقي وتكررها. الكتابة بالحروف العربية لا تنقل كل الأصوات الإنجليزية بدقة." },
    ],
    Body: ({ listen }) => {
      const groups = (["t1", "t2", "t14"] as const).map((id) => sampleUnit("a0", id));
      const quiz = groups.flatMap((g) => g.rows.filter((w) => w.ar).map((w) => ({ en: w.en, ar: w.ar as string, clip: w.clip })));
      return (
        <>
          {groups.map(({ unit, rows, clip }) => (
            <Section key={unit.id} id={unit.id} title={`${unit.titleAr} بالإنجليزي (${unit.title})`}>
              <WordList words={rows} />
              {unit.say && unit.say.length > 0 && (
                <>
                  <h3 className="mt-6 text-xl font-bold">جمل تستعمل فيها الكلمات</h3>
                  <Lines lines={unit.say.map((s) => ({ ...s, clip: clip(s.en) }))} label={listen} />
                </>
              )}
            </Section>
          ))}
          <Section id="quiz" title="اختبر نفسك">
            <MeaningQuiz words={quiz} />
          </Section>
        </>
      );
    },
  },
  {
    slug: "daily-conversation",
    title: "تعلّم المحادثة الإنجليزية: جمل يومية مع النطق",
    h1: "المحادثة الإنجليزية اليومية: أول جملك",
    description:
      "تعلّم المحادثة الإنجليزية بالعربي: أول 20 جملة تحتاجها كل يوم مع الترجمة والنطق، ومحادثة تعارف كاملة تسمعها وتكررها جملة جملة.",
    lead: "المحادثة تبدأ بجمل جاهزة تقولها كل يوم. هنا أول 20 جملة من كتاب «أول كلماتك»، ثم محادثة تعارف من الوحدة الأولى في كتاب «خطواتك الأولى»، وكلها بالصوت.",
    icon: "💬",
    book: "b1",
    related: ["beginner-words", "grammar", "a1"],
    faq: [
      { q: "كيف أتدرّب على المحادثة وأنا لوحدي؟", a: "اسمع الجملة ثم أوقف الصوت وقلها بنفسك بنفس السرعة والنغمة. هذه الطريقة (التكرار خلف المتكلم) تدرّب لسانك وأذنك معًا. وبعدها غيّر في الجملة: ضع اسمك أو مدينتك." },
      { q: "أفهم لكن ما أقدر أتكلم، ليش؟", a: "لأن الفهم والكلام مهارتان مختلفتان. الكلام يحتاج تدريبًا بصوت عالٍ، لا قراءة فقط. ابدأ بالجمل القصيرة الجاهزة وكررها حتى تخرج منك بسهولة." },
    ],
    Body: ({ listen }) => {
      const first = sampleUnit("a0", "first");
      const hello = sampleUnit("b1", "1");
      return (
        <>
          <Section id="first-20" title="أول 20 جملة بالإنجليزي">
            <p>اضغط على زر الصوت، ثم قل الجملة بعده. ضع اسمك ومدينتك في الفراغ.</p>
            <Lines lines={(first.unit.say ?? []).map((s) => ({ ...s, clip: first.clip(s.en) }))} label={listen} />
          </Section>
          <Section id="dialog" title="محادثة: التعارف">
            <p>من الوحدة الأولى في كتاب «خطواتك الأولى». اسمعها مرة كاملة، ثم جملة جملة.</p>
            <Lines lines={(hello.unit.dialog ?? []).map((d) => ({ ...d, clip: hello.clip(d.en) }))} label={listen} />
          </Section>
          {hello.unit.say && hello.unit.say.length > 0 && (
            <Section id="say" title="قلها عن نفسك">
              <Lines lines={hello.unit.say.map((s) => ({ ...s, clip: hello.clip(s.en) }))} label={listen} />
            </Section>
          )}
          <Section id="how" title="كيف تتدرّب">
            <ol className="list-decimal space-y-2 ps-6">
              <li>اسمع المحادثة كاملة بدون ما تقرأ.</li>
              <li>اسمعها مرة ثانية وأنت تقرأ الجمل.</li>
              <li>كرر بعد كل جملة بنفس السرعة.</li>
              <li>العب دور أحد الطرفين: اقرأ جملة (A) وجاوب أنت بجملة (B) عن نفسك.</li>
            </ol>
          </Section>
        </>
      );
    },
  },
  {
    slug: "grammar",
    title: "قواعد اللغة الإنجليزية بالعربي: من المبتدئ إلى المتقدم",
    h1: "قواعد اللغة الإنجليزية بالعربي",
    description:
      "قواعد الإنجليزية مشروحة بالعربي ومرتبة حسب المستوى: فعل be، والمضارع البسيط، والماضي، والمضارع التام، والشرط، والمبني للمجهول، مع تمرين تحله الآن.",
    lead: "لا تحتاج كل القواعد مرة واحدة. ابدأ بقاعدة واحدة تستعملها في الكلام، ثم انتقل للتي بعدها. هنا أول قاعدة بالشرح والتمرين، ثم ترتيب القواعد كلها كما تأتي في كتب بلبل من A1 إلى C1.",
    icon: "🧩",
    book: "b1",
    related: ["daily-conversation", "a1", "a2"],
    faq: [
      { q: "ما أول قاعدة أتعلّمها في الإنجليزي؟", a: "فعل be: am وis وare. تحتاجه لتقول اسمك ومن أين أنت وكيف حالك، وهو أساس الأسئلة والنفي." },
      { q: "كم زمن في الإنجليزي؟", a: "الأزمنة الأساسية ثلاثة (الماضي والحاضر والمستقبل)، ولكل منها صيغ: البسيط والمستمر والتام والتام المستمر. تعلّمها بالتدريج: المضارع البسيط والماضي البسيط أولًا." },
    ],
    Body: () => {
      const { unit } = sampleUnit("b1", "1");
      const g = unit.grammar;
      return (
        <>
          {g && (
            <Section id="be" title={`أول قاعدة: ${g.title}`}>
              {g.ar && <p>{g.ar}</p>}
              <Table rows={g.rows} en={g.rows[0].map((_, i) => i)} />
              <GrammarPractice title={g.title} items={g.practice} />
            </Section>
          )}
          <Section id="map" title="ترتيب القواعد من A1 إلى C1">
            <p>هذا ترتيب القواعد في كتب بلبل، قاعدة في كل وحدة، ولكل قاعدة شرح بالعربي وأمثلة وتمارين في الكتاب.</p>
            <div className="grid gap-4 md:grid-cols-2">
              {grammarMap().map((b) => (
                <div key={b.slug} className="card p-4">
                  <h3 className="text-xl font-bold">
                    {b.titleAr} <span className="num text-base" style={{ color: "var(--muted)" }}>{b.level}</span>
                  </h3>
                  <ol className="mt-2 list-decimal space-y-1 ps-6 text-base" lang="en" dir="ltr">
                    {b.topics.map((x) => (
                      <li key={x}>{x}</li>
                    ))}
                  </ol>
                </div>
              ))}
            </div>
          </Section>
        </>
      );
    },
  },
  {
    slug: "a1",
    title: "المستوى A1 في الإنجليزي: ماذا تتعلم؟ مع دروس بالصوت",
    h1: "المستوى A1 في اللغة الإنجليزية",
    description:
      "ماذا يعني المستوى A1 في الإنجليزي، وماذا تقدر تسوي فيه، والموضوعات التي تتعلمها، مع الوحدة الأولى من كتاب «خطواتك الأولى» بالكلمات والصوت.",
    lead: "المستوى A1 هو أول مستوى في الإطار الأوروبي: تفهم وتستعمل عبارات يومية بسيطة، وتعرّف بنفسك، وتسأل وتجيب عن أشياء قريبة منك إذا كان الطرف الثاني يتكلم ببطء ووضوح.",
    icon: "1️⃣",
    book: "b1",
    related: ["a2", "daily-conversation", "grammar"],
    faq: [
      { q: "ما الفرق بين A0 وA1؟", a: "A0 بداية من الصفر: الحروف والأرقام وأول الكلمات. وفي A1 تبدأ تكوّن جملًا وتتكلم عن نفسك ويومك وتسأل أسئلة بسيطة." },
      { q: "كم كلمة في المستوى A1؟", a: `كتاب «خطواتك الأولى» فيه ${n(bookStats("b1").words)} كلمة تقريبًا في 12 وحدة، بعد نحو 350 كلمة في كتاب A0.` },
    ],
    Body: () => {
      const { unit, rows } = sampleUnit("b1", "1");
      return (
        <>
          <Section id="can" title="ماذا تقدر تسوي في نهاية A1">
            <ul className="list-disc space-y-2 ps-6">
              {BOOK_CONTENT.b1.units.flatMap((u) => u.goals?.slice(0, 1) ?? []).map((goal) => (
                <li key={goal.en}>{goal.ar}</li>
              ))}
            </ul>
          </Section>
          <Section id="units" title="الموضوعات">
            <ol className="grid list-decimal gap-1 ps-6 sm:grid-cols-2">
              {BOOK_CONTENT.b1.units.map((u) => (
                <li key={u.id}>
                  {u.titleAr} <span lang="en" style={{ color: "var(--muted)" }}>({u.title})</span>
                </li>
              ))}
            </ol>
          </Section>
          <Section id="sample" title={`جرّب الوحدة الأولى: ${unit.titleAr}`}>
            <WordList words={rows} />
          </Section>
        </>
      );
    },
  },
  {
    slug: "a2",
    title: "المستوى A2 في الإنجليزي: الموضوعات والقواعد مع درس مجاني",
    h1: "المستوى A2 في اللغة الإنجليزية",
    description:
      "المستوى A2 في الإنجليزي: ماذا تقدر تسوي، وموضوعات وقواعد المستوى، مع وحدة «الإجازات» من كتاب «الإنجليزية اليومية» بالكلمات والمحادثة والصوت.",
    lead: "في المستوى A2 تتكلم عن حياتك اليومية بجمل أطول: عن عملك وأهلك وتسوقك وسفرك، وعن ما صار في الماضي وما تخطط له. هذا الدرس فيه وحدة كاملة من كتاب «الإنجليزية اليومية».",
    icon: "2️⃣",
    book: "b2",
    related: ["a1", "grammar", "level-test"],
    faq: [
      { q: "هل A2 يكفي للسفر؟", a: "يكفي لأغلب المواقف البسيطة: الحجز، والسؤال عن الطريق، والطلب في المطعم، والكلام القصير مع الناس. ومع B1 تتعامل مع المواقف غير المتوقعة بثقة أكبر." },
      { q: "ما أهم قواعد A2؟", a: "المضارع البسيط والمستمر، والماضي البسيط (المنتظم والشاذ)، والمقارنة والتفضيل، وكلمات مثل have to وmust، وبداية المضارع التام." },
    ],
    Body: ({ listen }) => {
      const { unit, rows, clip } = sampleUnit("b2", "4");
      const g = unit.grammar;
      return (
        <>
          <Section id="units" title="موضوعات المستوى">
            <ol className="grid list-decimal gap-1 ps-6 sm:grid-cols-2">
              {BOOK_CONTENT.b2.units.map((u) => (
                <li key={u.id}>
                  {u.titleAr} <span lang="en" style={{ color: "var(--muted)" }}>({u.title})</span>
                </li>
              ))}
            </ol>
          </Section>
          <Section id="goals" title={`وحدة ${unit.titleAr}: ماذا ستقدر تسوي`}>
            <ul className="list-disc space-y-2 ps-6">
              {(unit.goals ?? []).map((goal) => (
                <li key={goal.en}>{goal.ar}</li>
              ))}
            </ul>
          </Section>
          <Section id="words" title="الكلمات">
            <WordList words={rows} />
          </Section>
          {unit.dialog && (
            <Section id="dialog" title="المحادثة">
              <Lines lines={unit.dialog.map((d) => ({ ...d, clip: clip(d.en) }))} label={listen} />
            </Section>
          )}
          {g && (
            <Section id="grammar" title={`القاعدة: ${g.title}`}>
              {g.ar && <p>{g.ar}</p>}
              <Table rows={g.rows} en={g.rows[0].map((_, i) => i)} />
              <GrammarPractice title={g.title} items={g.practice} />
            </Section>
          )}
        </>
      );
    },
  },
  {
    slug: "ielts",
    title: "تعلّم الإنجليزية للآيلتس: محادثة الآيلتس خطوة بخطوة",
    h1: "تعلّم الإنجليزية للآيلتس: اختبار المحادثة",
    description:
      "كيف يجري اختبار المحادثة في الآيلتس بأجزائه الثلاثة، وعلى أي أساس يُقيَّم، وأسئلة تدريب حقيقية من كتاب «جاهز للآيلتس» مع خطة من B1 إلى C1.",
    lead: "اختبار المحادثة في الآيلتس مقابلة مع ممتحن تستغرق من 11 إلى 14 دقيقة، في ثلاثة أجزاء. الاستعداد له يبدأ قبل الاختبار بكثير: بمفردات كافية وقواعد تخليك تجيب إجابات أطول.",
    icon: "🎓",
    book: "b3",
    related: ["level-test", "grammar", "english-from-zero"],
    faq: [
      { q: "من أي مستوى أبدأ التحضير للآيلتس؟", a: "التحضير المفيد يبدأ عادة من B1، حين تقدر تتكلم عن تجاربك وآرائك. قبل ذلك ركّز على المفردات والقواعد الأساسية. جرّب اختبار المستوى السريع لتعرف من أين تبدأ." },
      { q: "هل كتب بلبل تضمن درجة معينة في الآيلتس؟", a: "لا. الكتب من 3 إلى 7 تدرّبك على المفردات والقواعد ومحادثة الآيلتس في كل وحدة، والدرجة تعتمد على مستواك وتدريبك. لا أحد يقدر يضمن درجة." },
      { q: "على أي أساس تُقيَّم المحادثة؟", a: "على أربعة معايير: الطلاقة وترابط الكلام، والمفردات، وتنوّع القواعد ودقتها، والنطق." },
    ],
    Body: () => {
      const sp = BOOK_CONTENT.b3.units[0].speaking;
      return (
        <>
          <Section id="format" title="أجزاء اختبار المحادثة">
            <Table
              head={["الجزء", "المدة", "ماذا يحدث"]}
              rows={[
                ["الجزء الأول", "4–5 دقائق", "أسئلة عنك: عملك أو دراستك، وبيتك، واهتماماتك."],
                ["الجزء الثاني", "دقيقة تحضير، ثم حتى دقيقتين كلام", "بطاقة فيها موضوع ونقاط، وتتكلم عنه وحدك."],
                ["الجزء الثالث", "4–5 دقائق", "نقاش أعمق مرتبط بموضوع الجزء الثاني: آراء وأسباب ومقارنات."],
              ]}
            />
            <p>ويُقيَّم كلامك على أربعة معايير: الطلاقة وترابط الكلام، والمفردات، وتنوّع القواعد ودقتها، والنطق.</p>
          </Section>
          {sp && (
            <Section id="sample" title="تدرّب الآن: أسئلة من الوحدة الأولى في «جاهز للآيلتس»">
              <h3 className="text-xl font-bold">الجزء الأول</h3>
              <ul className="list-disc space-y-1 ps-6" lang="en" dir="ltr">
                {sp.part1.map((q) => (
                  <li key={q}>{q}</li>
                ))}
              </ul>
              <h3 className="text-xl font-bold">الجزء الثاني</h3>
              <div className="card p-4" lang="en" dir="ltr">
                <p className="font-bold">{sp.part2.topic}</p>
                <p className="mt-2 text-base">You should say:</p>
                <ul className="list-disc ps-6 text-base">
                  {sp.part2.points.map((x) => (
                    <li key={x}>{x}</li>
                  ))}
                </ul>
              </div>
              <h3 className="text-xl font-bold">الجزء الثالث</h3>
              <ul className="list-disc space-y-1 ps-6" lang="en" dir="ltr">
                {sp.part3.map((q) => (
                  <li key={q}>{q}</li>
                ))}
              </ul>
              <Tip>سجّل إجابتك بجوالك، ثم اسمعها: هل وقفت كثيرًا؟ هل كررت نفس الكلمات؟ هل أعطيت سببًا ومثالًا؟</Tip>
            </Section>
          )}
          <Section id="path" title="الطريق من B1 إلى C1">
            <Table
              head={["الكتاب", "المستوى", "في كل وحدة"]}
              rows={(["b3", "b4", "b5", "b6", "b7"] as const).map((s) => [BOOK_CONTENT[s].book.titleAr, <span key="l" className="num">{BOOK_CONTENT[s].book.level}</span>, BOOK_CONTENT[s].book.promiseAr ?? ""])}
            />
          </Section>
        </>
      );
    },
  },
  {
    slug: "level-test",
    title: "اختبار تحديد مستوى اللغة الإنجليزية مجانًا",
    h1: "اختبار سريع لمستواك في الإنجليزي",
    description:
      "اختبار مجاني وسريع لتحديد مستوى اللغة الإنجليزية من A0 إلى C1 بالمفردات: اختر معنى كل كلمة، واعرف مستواك التقريبي والكتاب المناسب لك.",
    lead: "كل مستوى أربع كلمات من كتب بلبل، من الأسهل إلى الأصعب. اختر معنى كل كلمة بالعربي. إذا عرفت ثلاثًا من أربع تنتقل للمستوى التالي، وإذا لا يتوقف الاختبار ويقترح عليك الكتاب المناسب.",
    icon: "🎯",
    book: "a0",
    related: ["english-from-zero", "a1", "ielts"],
    faq: [
      { q: "هل هذا اختبار رسمي؟", a: "لا. هو تقدير سريع من المفردات فقط، يساعدك تختار نقطة البداية. الاختبارات الرسمية تقيس الاستماع والقراءة والكتابة والمحادثة." },
      { q: "ماذا أفعل إذا كانت النتيجة بين مستويين؟", a: "ابدأ من المستوى الأقل. مراجعة السهل سريعة، والفجوات في الأساس تتعبك لاحقًا." },
    ],
    Body: ({ locale }) => {
      const books: TestBook[] = BOOK_SLUGS.map((s) => ({ slug: s, level: BOOK_CONTENT[s].book.level, title: locale === "ar" ? BOOK_CONTENT[s].book.titleAr : BOOK_CONTENT[s].book.title }));
      return (
        <Section id="test" title="ابدأ الاختبار">
          <LevelTest bands={levelTest()} books={books} />
        </Section>
      );
    },
  },
];

export const guideBySlug = (slug: string) => GUIDES.find((g) => g.slug === slug);
