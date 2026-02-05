
 1) التصوّر الكامل للمنصة (Product + Architecture)

 هدف المنصة

منصة تعليمية متخصصة في **تعلم لينكس من الصفر إلى الاحتراف** تعتمد على:

* مسار تعليمي واضح (منهج/فصول/دروس)
* محتوى عملي (تمارين + اختبارات)
* تتبّع تقدّم المتعلم
* شهادات/إنجازات اختيارية
* لوحة تحكم للإدارة والتحرير والمراجعة

 الأدوار (Roles)

* **Student**: يتعلم، يحل تمارين، يجتاز اختبارات، يرى تقدّمه.
* **Instructor/Author** (اختياري): يكتب المحتوى (دروس/تمارين/اختبارات).
* **Reviewer/Editor** (اختياري): يراجع ويوافق على المحتوى قبل النشر.
* **Admin**: صلاحيات كاملة.

> من منظور Django: يمكن استخدام User واحد + Profile + RBAC (Groups/Permissions).

---

 وحدات المنصة الأساسية (Core Modules)

 A) المنهج (Curriculum / Content)

* **Course واحد فقط**: “Linux Mastery”
* داخل الـCourse:

  * **Chapters** (فصول/وحدات)
  * داخل كل Chapter:

    * **Lessons** (دروس)
    * **Exercises** (تمارين)
    * **Quizzes** (اختبارات)
* كل Lesson لها:

  * محتوى (Markdown/HTML)
  * مرفقات اختيارية (صور/ملفات)
  * متطلبات مسبقة (Prerequisites) اختيارية

 B) التعلّم والتقدّم (Learning / Progress)

* تتبّع:

  * الدروس المكتملة
  * محاولات التمارين ونتائجها
  * محاولات الاختبارات ودرجاتها
  * نسبة إنجاز الفصل/الدورة
* قواعد:

  * يمكن “إكمال الدرس” يدويًا أو تلقائيًا عند الوصول لنهاية المحتوى
  * التمرين قد يكون “نصي/اختيار من متعدد/عملي (أوامر)” (لا نكتب تنفيذ أوامر الآن—فقط تصميم)

 C) التمارين (Exercises)

أنواع تمرين مقترحة:

* **MCQ** اختيار من متعدد
* **Short Answer** إجابة قصيرة
* **Command Practice** تمرين أوامر (المتعلم يكتب أمر/مخرجات متوقعة)
* **Scenario** سيناريو عملي خطوة بخطوة

التقييم:

* تلقائي (MCQ/Short)
* شبه تلقائي (مطابقة Regex / كلمات مفتاحية)
* يدوي (للسيناريوهات المتقدمة) — اختياري

 D) الاختبارات (Quizzes)

* اختبار مرتبط بـChapter (أو Lesson اختياريًا)
* أسئلة متعددة
* محاولات متعددة + أعلى درجة / آخر درجة حسب إعدادات الاختبار

 E) لوحة الإدارة والتحرير (Admin/Editorial)

* حالة المحتوى: Draft → In Review → Published → Archived
* سجل تعديل (Revision) اختياري لاحقًا
* إحصائيات بسيطة: عدد الدروس المنشورة، متوسط الدرجات…

 F) حساب المستخدم والملف الشخصي

* بيانات أساسية
* إعدادات (لغة، تفضيلات)
* مستوى/شارات/إنجازات

---

 صفحات وتجربة المستخدم (UX Flow)

**واجهة الطالب:**

1. صفحة الدورة “Linux Mastery”
2. قائمة الفصول (Chapters) مع شريط تقدّم لكل فصل
3. داخل الفصل:

   * قائمة الدروس
   * قسم التمارين
   * قسم الاختبار
4. صفحة الدرس:

   * محتوى + تنقل التالي/السابق
   * زر “تمت”
5. صفحة التمرين:

   * حل + إرسال
   * نتيجة/تغذية راجعة + محاولات
6. صفحة الاختبار:

   * بدء محاولة → أسئلة → إرسال → نتيجة
7. لوحة التقدم:

   * إنجاز عام + إنجاز لكل فصل + سجل المحاولات

