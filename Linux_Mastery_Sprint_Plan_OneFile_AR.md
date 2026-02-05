خطة تنفيذ منصة Linux Mastery التعليمية
Django + PostgreSQL | منصة لتعلم لينكس من الصفر حتى الاحتراف
تاريخ الإصدار: 2026-02-05

1) الهدف ونطاق المشروع
إنشاء منصة تعليمية متخصصة في تعلم لينكس فقط، تعتمد مساراً منهجياً (Course → Chapters → Lessons) ومحتوى تطبيقي (Exercises + Quizzes) مع تتبع تقدّم الطالب. الهدف في البداية هو إطلاق MVP سريع يعمل فعلياً، ثم تطويره تدريجياً دون تعارضات أو إعادة بناء مكلفة.
2) مبادئ تمنع التعارضات وتضمن التكامل
    • تثبيت أسماء الكيانات (Course, Chapter, Lesson, Exercise, Quiz, Question, Choice, Progress, Attempt) منذ اليوم الأول.
    • فصل نماذج المحتوى (Curriculum/Assessment) عن نماذج تفاعل الطالب (Progress/Attempts).
    • إطلاق MVP قابل للاستخدام مبكراً: (تصفح المحتوى + تتبع التقدم) قبل أي تعقيد في التمارين/الاختبارات.
    • الاعتماد على migrations صغيرة ومتسلسلة؛ يمنع تعديل migration منشور—بل يتم إنشاء migrations جديدة.
    • قواعد صلاحيات واضحة منذ البداية (Student/Author/Reviewer/Admin) لمنع تسريب محتوى غير منشور.
    • كل Sprint ينتهي بميزة مستخدمة فعلياً + بيانات تجريبية + اختبارات أساسية.
3) البنية العامة للمشروع (Project Architecture)
3.1 تقسيم التطبيقات (Django Apps)
    • core: إعدادات عامة، أدوات مشتركة، constants، base models (timestamps, status).
    • accounts: UserProfile والأدوار والصلاحيات.
    • curriculum: Course/Chapter/Lesson/LessonResource.
    • assessment: Exercise/ExerciseChoice/ExerciseEvaluationRule + Quiz/QuizQuestion/QuizChoice.
    • progress: Enrollment/LessonProgress/ExerciseAttempt/QuizAttempt/QuizAnswer.
3.2 سياسات النشر والحالات (Content Workflow)
ContentStatus
draft, in_review, published, archived
ProgressStatus
not_started, in_progress, completed
قواعد العرض
إظهار published فقط للطلاب. المسودة/المراجعة مرئية للمحررين حسب الصلاحيات.

3.3 قواعد التسمية (Naming Standard)
لتجنب أي اختلاط في المصطلحات، يمنع استخدام أسماء بديلة مثل Module/Unit/Section. المعتمد فقط:
    • Course, Chapter, Lesson, LessonResource
    • Exercise, ExerciseChoice, ExerciseEvaluationRule
    • Quiz, QuizQuestion, QuizChoice
    • Enrollment, LessonProgress, ExerciseAttempt, QuizAttempt, QuizAnswer
    • UserProfile, ContentReviewLog (اختياري لاحقاً)
4) ملخص النماذج والعلاقات (Models & Relations Summary)
ملخص سريع للعلاقات الأساسية (التفاصيل في التصميم المنطقي/ERD لاحقاً إذا رغبت):
    • Course 1→N Chapter
    • Chapter 1→N Lesson, Exercise, Quiz
    • Lesson M↔M Lesson (prerequisites) [اختياري]
    • Exercise 1→N ExerciseChoice (للـMCQ) أو 1→N ExerciseEvaluationRule (للنصي/الأوامر)
    • Quiz 1→N QuizQuestion 1→N QuizChoice
    • User 1→N Enrollment (لكل Course)
    • User 1→N LessonProgress (لكل Lesson)
    • User 1→N ExerciseAttempt (لكل Exercise)
    • User 1→N QuizAttempt 1→N QuizAnswer
