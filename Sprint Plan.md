فيما يلي Sprint Plan تنفيذي يوصلك إلى MVP يعمل بسرعة ثم يتطور تدريجيًا بدون إعادة بناء مؤلمة. (Django + PostgreSQL فقط)

مبادئ التنفيذ (حتى لا تتعطل)

ابدأ بـ “قراءة المحتوى + تتبع التقدم” قبل التمارين/الاختبارات. هذا يعطي منصة قابلة للاستخدام مبكرًا.

ثبت أسماء الكيانات من البداية: Course/Chapter/Lesson/Exercise/Quiz… (كما اتفقنا).

افصل المحتوى عن محاولات الطلاب منذ Sprint 1.

كل Sprint ينتهي بـ Feature قابل للاستخدام + بيانات تجريبية + اختبارات أساسية.

Sprint 0  — التأسيس السريع

الهدف: مشروع شغال، قاعدة بيانات، بنية تطبيقات، نشر داخلي.

Deliverables

إعداد المشروع + إعدادات بيئة (dev/prod)

PostgreSQL + migrations تعمل

تقسيم apps (اقتراح):

accounts, curriculum, assessment, progress, core

إعداد Auth + Admin جاهز

إعداد static/media + logging

Seed بيانات بسيطة (Course واحد + Chapter + Lesson)

خروج هذا السبرنت: تقدر تفتح الـAdmin وتشوف Course/Chapter/Lesson.

Sprint 1 (أسبوع 1) — مسار تعليمي قابل للتصفح (Content Browsing MVP)

الهدف: الطالب يستطيع تصفح المنهج وقراءة الدروس من الواجهة.

Features

صفحات:

Course landing

Chapter list داخل الدورة

Lesson view مع Next/Prev

Slugs/URLs نظيفة

نظام نشر بسيط للمحتوى: draft/published (اظهر published فقط)

تحسين Admin لإدخال المحتوى بسرعة (ترتيب order_index، بحث، فلاتر)

Acceptance criteria

مستخدم يفتح الدورة → فصل → درس.

التنقل بين الدروس يعمل.

المحتوى المخفي (draft) لا يظهر.

Sprint 2  — تتبع التقدم (LessonProgress + Enrollment)

الهدف: المنصة “تعليمية” فعليًا: تحفظ أين وصل الطالب.

Features

Enrollment تلقائي عند أول دخول للدورة (أو زر “ابدأ الدورة”)

LessonProgress:

زر “تم/Completed”

عرض شريط التقدم لكل Chapter

صفحة “لوحة التقدم” للطالب

قواعد بسيطة:

Unique (user, lesson)

حساب % إنجاز فصل ودورة

Acceptance criteria

الطالب يعلّم درس كـ Completed.

تظهر النسبة وتتحدث فورًا.

لوحة التقدم تعرض حالة الدروس.

Sprint 3  — تمارين MVP (Exercises: MCQ + Short Answer)

الهدف: إضافة ممارسة سريعة بدون تعقيد.

Features

Exercise مرتبط بالـChapter (و optional Lesson)

نوعان فقط في هذه المرحلة:

MCQ (ExerciseChoice)

Short Answer (EvaluationRule بسيط: exact_match / contains_keywords)

صفحة التمرين:

عرض السؤال

إرسال إجابة

نتيجة + Feedback

ExerciseAttempt:

حفظ المحاولة

عرض آخر محاولات

Acceptance criteria

تمرين MCQ يصحح تلقائيًا.

Short Answer يصحح بقواعد بسيطة.

كل محاولة محفوظة ومؤرخة.

Sprint 4 (أسبوع 4) — اختبارات الفصل (Quiz MVP)

الهدف: اختبار فصل كامل مع درجات ومحاولات.

Features

Quiz لكل Chapter

QuizQuestion + QuizChoice

QuizAttempt:

بدء → تقديم → نتيجة

صفحة نتيجة:

الدرجة

الأسئلة الخاطئة + تفسير (explanation)

Acceptance criteria

اختبار من 10 أسئلة يعمل end-to-end.

الدرجة تُحسب وتُحفظ.

يمكن إعادة المحاولة (حسب attempts_allowed).

Sprint 5 — تحسين تجربة المحتوى + محرك توصيات بسيط

الهدف: منصة “مريحة” للاستخدام اليومي.

Features

بحث داخل المحتوى (Lessons/Exercises) (Postgres full-text لاحقًا، الآن بحث بسيط)

فلاتر حسب Chapter / difficulty

prerequisites (إن احتجتها): منع فتح درس متقدم قبل السابق (قابل للإيقاف)

تحسين UX:

Breadcrumbs

“تابع من حيث توقفت”

قائمة درس جانبية داخل الفصل

Acceptance criteria

الطالب يرجع ويكمل من آخر درس.

البحث يعثر على الدروس بسهولة.

Sprint 6  — لوحة إدارة احترافية للمحتوى (Editorial Workflow)

الهدف: جعل إنتاج المحتوى سريع ومنظم.

Features

حالات النشر: draft → in_review → published → archived

ContentReviewLog (من نشر/راجع)

Admin Actions:

إرسال للمراجعة

نشر/أرشفة

إحصائيات بسيطة في Admin:

عدد الدروس المنشورة

أكثر الفصول نشاطًا

Acceptance criteria

كاتب يرفع draft → Reviewer يوافق → ينشر.

كل خطوة مسجلة.

Sprint 7  — جودة + أمان + أداء

الهدف: منصة مستقرة قبل التوسع.

Features

Permissions واضحة:

Student (قراءة/محاولات)

Author (إنشاء/تعديل draft)

Reviewer (publish)

Rate limiting بسيط على submit endpoints

تحسين queries (select_related/prefetch_related)

Indexes أساسية:

(user, lesson) progress

attempts by user/date

slugs unique

Tests:

مسارات أساسية + تصحيح MCQ + حساب تقدم

Acceptance criteria

لا يوجد N+1 في الصفحات الأساسية.

صلاحيات لا تسمح بتسريب draft.

Sprint 8 (أسبوع 8+) — ميزات متقدمة (حسب الأولوية)

اختر من التالي حسب ما يهمك:

Command Practice (قواعد Regex/keywords متقدمة)

بنك أسئلة (إعادة استخدام Questions عبر Quizzes)

شهادات وإنجازات (Badges/Certificate)

تهيئة متعددة اللغات (عربي/إنجليزي)

Full-text search حقيقي بـPostgres

تقارير تقدم للمدرب (إن وجد)

ترتيب التنفيذ الذي يضمن “يعمل بسرعة”

Content browsing (Sprint 1)

Progress tracking (Sprint 2)

Exercises MVP (Sprint 3)

Quizzes MVP (Sprint 4)
ثم تحسينات + إدارة + جودة (Sprint 5–7)