**واجهة الإدارة (Admin):**

* إدارة المحتوى (Course/Chapters/Lessons/Exercises/Quizzes)
* اعتماد المحتوى (workflow)
* إدارة المستخدمين
* مراجعة محاولات يدوية (إن وجدت)

---

 قرارات تصميم مهمّة (منع الاختلاط + قابلية التوسّع)

* **Course واحد** الآن، لكن نصمّم الـSchema بحيث يدعم إضافة دورات مستقبلًا بدون كسر.
* توحيد المصطلحات:

  * Course / Chapter / Lesson / Exercise / Quiz / Question / Choice
* توحيد حالات النشر:

  * draft, in_review, published, archived
* فصل “المحتوى” عن “محاولات الطلاب”:

  * Content models منفصلة تمامًا عن Attempt/Progress models

---

 2) قائمة الـModels والعلاقات (موحّدة الأسماء)

سأقسمها إلى مجموعات: **Accounts**, **Curriculum**, **Assessment**, **Progress**, **Editorial/Meta**.

> ملاحظة توحيد أسماء الجداول/الكيانات:
> استخدم دائمًا: **Course, Chapter, Lesson, Exercise, Quiz**
> ولا تخلط بين (Module/Unit/Section) — نلتزم بـChapter فقط.

---

 A) Accounts

 1) User (Django Auth)

* المستخدم الأساسي

 2) UserProfile

* علاقة: **OneToOne مع User**
* حقول نموذجية:

  * display_name
  * role (student / author / reviewer / admin) *أو الاعتماد على Groups*
  * bio (اختياري)
  * preferred_language (اختياري)

---

 B) Curriculum (المحتوى التعليمي)

 3) Course

* مثال: “Linux Mastery”
* علاقات:

  * Course **1 → many** Chapter

حقول نموذجية:

* title, slug, description
* level_range (beginner→pro) (اختياري)
* status (published…)

 4) Chapter

* علاقات:

  * Chapter **belongs to** Course (FK)
  * Chapter **1 → many** Lesson
  * Chapter **1 → many** Exercise
  * Chapter **1 → many** Quiz
* حقول:

  * title, slug
  * order_index (ترتيب الفصل داخل الدورة)
  * summary
  * status

 5) Lesson

* علاقات:

  * Lesson **belongs to** Chapter (FK)
  * Lesson **many-to-many** Lesson (self) كـ prerequisites (اختياري)
  * Lesson **1 → many** LessonResource (اختياري)
* حقول:

  * title, slug
  * order_index
  * content_body (Markdown/HTML)
  * estimated_minutes
  * status

 6) LessonResource (اختياري لكنه مفيد)

* علاقات:

  * Resource **belongs to** Lesson (FK)
* حقول:

  * resource_type (file/link/image)
  * title
  * url أو file_path
  * order_index

---

 C) Assessment (Exercises + Quizzes + Questions)

 7) Exercise

* علاقات:

  * Exercise **belongs to** Chapter (FK)
  * Exercise **optional belongs to** Lesson (FK nullable) ← لو تريد ربط تمرين بدرس محدد
  * Exercise **1 → many** ExerciseTestCase / ExerciseChoice حسب النوع
* حقول:

  * title
  * prompt (نص السؤال/السيناريو)
  * exercise_type: (mcq, short_answer, command_practice, scenario)
  * difficulty: (easy/medium/hard)
  * order_index (داخل الفصل)
  * max_score
  * status

 8) ExerciseChoice (للـMCQ فقط)

* علاقات:

  * Choice **belongs to** Exercise (FK)
* حقول:

  * text
  * is_correct
  * order_index

 9) ExerciseEvaluationRule (للإجابات النصية/الأوامر) — تصميم مرن

* علاقات:

  * Rule **belongs to** Exercise (FK)
* أمثلة حقول:

  * rule_type: (regex_match, contains_keywords, exact_match)
  * rule_value (regex/keywords…)
  * feedback_if_fail
  * score_weight

> هذا يمنع خلط منطق التصحيح داخل Exercise نفسه ويعطيك مرونة.