5) خطة السبرنتات (Sprint Plan) — تنفيذ متسلسل بدون تعارضات
مدة السبرنت المقترحة: أسبوع. يمكن دمج/تقسيم السبرنت حسب وقتك، لكن ترتيب الاعتمادات (Dependencies) يجب أن يبقى كما هو لضمان التكامل وعدم ظهور تعارضات.
5.1 خريطة الاعتمادات (Dependency Map)
    • Sprint 0 → شرط لكل شيء (تهيئة المشروع).
    • Sprint 1 (تصفح المحتوى) يعتمد على Sprint 0.
    • Sprint 2 (تتبع التقدم) يعتمد على Sprint 1.
    • Sprint 3 (تمارين MVP) يعتمد على Sprint 2.
    • Sprint 4 (اختبارات MVP) يعتمد على Sprint 2 (و يفضل بعد Sprint 3).
    • Sprint 5 (تحسينات UX/بحث/Prerequisites) يعتمد على 1-4.
    • Sprint 6 (Workflow تحرير/مراجعة) يمكن البدء به جزئياً بعد Sprint 1، لكنه يُستكمل بعد تثبيت المحتوى.
    • Sprint 7 (جودة/أمان/أداء) مستمر، لكن يُنفّذ كتجميع بعد استقرار الوظائف الأساسية.
Sprint 0 (اليوم 1–3) — التأسيس السريع
الهدف: مشروع Django جاهز + PostgreSQL + Admin + بنية apps + بيانات تجريبية
المخرجات (Deliverables):
    • إنشاء مشروع Django وإعداد PostgreSQL وملفات settings (dev/prod).
    • تجهيز apps الأساسية: core/accounts/curriculum/assessment/progress.
    • تهيئة Django Admin وتسجيل النماذج الأساسية (Course/Chapter/Lesson).
    • Seed بيانات: Course واحد + Chapter واحد + 3 Lessons.
    • تجهيز نظام ملفات static/media + logging.
معايير القبول (Acceptance Criteria):
    • تشغيل السيرفر محلياً مع PostgreSQL بدون أخطاء.
    • الدخول للـAdmin وإنشاء/تعديل Course/Chapter/Lesson.
    • عرض صفحة بسيطة (حتى لو مؤقتة) تؤكد أن المشروع يعمل.
إجراءات منع التعارض (Anti-Conflict Rules):
    • عدم بناء أي منطق تقييم/محاولات الآن—فقط هيكل.
    • المحافظة على migrations صغيرة؛ أي تغيير لاحق يتم عبر migration جديد.
    • تثبيت conventions: slug uniqueness, order_index لكل كيان مرتب.

Sprint 1 (أسبوع 1) — تصفح المنهج (Content Browsing MVP)
الهدف: واجهة متعلم تتصفح Course → Chapters → Lessons مع تنقل مرتب وإظهار published فقط
المخرجات (Deliverables):
    • صفحة الدورة (Course landing) + قائمة الفصول (Chapters).
    • صفحة الفصل تعرض قائمة الدروس بالترتيب.
    • صفحة الدرس تعرض المحتوى + Next/Prev.
    • فلترة المحتوى حسب status=published للطالب.
    • تحسين Admin: فلاتر status، البحث، ترتيب order_index.
معايير القبول (Acceptance Criteria):
    • مستخدم يفتح الدورة ثم فصل ثم درس بدون 404.
    • الدرس التالي/السابق يعمل بشكل صحيح حسب order_index.
    • المحتوى draft لا يظهر للطالب.
إجراءات منع التعارض (Anti-Conflict Rules):
    • تجنب إدخال Progress هنا لتقليل التصادم مع تصميم Sprint 2.
    • تثبيت URLs/Slugs قبل أي بيانات كبيرة لتجنب كسر الروابط لاحقاً.

Sprint 2 (أسبوع 2) — تتبع التقدم (Enrollment + LessonProgress)
الهدف: حفظ تقدم الطالب في الدروس وإظهار نسب الإنجاز
المخرجات (Deliverables):
    • Enrollment: إنشاء تسجيل الطالب في الدورة (تلقائي عند بدء التعلم أو زر ابدأ).
    • LessonProgress: حالات not_started/in_progress/completed + زر (تم).
    • واجهة تقدم: نسبة إنجاز كل Chapter + إجمالي الدورة.
    • ميزة 'تابع من حيث توقفت' (آخر درس تم فتحه/آخر in_progress).