---

 10) Quiz

* علاقات:

  * Quiz **belongs to** Chapter (FK)
  * Quiz **1 → many** QuizQuestion
* حقول:

  * title
  * order_index
  * time_limit_minutes (اختياري)
  * attempts_allowed (اختياري)
  * passing_score (اختياري)
  * status

 11) QuizQuestion

* علاقات:

  * Question **belongs to** Quiz (FK)
  * Question **1 → many** QuizChoice
* حقول:

  * question_text
  * question_type (mcq, multi_select, true_false, short_answer)
  * points
  * order_index
  * explanation (اختياري)

 12) QuizChoice

* علاقات:

  * Choice **belongs to** QuizQuestion (FK)
* حقول:

  * text
  * is_correct
  * order_index

---

 D) Progress & Attempts (تتبع تقدّم الطالب)

 13) Enrollment

* علاقة تربط الطالب بالدورة
* علاقات:

  * Enrollment **belongs to** User (FK)
  * Enrollment **belongs to** Course (FK)
* حقول:

  * enrolled_at
  * status (active/completed/paused)

 14) LessonProgress

* علاقات:

  * Progress **belongs to** User (FK)
  * Progress **belongs to** Lesson (FK)
* حقول:

  * status (not_started/in_progress/completed)
  * completed_at
  * last_position (اختياري لتتبع القراءة)

> مهم: اجعلها Unique على (user, lesson).

 15) ExerciseAttempt

* علاقات:

  * Attempt **belongs to** User (FK)
  * Attempt **belongs to** Exercise (FK)
* حقول:

  * submitted_answer (text/json حسب النوع)
  * is_correct
  * score
  * feedback (نص)
  * attempted_at

 16) QuizAttempt

* علاقات:

  * Attempt **belongs to** User (FK)
  * Attempt **belongs to** Quiz (FK)
  * Attempt **1 → many** QuizAnswer
* حقول:

  * started_at, submitted_at
  * total_score
  * passed (boolean)

 17) QuizAnswer

* علاقات:

  * Answer **belongs to** QuizAttempt (FK)
  * Answer **belongs to** QuizQuestion (FK)
* حقول:

  * selected_choices (M2M مع QuizChoice) أو تخزينها في JSON
  * text_answer (للإجابة النصية)
  * is_correct
  * score_awarded

---

 E) Editorial / Meta (اختياري لكن “احترافي”)

 18) ContentReviewLog

* لتتبع من نشر/راجع
* علاقات:

  * log **belongs to** User (reviewer/author)
  * log يشير إلى كيان محتوى (Course/Chapter/Lesson/Exercise/Quiz) عبر Generic FK أو تصميم منفصل لكل نوع
* حقول:

  * action (submitted/reviewed/published/archived)
  * notes
  * created_at

 19) Tag (اختياري)

* علاقات:

  * many-to-many مع Lesson/Exercise/Quiz (حسب حاجتك)

---

 خريطة العلاقات (مختصرة وواضحة)

* Course → Chapters
* Chapter → Lessons / Exercises / Quizzes
* Lesson ↔ Lesson (prerequisites)
* Exercise → (Choices أو EvaluationRules)
* Quiz → Questions → Choices
* User → Enrollment → Course
* User → LessonProgress → Lesson
* User → ExerciseAttempt → Exercise
* User → QuizAttempt → Quiz → QuizAnswer → QuizQuestion

---

 توحيد الأسماء لمنع أي اختلاط (Naming Standard)

اعتمد هذه الأسماء حرفيًا في كل المشروع:

**Entities**

* Course, Chapter, Lesson, LessonResource
* Exercise, ExerciseChoice, ExerciseEvaluationRule
* Quiz, QuizQuestion, QuizChoice
* Enrollment, LessonProgress, ExerciseAttempt, QuizAttempt, QuizAnswer
* UserProfile, ContentReviewLog

**Statuses**

* ContentStatus: draft, in_review, published, archived
* ProgressStatus: not_started, in_progress, completed

**Ordering**

* استخدم دائمًا: `order_index` للترتيب داخل الفصل/الاختبار/الخ…