معايير القبول (Acceptance Criteria):
    • عند الضغط على 'تم' يصبح الدرس completed ويُحفظ timestamp.
    • لوحة التقدم تتحدث فوراً وتُظهر نسب صحيحة.
    • Unique constraint على (user, lesson) تمنع تكرار سجلات التقدم.
إجراءات منع التعارض (Anti-Conflict Rules):
    • منع أي ربط عميق بين progress وassessment الآن.
    • الاعتماد على استعلامات محسّنة (select_related/prefetch) لتجنب N+1 مبكراً.

Sprint 3 (أسبوع 3) — تمارين MVP (Exercises: MCQ + Short Answer)
الهدف: إضافة تمارين بسيطة بتصحيح تلقائي وحفظ المحاولات
المخرجات (Deliverables):
    • Exercise مرتبط بالـChapter (و optional Lesson).
    • نوع MCQ عبر ExerciseChoice + تصحيح تلقائي.
    • نوع Short Answer عبر ExerciseEvaluationRule (exact/contains_keywords).
    • ExerciseAttempt: حفظ الإجابة والنتيجة والدرجة والتغذية الراجعة.
    • صفحة تمرين: عرض السؤال، إرسال، عرض النتيجة، سجل المحاولات.
معايير القبول (Acceptance Criteria):
    • MCQ: اختيار صحيح يعطي is_correct=True وscore=max_score.
    • Short Answer: تطبيق قواعد تقييم بسيطة وتخزين feedback.
    • كل محاولة محفوظة ومؤرخة وتظهر في سجل الطالب.
إجراءات منع التعارض (Anti-Conflict Rules):
    • عدم إضافة أنواع تمرين متقدمة الآن (command_practice/scenario) لتجنب انفجار المتطلبات.
    • إبقاء شكل submitted_answer مرناً (نص أو JSON) لكن بواجهة موحدة على مستوى الخدمة/المعالجة.

Sprint 4 (أسبوع 4) — اختبارات الفصل (Quiz MVP)
الهدف: اختبار لكل فصل مع محاولات ونتائج وتفسير للأخطاء
المخرجات (Deliverables):
    • Quiz لكل Chapter + إعدادات (time_limit, attempts_allowed, passing_score).
    • QuizQuestion + QuizChoice (MCQ/True-False كبداية).
    • QuizAttempt: start/submit + حساب total_score + passed.
    • QuizAnswer: حفظ إجابات كل سؤال.
    • صفحة نتيجة تعرض الدرجة + الأسئلة الخاطئة + explanation.
معايير القبول (Acceptance Criteria):
    • اختبار من 10 أسئلة يعمل end-to-end.
    • حساب الدرجة صحيح ومحفوظ في QuizAttempt.
    • تعدد المحاولات يعمل ضمن attempts_allowed.
إجراءات منع التعارض (Anti-Conflict Rules):
    • لا تربط النجاح في Quiz بقفل الدروس تلقائياً قبل اكتمال Sprint 5 (حتى لا تتضارب قواعد القفل).
    • التأكد من atomic submit (معاملة واحدة) لحفظ attempt+answers.

Sprint 5 (أسبوع 5) — تحسين التجربة (UX + Search + Prerequisites)
الهدف: منصة مريحة للاستخدام اليومي وتوسّع منطقي بدون كسر
المخرجات (Deliverables):
    • بحث بسيط داخل الدروس/التمارين (يمكن تطويره لاحقاً لـPostgres FTS).
    • فلاتر حسب Chapter/difficulty/status.
    • Prerequisites للدروس (اختياري) + سياسة فتح المحتوى (قابلة للإيقاف).
    • تحسين التنقل: breadcrumbs، قائمة جانبية للفصل، Continue learning.
    • ملخص فصل: ما تم إنجازه + المتبقي.
معايير القبول (Acceptance Criteria):
    • البحث يعيد نتائج صحيحة ومرتبة بشكل مقبول.
    • Continue learning ينقلك لآخر درس غير مكتمل.
    • Prerequisites (إن فُعّلت) تمنع فتح درس متقدم دون المتطلبات.
إجراءات منع التعارض (Anti-Conflict Rules):
    • تفعيل prerequisites خلف feature flag (إعداد) لتجنب تعطيل المستخدمين أثناء التطوير.
    • عدم إدخال ميزات تحرير متقدمة هنا—تُترك لـSprint 6.

Sprint 6 (أسبوع 6) — إدارة المحتوى باحتراف (Editorial Workflow)
الهدف: سير عمل تحرير/مراجعة/نشر مع سجل عمليات
المخرجات (Deliverables):
    • تطبيق حالات: draft/in_review/published/archived على المحتوى الأساسي.
    • صلاحيات Author/Reviewer على مستوى Admin.
    • ContentReviewLog لتوثيق عمليات الإرسال للمراجعة والنشر والأرشفة.
    • لوحات إحصائية بسيطة في Admin (عدادات: published/draft...).
معايير القبول (Acceptance Criteria):
    • Author يرسل محتوى للمراجعة، Reviewer ينشره.
    • الطالب لا يرى إلا published.
    • كل تغيير حالة يُسجل في ContentReviewLog.
إجراءات منع التعارض (Anti-Conflict Rules):
    • توحيد status في BaseModel لتجنب تكرار الحقول والمنطق في كل نموذج.
    • فرض صلاحيات التغيير من السيرفر (ليس فقط UI).

Sprint 7 (أسبوع 7) — الجودة والأمان والأداء (Stabilization)
الهدف: تثبيت الاستقرار قبل التوسع: permissions + indexes + tests + مراقبة
المخرجات (Deliverables):
    • تقوية نظام الصلاحيات (Groups/Permissions) واختبارات وصول (access tests).
    • Rate limiting بسيط على endpoints الحساسة (submit attempts).
    • تحسين أداء الاستعلامات وإضافة indexes الأساسية.
    • اختبارات: browse + progress + exercises grading + quiz scoring.
    • مراقبة أخطاء (logging) وإعدادات إنتاج محسنة.
معايير القبول (Acceptance Criteria):
    • لا يوجد تسريب لمحتوى غير منشور حتى مع روابط مباشرة.
    • زمن تحميل صفحات الفصل/الدرس مقبول مع بيانات أكبر.
    • حزمة اختبارات تمر قبل الإطلاق.
إجراءات منع التعارض (Anti-Conflict Rules):
    • أي تحسين أداء يجب أن يسبق بإثبات (Query count/slow queries) لتجنب تغييرات عشوائية.
    • لا تغيّر schemas جذرياً هنا؛ إن احتجت تغييراً فليكن عبر migrations متوافقة.

6) Backlog تفصيلي (User Stories → Tasks) للسبرنتات 0–4 (MVP سريع)
هذا القسم يضمن أن البناء يكون متسلسل ويقلل احتمالات التعارض.
6.1 Sprint 0 — Stories
    • كـ Admin أريد إعداد مشروع وتشغيله على PostgreSQL حتى أبدأ إدخال محتوى.
    • كـ Admin أريد لوحة Admin منظمة لإدارة Course/Chapter/Lesson.
Tasks:
    1. تهيئة settings (dev/prod) + env vars.
    2. إنشاء apps وتقسيمها وربطها في INSTALLED_APPS.
    3. تهيئة Admin وتسجيل النماذج الأساسية.
    4. Seed بيانات أولية.
6.2 Sprint 1 — Stories
    • كـ Student أريد رؤية الدورة ثم فصولها ثم الدروس لبدء التعلم.
    • كـ Student أريد تنقل next/prev داخل الدروس.
Tasks:
    5. إنشاء views/pages: course, chapter, lesson.
    6. فلترة published فقط + بناء slugs ومسارات نظيفة.
    7. تنفيذ next/prev باستخدام order_index داخل الفصل.
    8. تحسين Admin للإدخال السريع (list_display, filters, ordering).
6.3 Sprint 2 — Stories
    • كـ Student أريد تتبع الدروس التي أكملتها.
    • كـ Student أريد لوحة تُظهر تقدمي في كل فصل.
Tasks:
    9. Enrollment: منطق البدء/التسجيل.
    10. LessonProgress: create/update + unique constraint.
    11. UI: زر 'تم' + صفحة progress dashboard.
    12. حساب النسب (chapter/course) بكفاءة.
6.4 Sprint 3 — Stories
    • كـ Student أريد تمارين MCQ مع تصحيح فوري.
    • كـ Student أريد تمارين إجابة قصيرة مع تغذية راجعة.
Tasks:
    13. Exercise + ExerciseChoice + ExerciseEvaluationRule + ExerciseAttempt.
    14. UI للتمرين + submit endpoint.
    15. خدمة grading بسيطة (MCQ/Short Answer).
    16. عرض سجل المحاولات.
6.5 Sprint 4 — Stories
    • كـ Student أريد اختبار نهاية الفصل.
    • كـ Student أريد نتيجة واضحة مع تفسير.
Tasks:
    17. Quiz + QuizQuestion + QuizChoice + QuizAttempt + QuizAnswer.
    18. UI: start/submit + result page.
    19. Scoring + attempts_allowed + passing_score.
    20. تخزين explanations وإظهارها.
7) قواعد التكامل والجودة (Integration Rules) — تمنع التعارضات
7.1 قواعد قاعدة البيانات (PostgreSQL)
    • Unique constraints: slugs ضمن نطاقها (مثلاً Lesson.slug فريد داخل Chapter)، و( user, lesson ) للتقدم.
    • Indexes: على (chapter_id, order_index) للدروس/التمارين/الاختبارات؛ وعلى (user_id, created_at) للمحاولات.
    • عدم حذف السجلات التعليمية نهائياً في الإنتاج: استخدام archived/status لتفادي كسر علاقات المحاولات.
7.2 قواعد الترحيلات (Migrations)
    • ممنوع تعديل migration بعد دمجها/نشرها؛ أي تغيير يتم عبر migration جديد.
    • كل Sprint قد ينتج عدة migrations صغيرة بدلاً من واحدة ضخمة.
    • قبل نهاية كل Sprint: تشغيل migrations على قاعدة فارغة وعلى قاعدة تحتوي بيانات تجريبية للتأكد من التوافق.
7.3 قواعد API/Views (بدون تعقيد زائد)
    • حافظ على endpoints قليلة وواضحة: browse, mark_complete, submit_exercise, start_quiz, submit_quiz.
    • التحقق من الصلاحيات في السيرفر دائماً.
    • أي منطق تقييم (grading) يكون داخل service layer لتفادي تكرار المنطق بين views.
8) خطة الإطلاق المرحلي (Release Strategy)
    • Release 0: بعد Sprint 1 — منصة تصفح المحتوى (قراءة فقط).
    • Release 1: بعد Sprint 2 — تعلم + تقدم (قيمة حقيقية للمستخدم).
    • Release 2: بعد Sprint 3 — تمارين (تفاعل يومي).
    • Release 3: بعد Sprint 4 — اختبارات فصل (قياس مستوى).
    • Release 4: بعد Sprint 6–7 — إدارة محتوى احترافية + جودة وإنتاج.
9) قائمة تحقق (Checklist) قبل أي إطلاق
    • لا يوجد محتوى draft ظاهر للطلاب.
    • الروابط الأساسية تعمل (course → chapter → lesson).
    • تقدم الدروس محفوظ ومُحتسب بشكل صحيح.
    • تمارين/اختبارات: حساب الدرجات صحيح وحفظ المحاولات يعمل.
    • فحوصات صلاحيات (Student vs Author/Reviewer) ناجحة.
    • استعلامات الصفحات الرئيسية لا تعاني من N+1.
    • نسخة احتياطية للقاعدة قبل نشر تغييرات Schema.
