# Copy deck
Owner: content-designer. Date: 2026-12-04. TRIAL 2, Nile Express ERP, SIMULATED client. Round 1, fix round 1.
Languages: English (en) and Arabic (ar), one screen set with a language switch (D-50). Every row carries both languages.
Review: every Arabic cell is `provisional` (no native speaker has reviewed it, R-073). English is reviewed by the content designer only.
Table columns: `key | text | ar | review | notes`. `text` is English. `ar` is Arabic. Variables in braces are filled in by the UI and are never translated. Unknown facts are variables listed in OPEN (see the end of this file).

## Tone: calm, fast, trustworthy
Derived from the brief feel words (calm, fast, trustworthy, D-12).
- Calm. we say: "Not saved. Nothing was lost. Try again." / we never say: "ERROR! Save failed!!"
- Fast. we say: "Register next parcel" / we never say: "Click here to proceed to the next step of the registration process"
- Trustworthy. we say: "Both statements are recorded. No one is named as responsible." / we never say: "You must have lost it" or "Don't worry, everything is fine" (no promise we cannot check)

Rules used in this deck: buttons are verbs (max 28 characters in English); errors say what happened, what to do next, and stay under 20 words; no blame; counts use the form "Label: {n}" so no plural rule is needed (D-80); Arabic is written for readers, not word for word (Modern Standard Arabic, A-75).

## Glossary
| term | meaning | never call it |
|---|---|---|
| parcel (ar: طرد) | one item that travels through the network | package, shipment, item |
| courier (ar: مندوب التوصيل) | person who delivers to doors | driver, rider |
| cash on delivery (ar: الدفع عند الاستلام) | money the courier collects at the door; "COD" only on the printed label | COD in running text |
| hub (ar: المركز الرئيسي) | central depot that sends parcels to offices | warehouse, center |
| office (ar: المكتب) | one delivery office | branch, store |
| hand-in (ar: المبلغ المسلَّم) | cash a courier gives the manager | deposit, payment |
| outcome (ar: نتيجة التسليم) | what happened at the door: delivered, absent, refused, wrong address, other | result, status (status means the tracking word) |
| handover (ar: الاستلام من المكتب) | courier confirms they received the parcels from the office | pickup |
| reconciliation (ar: تسوية النقد) | matching the cash collected with the cash handed in | audit, settlement |
| cash on delivery value held (ar: قيمة الدفع عند الاستلام بالحيازة) | cash on delivery amounts of all parcels a courier holds now, whatever the outcome | expected, due, to collect |
| cash due (ar: المبلغ المستحق) | amounts of the parcels recorded as delivered | expected total, value held |
| cash collected (ar: المبلغ المحصَّل) | what the courier recorded as collected on those deliveries | expected, handed in |
| doorstep difference (ar: فرق عند الباب) | collected minus due for one parcel, with the courier's reason | difference alone, net difference |
| handed in (ar: المبلغ المسلَّم) | what the manager enters as received from the courier | collected, paid |
| hand-in difference (ar: فرق المبلغ المسلَّم) | handed in minus cash collected, with the manager's reason | difference alone, net difference |
| expected amount (ar: المتوقع) | the cash amount of one parcel only | any courier or office total |
| hub shortfall (ar: نقص شحنة المركز الرئيسي) | parcels the hub says it sent that the office did not receive | loss, theft |
| text message (ar: رسالة نصية) | the message sent to the recipient or sender | SMS (never in Arabic rows) |
| sign in, sign out (ar: تسجيل الدخول، تسجيل الخروج) | start and end of a session | log in, log out |
| not sent (ar: لم يُرسل) | an outcome saved on the phone but not yet received by the system | pending, failed |

## Strings

### Shared on every screen (common, language, session)
| key | text | ar | review | notes |
|---|---|---|---|---|
| common.skip | Skip to main content | انتقل إلى المحتوى الرئيسي | provisional | skip link, first focus stop on every screen |
| common.required.legend | Fields marked * are required. | الحقول المعلَّمة بعلامة * مطلوبة. | provisional | legend at the top of every form |
| common.required.legendSr | Fields marked with an asterisk are required. | الحقول التي تحمل علامة النجمة مطلوبة. | provisional | screen-reader text for the legend |
| common.required.sr | required | مطلوب | provisional | read after the label of a required field |
| common.optional | optional | اختياري | provisional | after the label of an optional field |
| common.offline.strip | No connection. What you typed is kept. | لا يوجد اتصال. ما كتبته محفوظ. | provisional | offline strip, office screens, role="status" |
| common.offline.stripCourier | No connection. You can keep working. | لا يوجد اتصال. يمكنك متابعة العمل. | provisional | offline strip on courier screens |
| common.offline.back | Connection is back. | عاد الاتصال. | provisional | announced when the strip goes away |
| common.offline.needsConnection | Needs a connection | يحتاج إلى اتصال | provisional | short mark on actions that cannot run offline, max 24 chars |
| common.loading | Loading... | جارٍ التحميل... | provisional | |
| common.saving | Saving... | جارٍ الحفظ... | provisional | primary action while saving, button stays disabled |
| common.retry | Try again | أعد المحاولة | provisional | button, max 20 chars |
| common.cancel | Cancel | إلغاء | provisional | |
| common.back | Back | رجوع | provisional | arrow mirrors in Arabic |
| common.close | Close | إغلاق | provisional | |
| common.yes | Yes | نعم | provisional | |
| common.no | No | لا | provisional | |
| common.signout | Sign out | تسجيل الخروج | provisional | office header and courier top bar |
| common.header.office | Office {office} | المكتب {office} | provisional | {office} is the office number |
| common.header.user | Signed in as {user} | تم تسجيل الدخول باسم {user} | provisional | {user} is a person name |
| common.nav.main | Main navigation | التنقل الرئيسي | provisional | landmark name |
| common.error.saveFailed | Not saved. Nothing was lost. Try again. | لم يتم الحفظ. لم يضع شيء. أعد المحاولة. | provisional | default save failure, used where a screen has no own key (see state map) |
| common.error.loadFailed | This could not load. Try again. | تعذّر التحميل. أعد المحاولة. | provisional | default load failure |
| common.error.noConnection | No connection. Nothing was changed. Try again when it is back. | لا يوجد اتصال. لم يتغير شيء. أعد المحاولة عند عودته. | provisional | default offline error for actions that need the network |
| common.alert.error | Error | خطأ | provisional | hidden prefix read by screen readers, so meaning never relies on colour (R-076) |
| common.alert.warning | Warning | تنبيه | provisional | hidden prefix |
| common.alert.success | Done | تم | provisional | hidden prefix |
| common.alert.info | Note | ملاحظة | provisional | hidden prefix |
| common.dialog.closeSheet | Close this panel | أغلق هذه اللوحة | provisional | aria-label of the close control on sheets and dialogs |
| common.status.prefix | Status: | الحالة: | provisional | read before any status word |
| common.reviewBar | Arabic text is provisional: no native speaker has reviewed it yet. | النص العربي مؤقت: لم يراجعه متحدث أصلي بعد. | provisional | mockup review bar (R-073); show the text of the active language |
| common.amount | {amount} {currency} | {amount} {currency} | provisional | money format, amount with two decimals, isolated run (R-071) |
| common.pageTitle | {heading} - Nile Express | {heading} - Nile Express | provisional | document title; {heading} is the translated level-1 heading of the visible state, no screen id; product name stays Latin (A11Y-12) |
| common.zone | Zone {n} | المنطقة {n} | provisional | zone names are placeholders (A-09) |
| lang.toggle | العربية | English | provisional | button shows the OTHER language in its own script (A-81); the Arabic row is the English language name by design, a language name and not stray English |
| lang.toggle.aria | Switch to Arabic | التبديل إلى الإنجليزية | provisional | visually hidden text placed AFTER the visible lang.toggle word, inside the button; never an aria-label (A11Y-14, 2.5.3). Each cell is the text for the screen language it appears in |
| lang.announce | Language: English | اللغة: العربية | provisional | put into one persistent visually hidden role="status" region after switching; each cell is the text for the language just chosen (A11Y-14) |
| lang.note | You can change the language at any time. What you typed stays. | يمكنك تغيير اللغة في أي وقت. ما كتبته يبقى كما هو. | provisional | S-01 line under the form |
| session.dialog.label | Session warning | تنبيه الجلسة | provisional | dialog accessible name, office screens only |
| session.warn.title | Still there? | هل ما زلت معنا؟ | provisional | S-02 |
| session.warn.body | You will be signed out in {seconds} seconds of no activity. Unsaved entries will be lost. | الثواني المتبقية قبل تسجيل خروجك: {seconds}. الإدخالات غير المحفوظة ستضيع. | provisional | {seconds} counts down, announce every 10 seconds, not every second; warning at 60 s default Q-16 |
| session.warn.stay | Stay signed in | ابقَ مسجّلًا | provisional | primary |
| session.warn.signout | Sign out now | سجّل الخروج الآن | provisional | secondary |
| session.warn.draftLost | Could not extend the session. You will be signed out at {time}. Unsaved entries will be lost. | تعذّر تمديد الجلسة. سيتم تسجيل خروجك في {time}. الإدخالات غير المحفوظة ستضيع. | provisional | error state of S-02 |

### S-01 Sign-in
| key | text | ar | review | notes |
|---|---|---|---|---|
| signin.brand | Nile Express | Nile Express | provisional | product name, stays Latin in Arabic |
| signin.title | Sign in | تسجيل الدخول | provisional | max 30 chars |
| signin.username | Username | اسم المستخدم | provisional | |
| signin.password | Password | كلمة المرور | provisional | |
| signin.submit | Sign in | تسجيل الدخول | provisional | primary |
| signin.submitting | Signing in... | جارٍ تسجيل الدخول... | provisional | loading state |
| signin.error.wrong | Username or password is not right. Check both and try again. | اسم المستخدم أو كلمة المرور غير صحيحة. راجعهما وأعد المحاولة. | provisional | does not say which one is wrong (security) |
| signin.error.locked | Too many wrong tries. Wait time: {minutes} min. Then sign in again. | محاولات خاطئة كثيرة. مدة الانتظار: {minutes} دقيقة. ثم سجّل الدخول من جديد. | provisional | {minutes} Q-67 |
| signin.error.needsConnection | Signing in needs a connection. Connect to the internet and try again. | تسجيل الدخول يحتاج إلى اتصال. اتصل بالإنترنت وأعد المحاولة. | provisional | first courier sign-in without connection, and office offline |
| signin.info.signedOut | You are signed out. Nothing stays on this screen. | تم تسجيل خروجك. لا تبقى أي بيانات على هذه الشاشة. | provisional | success state after Sign out |
| signin.info.sessionEnded | Your session ended, so we signed you out. Sign in to continue. | انتهت جلستك فتم تسجيل خروجك. سجّل الدخول للمتابعة. | provisional | |
| signin.info.courierKeep | Sign in again. Outcomes not yet sent are kept on this phone. | سجّل الدخول من جديد. النتائج التي لم تُرسل بعد محفوظة على هذا الهاتف. | provisional | courier variant; Q-28 for revoked phones |

### S-03 Not available for your role
| key | text | ar | review | notes |
|---|---|---|---|---|
| denied.title | This is not available for your role | هذه الصفحة غير متاحة لدورك | provisional | |
| denied.body.assign | Assigning parcels is for the office manager. Ask your manager. | إسناد الطرود من مهام مدير المكتب. اطلب ذلك من مديرك. | provisional | names the role needed |
| denied.body.close | Closing the day is for the office manager. | إغلاق اليوم من مهام مدير المكتب. | provisional | |
| denied.body.cash | Cash reconciliation is for the office manager. | تسوية النقد من مهام مدير المكتب. | provisional | |
| denied.body.register | Registering parcels is for clerks and managers. Couriers use their parcel list. | تسجيل الطرود من مهام الموظفين والمديرين. يستخدم المناديب قائمة طرودهم. | provisional | |
| denied.body.generic | Role needed for this page: {role}. Your home page shows what you can do. | الدور المطلوب لهذه الصفحة: {role}. صفحتك الرئيسية تعرض ما يمكنك فعله. | provisional | {role} is one of the role.* keys |
| denied.body.edit | This parcel is already assigned. Only the office manager can edit it. Ask your manager. | هذا الطرد مُسند بالفعل. تعديله من مهام مدير المكتب فقط. اطلب ذلك من مديرك. | provisional | clerk after first assignment (D-61) |
| denied.body.decide | Deciding the next step for a returned parcel is for the office manager. Ask your manager. | تحديد الخطوة التالية للطرد المرتجع من مهام مدير المكتب. اطلب ذلك من مديرك. | provisional | R-092 |
| denied.body.found | Recording a found parcel is for clerks and the office manager. Ask one of them. | تسجيل العثور على طرد من مهام الموظفين ومدير المكتب. اطلب ذلك من أحدهم. | provisional | R-091 |
| denied.body.shortfall | Hub shortfall records are for clerks and the office manager. Ask one of them. | سجلات نقص شحنات المركز الرئيسي مخصصة للموظفين ومدير المكتب. اطلب ذلك من أحدهم. | provisional | R-090 |
| denied.body.lookup | Parcel details are for clerks and the office manager. Your parcel list shows your own parcels. | تفاصيل الطرود مخصصة للموظفين ومدير المكتب. قائمة طرودك تعرض طرودك أنت. | provisional | S-09 refused lookup (courier) |
| role.clerk | clerk | موظف | provisional | value of {role} |
| role.manager | office manager | مدير المكتب | provisional | value of {role} |
| role.courier | courier | مندوب التوصيل | provisional | value of {role} |
| role.clerkOrManager | clerk or office manager | موظف أو مدير المكتب | provisional | value of {role} |
| denied.home | Go to my home | اذهب إلى صفحتي الرئيسية | provisional | primary |

### S-04 Unsupported browser or device
| key | text | ar | review | notes |
|---|---|---|---|---|
| browser.title | This browser is not supported | هذا المتصفح غير مدعوم | provisional | |
| browser.body | You are using {browser}. Nile Express may not work correctly in it. | أنت تستخدم {browser}. قد لا يعمل Nile Express فيه بشكل صحيح. | provisional | {browser} is a browser name (product name) |
| browser.supported | Supported: the current and previous versions of Chrome, Edge and Firefox on a computer. On a phone: the default browser or Chrome. | المدعوم: الإصدار الحالي والسابق من Chrome وEdge وFirefox على الحاسوب. وعلى الهاتف: المتصفح الافتراضي أو Chrome. | provisional | default Q-18 |
| browser.next | Open this page in a supported browser. | افتح هذه الصفحة في متصفح مدعوم. | provisional | no button on this screen by design |

### S-05 Clerk home
| key | text | ar | review | notes |
|---|---|---|---|---|
| clerkHome.title | Home | الرئيسية | provisional | |
| clerkHome.register | Register a parcel | سجّل طردًا | provisional | primary |
| clerkHome.hub | Receive a hub batch | استلم شحنة من المركز الرئيسي | provisional | "batch" shown in Arabic as شحنة (a delivery load) |
| clerkHome.hub.inProgress | Hub batch in progress: {n} of {m} received | شحنة المركز الرئيسي قيد الاستلام: {n} من {m} | provisional | replaces the count line when a batch is open |
| clerkHome.shortfalls | Open hub shortfalls: {n} | نواقص شحنات المركز الرئيسي المفتوحة: {n} | provisional | opens the S-12 shortfall list |
| clerkHome.returns | Confirm returns (waiting: {n}) | أكّد المرتجعات (بانتظار التأكيد: {n}) | provisional | |
| clerkHome.labelsNotPrinted | Labels not printed (waiting: {n}) | الملصقات غير المطبوعة (عددها: {n}) | provisional | opens S-10 filtered |
| clerkHome.firstTime.title | Start with your first parcel | ابدأ بأول طرد لك | provisional | empty state |
| clerkHome.firstTime.body | There are no parcels yet. Choose Register a parcel to add the first one. | لا توجد طرود بعد. اختر "سجّل طردًا" لإضافة أول طرد. | provisional | the quoted words must equal clerkHome.register in the same language |
| clerkHome.loadingCounts | Loading counts... | جارٍ تحميل الأعداد... | provisional | buttons already work |
| clerkHome.error.counts | Counts could not load. The buttons still work. | تعذّر تحميل الأعداد. الأزرار ما زالت تعمل. | provisional | error state |
| clerkHome.offline | No connection. Registering needs a connection. | لا يوجد اتصال. تسجيل الطرود يحتاج إلى اتصال. | provisional | offline state |
| lookup.label | Find a parcel | ابحث عن طرد | provisional | visible or screen-reader label of the header field |
| lookup.placeholder | Parcel ID or phone number | رقم الطرد أو رقم الهاتف | provisional | max 30 chars |
| lookup.submit | Search | بحث | provisional | |

### S-06 Register parcel
| key | text | ar | review | notes |
|---|---|---|---|---|
| reg.title.walkin | Register a walk-in parcel | تسجيل طرد من زائر | provisional | |
| reg.title.hub | Hub batch, parcel {n} of {m} | شحنة المركز الرئيسي، الطرد {n} من {m} | provisional | counter mirrors in Arabic |
| reg.title.edit | Edit parcel {id} | تعديل الطرد {id} | provisional | edit mode title; ID is read only |
| reg.sender.suggestions | Earlier sender names at this office | أسماء مرسلين سابقين في هذا المكتب | provisional | accessible name of the suggestion list; no match shows no list |
| reg.edit.labelWillReprint | This changes the label. The parcel is marked not printed until you print it again. | هذا التغيير يمس الملصق. يُعلَّم الطرد بأن ملصقه غير مطبوع حتى تطبعه من جديد. | provisional | notice, only when a label field changed |
| reg.edit.save | Save changes | احفظ التغييرات | provisional | primary in edit mode |
| reg.edit.cancel | Cancel | إلغاء | provisional | secondary in edit mode |
| reg.error.editLocked | Not saved. This parcel was assigned meanwhile. Ask the office manager to edit it. | لم يتم الحفظ. أُسند هذا الطرد أثناء التعديل. اطلب من مدير المكتب تعديله. | provisional | clerk, parcel assigned meanwhile |
| reg.error.editLocked.closed | Not saved. This parcel is delivered or returned to sender, so nobody can edit it. | لم يتم الحفظ. سُلِّم هذا الطرد أو أُعيد إلى المرسل، فلا يمكن لأحد تعديله. | provisional | delivered or returned meanwhile |
| reg.error.editLocked.changed | Not saved. Someone else changed this parcel. Open it again and check before editing. | لم يتم الحفظ. غيّر شخص آخر هذا الطرد. افتحه من جديد وراجعه قبل التعديل. | provisional | any other change meanwhile |
| reg.late.context | Late parcel for hub batch {batch}. Missing: {n} | طرد متأخر من شحنة المركز الرئيسي {batch}. المفقود من العدد: {n} | provisional | line under the title; {batch} is the batch date and time |
| reg.late.back | Back to shortfall record | العودة إلى سجل النقص | provisional | secondary |
| reg.error.shortfallClosed | Not saved. This shortfall record is already closed. Go back to the record. | لم يتم الحفظ. سجل النقص هذا مغلق بالفعل. ارجع إلى السجل. | provisional | |
| reg.origin.label | Where is it from? | من أين وصل الطرد؟ | provisional | |
| reg.origin.walkin | Walk-in | زائر | provisional | button, none selected at first |
| reg.origin.hub | Hub | المركز الرئيسي | provisional | button |
| reg.field.sender | Sender name | اسم المرسل | provisional | |
| reg.field.name | Recipient name | اسم المستلم | provisional | |
| reg.field.phone | Recipient phone | هاتف المستلم | provisional | |
| reg.field.address | Delivery address | عنوان التسليم | provisional | |
| reg.field.zone | Zone | المنطقة | provisional | three buttons use common.zone |
| reg.field.weight | Weight (kg) | الوزن (كجم) | provisional | |
| reg.field.cod | Cash on delivery | الدفع عند الاستلام | provisional | |
| reg.cod.yes | Yes | نعم | provisional | |
| reg.cod.no | No | لا | provisional | |
| reg.cod.amount | Amount to collect ({currency}) | المبلغ المطلوب تحصيله ({currency}) | provisional | {currency} Q-65 |
| reg.price.line | Price: {amount} {currency} | السعر: {amount} {currency} | provisional | read only, amount from the placeholder price table (Q-10) |
| reg.price.pending | The price shows after you choose a zone and enter the weight. | يظهر السعر بعد اختيار المنطقة وإدخال الوزن. | provisional | |
| reg.save.print | Save and print label | احفظ واطبع الملصق | provisional | primary, walk-in |
| reg.save.next | Save and register next | احفظ وسجّل التالي | provisional | primary, hub mode |
| reg.backToBatch | Back to batch | العودة إلى الشحنة | provisional | |
| reg.clear | Clear form | امسح النموذج | provisional | |
| reg.draftKept | Draft kept: {n} fields filled. | تم الاحتفاظ بالمسودة: عدد الحقول المعبأة {n}. | provisional | after lookup |
| reg.error.originMissing | Choose where the parcel is from. | اختر مصدر الطرد. | provisional | |
| reg.error.missing | Missing: {fields}. Fill them in to save. | ناقص: {fields}. عبّئها لتتمكن من الحفظ. | provisional | {fields} are field labels of the active language |
| reg.error.phone | Enter a valid phone number, for example {phoneExample}. | أدخل رقم هاتف صحيحًا، مثل {phoneExample}. | provisional | {phoneExample} Q-65 |
| reg.error.codAmount | Enter an amount above zero, or choose No. | أدخل مبلغًا أكبر من صفر، أو اختر "لا". | provisional | quoted word equals reg.cod.no |
| reg.error.saveFailed | Not saved. Nothing was lost. Try again. | لم يتم الحفظ. لم يضع شيء. أعد المحاولة. | provisional | |
| reg.error.noConnection | No connection. What you typed is kept. Press Try again when it is back. | لا يوجد اتصال. ما كتبته محفوظ. اضغط "أعد المحاولة" عند عودته. | provisional | quoted word equals common.retry; button Retry offered |
| reg.hub.moreThanSent | This is parcel {n}, but the hub said it sent {m}. Check the count. | هذا هو الطرد {n}، لكن المركز الرئيسي ذكر أنه أرسل {m}. راجع العدد. | provisional | warning, does not block |

### S-07 Parcel registered and label
| key | text | ar | review | notes |
|---|---|---|---|---|
| done.title | Parcel registered | تم تسجيل الطرد | provisional | |
| done.id | Parcel ID {id} | رقم الطرد {id} | provisional | largest text, isolated run |
| done.summary | {name}, {zone} | {name}، {zone} | provisional | recipient and zone |
| done.holder | Held by: Office {office} | بحوزة: المكتب {office} | provisional | |
| done.labelSent | Label sent to printer | أُرسل الملصق إلى الطابعة | provisional | default state |
| done.labelPrinting | Printing the label... | جارٍ طباعة الملصق... | provisional | loading state |
| done.labelPrinted | Label printed | تمت طباعة الملصق | provisional | success state |
| done.labelNotPrinted.title | Label not printed | لم تتم طباعة الملصق | provisional | error state |
| done.labelNotPrinted.body | The parcel is saved. Print the label again when the printer is ready. | الطرد محفوظ. اطبع الملصق مرة أخرى عندما تكون الطابعة جاهزة. | provisional | |
| done.backToShortfall | Back to shortfall record | العودة إلى سجل النقص | provisional | primary for a late hub parcel |
| done.printAgain | Print label again | اطبع الملصق مرة أخرى | provisional | |
| done.next | Register next parcel | سجّل الطرد التالي | provisional | primary |
| done.open | Open parcel | افتح الطرد | provisional | |

### S-08 Printed label (print layout, both languages print together, English line above Arabic line)
| key | text | ar | review | notes |
|---|---|---|---|---|
| label.field.recipient | Recipient | المستلم | provisional | small field name |
| label.field.address | Address | العنوان | provisional | |
| label.field.zone | Zone | المنطقة | provisional | |
| label.field.office | Destination office | مكتب الوجهة | provisional | |
| label.cod | COD {amount} {currency} | الدفع عند الاستلام: {amount} {currency} | provisional | "COD" appears only here, to fit the label |
| label.noCash | No cash to collect | لا يوجد مبلغ للتحصيل | provisional | |
| label.id | Parcel ID | رقم الطرد | provisional | |

### S-09 Parcel detail
| key | text | ar | review | notes |
|---|---|---|---|---|
| parcel.title | Parcel {id} | الطرد {id} | provisional | |
| parcel.status.registered | Registered | تم التسجيل | provisional | R-053 vocabulary, one word each |
| parcel.status.receivedAtOffice | Received at office | وصل إلى المكتب | provisional | |
| parcel.status.assigned | Assigned | تم الإسناد | provisional | |
| parcel.status.assignedNotConfirmed | Assigned, not confirmed | تم الإسناد ولم يُؤكَّد | provisional | |
| parcel.status.delivered | Delivered | تم التسليم | provisional | |
| parcel.status.absent | Recipient absent | المستلم غائب | provisional | |
| parcel.status.refused | Refused | رُفض الاستلام | provisional | |
| parcel.status.wrongAddress | Wrong address | العنوان خاطئ | provisional | |
| parcel.status.returnedToOffice | Returned to office | أُعيد إلى المكتب | provisional | |
| parcel.status.toReturnToSender | To be returned to sender | بانتظار الإعادة إلى المرسل | provisional | R-053, held by the office |
| parcel.status.returnedToSender | Returned to sender | أُعيد إلى المرسل | provisional | R-053, final |
| parcel.status.missing | Reported missing | أُبلغ عن فقدانه | provisional | |
| parcel.status.other | Other | أخرى | provisional | courier outcome Other, Q-40 |
| parcel.holder | Held by | بحوزة | provisional | label |
| parcel.holder.hub | Hub | المركز الرئيسي | provisional | value |
| parcel.holder.office | Office {office} | المكتب {office} | provisional | value |
| parcel.holder.courier | {courier} | {courier} | provisional | value, courier name |
| parcel.holder.delivered | Delivered, no holder | تم التسليم، لا يوجد حامل | provisional | value |
| parcel.holder.returned | Sender (returned) | المرسل (أُعيد إليه) | provisional | holder value after handover to sender |
| parcel.recordFound | Record found | سجّل العثور عليه | provisional | primary while reported missing |
| parcel.decide.newAttempt | Start new delivery attempt | ابدأ محاولة تسليم جديدة | provisional | manager; primary while awaiting decision |
| parcel.decide.returnToSender | Return to sender | أعد إلى المرسل | provisional | manager secondary |
| parcel.decide.awaiting | Awaiting the manager's decision. | بانتظار قرار المدير. | provisional | shown to a clerk instead of decision controls |
| parcel.handover.record | Record handover to sender | سجّل التسليم للمرسل | provisional | primary while to be returned |
| parcel.handover.question | Was parcel {id} handed to the sender? This is recorded with your name and the time. | هل سُلِّم الطرد {id} إلى المرسل؟ يُسجَّل ذلك باسمك مع الوقت. | provisional | inline confirm text; pair with common.cancel |
| parcel.handover.confirm | Confirm handover to sender | أكّد التسليم للمرسل | provisional | inline confirm button |
| parcel.edit | Edit details | عدّل البيانات | provisional | secondary |
| parcel.history.confirmed | Receipt confirmed by {courier} at {time} | أكّد {courier} الاستلام في {time} | provisional | history line |
| parcel.history.notReceived | Reported not received by {courier} at {time} | أبلغ {courier} بعدم الاستلام في {time} | provisional | history line, holder unchanged (Q-61) |
| parcel.history.doorstep | At the door: cash due {due} {currency}, cash collected {collected} {currency}, {difference}. Courier reason: {reason}. {courier}, {time} | عند الباب: المبلغ المستحق {due} {currency}، المبلغ المحصَّل {collected} {currency}، {difference}. سبب المندوب: {reason}. {courier}، {time} | provisional | manager only (Q-62); {difference} is cash.short or cash.over; {reason} includes the typed note |
| parcel.history.edit | {field}: changed from {old} to {new}, {user}, {time} | {field}: تغيّر من {old} إلى {new}، {user}، {time} | provisional | {field} is a field label |
| parcel.history.attempt | Delivery attempt {n} | محاولة التسليم رقم {n} | provisional | groups history by attempt |
| parcel.history.decision.newAttempt | New delivery attempt decided by {user} at {time} | قرر {user} محاولة تسليم جديدة في {time} | provisional | R-092 history line |
| parcel.history.decision.returnToSender | Return to sender decided by {user} at {time} | قرر {user} الإعادة إلى المرسل في {time} | provisional | R-092 history line |
| parcel.history.handover | Handover to sender recorded by {user} at {time} | سجّل {user} التسليم للمرسل في {time} | provisional | R-092 history line |
| parcel.history.found | Found. Recorded by {user} at {time}. Held by: {holder}. Note: {note} | عُثر عليه. سجّل ذلك {user} في {time}. بحوزة: {holder}. ملاحظة: {note} | provisional | the original report stays above |
| parcel.history.inError | Reported in error. Recorded by {user} at {time}. Held by: {holder}. Note: {note} | بلاغ بالخطأ. سجّل ذلك {user} في {time}. بحوزة: {holder}. ملاحظة: {note} | provisional | the original report stays above |
| parcel.saved | Saved. Status: {status}. Held by: {holder}. | تم الحفظ. الحالة: {status}. بحوزة: {holder}. | provisional | after a decision, handover or found entry |
| parcel.saved.edit | Changes saved. Old and new values are in the history. | تم حفظ التغييرات. القيم القديمة والجديدة في السجل. | provisional | after editing |
| parcel.error.save | Not saved. Nothing changed. Try again. | لم يتم الحفظ. لم يتغير شيء. أعد المحاولة. | provisional | decision or handover failed, also offline |
| parcel.backToList | Back to list | العودة إلى القائمة | provisional | when opened from a filtered list |
| parcel.office | Office | المكتب | provisional | label |
| parcel.updated | Last update: {time} | آخر تحديث: {time} | provisional | |
| parcel.field.sender | Sender | المرسل | provisional | |
| parcel.field.name | Recipient | المستلم | provisional | |
| parcel.field.address | Address | العنوان | provisional | |
| parcel.field.zone | Zone | المنطقة | provisional | |
| parcel.field.weight | Weight | الوزن | provisional | value shows "{kg} كجم" via parcel.weight |
| parcel.weight | {kg} kg | {kg} كجم | provisional | |
| parcel.field.cod | Cash on delivery | الدفع عند الاستلام | provisional | |
| parcel.cod.none | No cash to collect | لا يوجد مبلغ للتحصيل | provisional | |
| parcel.phone | Recipient phone | هاتف المستلم | provisional | |
| parcel.phone.hidden | Phone is hidden for your role. | رقم الهاتف مخفي لدورك. | provisional | R-057 |
| parcel.origin.label | Origin | المصدر | provisional | |
| parcel.origin.walkin | Walk-in | زائر | provisional | |
| parcel.origin.hub | Hub | المركز الرئيسي | provisional | |
| parcel.history.title | History | السجل | provisional | |
| parcel.history.row | {from} to {to}, {user}, {time} | من {from} إلى {to}، {user}، {time} | provisional | custody change line |
| parcel.history.offlineMark | Recorded offline, entered at {time} | سُجّل دون اتصال، أُدخل في {time} | provisional | |
| parcel.history.correction | Correction | تصحيح | provisional | corrections are new lines, R-051 |
| parcel.sms.title | Text messages | الرسائل النصية | provisional | |
| parcel.sms.queued | Waiting to send | بانتظار الإرسال | provisional | |
| parcel.sms.sent | Sent at {time} | أُرسلت في {time} | provisional | |
| parcel.sms.failed | Notification failed | فشل الإشعار | provisional | visible mark with words, R-056 |
| parcel.labelNotPrinted | Label not printed | لم تتم طباعة الملصق | provisional | |
| parcel.labelPrinted | Label printed | تمت طباعة الملصق | provisional | |
| parcel.printAgain | Print label again | اطبع الملصق مرة أخرى | provisional | primary only when label not printed |
| parcel.reportMissing | Report missing | بلّغ عن الفقدان | provisional | quiet secondary |
| parcel.confirmReturn | Confirm return | أكّد الإرجاع | provisional | |
| parcel.otherOffice | This parcel is at another office. You can see only its status. | هذا الطرد في مكتب آخر. يمكنك رؤية حالته فقط. | provisional | default Q-26 |
| parcel.loading | Loading status... | جارٍ تحميل الحالة... | provisional | |
| parcel.error.noConnection | No connection. The ID is kept. Try again. | لا يوجد اتصال. رقم الطرد محفوظ. أعد المحاولة. | provisional | error and offline state |
| parcel.backToReg | Back to registration | العودة إلى التسجيل | provisional | |

### S-10 Lookup results
| key | text | ar | review | notes |
|---|---|---|---|---|
| results.title | Search results | نتائج البحث | provisional | |
| results.count | Matches: {n} | عدد النتائج: {n} | provisional | heading line |
| results.row.id | Parcel {id} | الطرد {id} | provisional | |
| results.row.name | {name} | {name} | provisional | recipient name |
| results.row.date | {date} | {date} | provisional | date in YYYY-MM-DD |
| results.row.status | {status} | {status} | provisional | a parcel.status.* word |
| results.loading | Searching... | جارٍ البحث... | provisional | |
| results.empty.title | Nothing found | لم يتم العثور على شيء | provisional | |
| results.empty.body | No parcel matches "{value}". | لا يوجد طرد يطابق "{value}". | provisional | {value} is what the user typed |
| results.empty.check | Check the ID or phone number for typing mistakes. You can also search by recipient or sender name. | تأكد من رقم الطرد أو الهاتف. يمكنك أيضًا البحث باسم المستلم أو المرسل. | provisional | |
| results.empty.otherOffice | That ID belongs to another office. You can see only its status. | هذا الرقم يخص مكتبًا آخر. يمكنك رؤية حالته فقط. | provisional | default Q-26 |
| results.error.noConnection | No connection, so we could not search. This is not "nothing found". Your search is kept. | لا يوجد اتصال، لذا تعذّر البحث. هذا لا يعني عدم وجود الطرد. بحثك محفوظ. | provisional | |
| results.retry | Try again | أعد المحاولة | provisional | |
| results.filter.labelNotPrinted | Labels not printed | الملصقات غير المطبوعة | provisional | heading when filtered |
| results.filter.missing | Reported missing | أُبلغ عن فقدانها | provisional | |
| results.filter.notMoved | Not moved | لم تتحرك | provisional | |
| results.filter.awaitingDecision | Returned, awaiting decision | مرتجعة بانتظار القرار | provisional | heading when filtered, from any day |
| results.filter.empty | No parcels in the list "{filter}". Search by ID or phone number above. | لا توجد طرود في قائمة "{filter}". ابحث برقم الطرد أو الهاتف في الأعلى. | provisional | {filter} is a results.filter.* heading |
| results.row.outcome | Earlier outcome: {outcome} | النتيجة السابقة: {outcome} | provisional | awaiting decision rows |
| results.row.returnedOn | Returned on {date} | تاريخ الإرجاع: {date} | provisional | awaiting decision rows |

### S-11 Report parcel missing
| key | text | ar | review | notes |
|---|---|---|---|---|
| missing.title | Report parcel {id} missing | الإبلاغ عن فقدان الطرد {id} | provisional | |
| missing.holder | Current holder: {holder} | الحامل الحالي: {holder} | provisional | |
| missing.handedOver | Who last handed it over, and when | من سلّمه آخر مرة، ومتى | provisional | text area label |
| missing.notReceived | Who did not receive it | من لم يستلمه | provisional | text area label |
| missing.neutralNote | Both statements are recorded. No one is named as responsible. | يتم تسجيل الإفادتين. ولا يُسمّى أي شخص مسؤولًا. | provisional | default Q-90 |
| missing.submit | Report missing | بلّغ عن الفقدان | provisional | primary |
| missing.cancel | Cancel | إلغاء | provisional | |
| missing.saving | Saving the report... | جارٍ حفظ البلاغ... | provisional | |
| missing.error.statement | Fill in both statements to continue. | عبّئ الإفادتين للمتابعة. | provisional | |
| missing.error.save | Not saved. Nothing was lost. Try again. | لم يتم الحفظ. لم يضع شيء. أعد المحاولة. | provisional | |
| missing.offline | No connection. Reporting needs a connection. Your statements are kept. | لا يوجد اتصال. الإبلاغ يحتاج إلى اتصال. إفاداتك محفوظة. | provisional | |

### S-11 Record a missing parcel as found
| key | text | ar | review | notes |
|---|---|---|---|---|
| found.title | Record parcel {id} as found | تسجيل العثور على الطرد {id} | provisional | |
| found.original | Original report | البلاغ الأصلي | provisional | heading over the read-only report and both statements |
| found.kind.label | What happened? | ماذا حدث؟ | provisional | choice group label, required |
| found.kind.found | Found | عُثر عليه | provisional | choice |
| found.kind.inError | Reported in error | أُبلغ عنه بالخطأ | provisional | choice |
| found.holder.label | Who holds it now? | من يحوزه الآن؟ | provisional | choice group label, required |
| found.holder.office | This office | هذا المكتب | provisional | choice |
| found.holder.courier | A courier | أحد المناديب | provisional | choice |
| found.courier.pick | Choose the courier | اختر المندوب | provisional | couriers of this office only |
| found.note | Note | ملاحظة | provisional | text area label, required |
| found.keepsReport | The original report stays in the history. | يبقى البلاغ الأصلي في السجل. | provisional | |
| found.save | Save | احفظ | provisional | primary |
| found.error.kind | Choose Found or Reported in error. | اختر "عُثر عليه" أو "أُبلغ عنه بالخطأ". | provisional | quoted words equal the choices |
| found.error.holder | Choose who holds the parcel now. For a courier, pick a name. | اختر من يحوز الطرد الآن. إذا كان مندوبًا فاختر اسمه. | provisional | covers holder and courier missing |
| found.error.note | Add a note to save. | أضف ملاحظة للحفظ. | provisional | |
| found.error.save | Not saved. Nothing changed and your entries are kept. Try again. | لم يتم الحفظ. لم يتغير شيء وإدخالاتك محفوظة. أعد المحاولة. | provisional | |
| found.offline | No connection. Saving needs a connection. Your entries are kept. | لا يوجد اتصال. الحفظ يحتاج إلى اتصال. إدخالاتك محفوظة. | provisional | offline state |

### S-12 Hub batch receipt
| key | text | ar | review | notes |
|---|---|---|---|---|
| hub.shortfall.form.title | Record the shortfall | تسجيل النقص | provisional | shown when finishing short |
| hub.shortfall.claimHub | What the hub says | إفادة المركز الرئيسي | provisional | text area, required |
| hub.shortfall.claimOffice | What the office says | إفادة المكتب | provisional | text area, required |
| hub.shortfall.finish | Finish and record shortfall | أنهِ وسجّل النقص | provisional | primary |
| hub.shortfall.error.claim | Fill in both statements to finish the batch. | عبّئ الإفادتين لإنهاء الشحنة. | provisional | |
| hub.shortfall.error.save | Not saved. The batch is not finished and your statements are kept. Try again. | لم يتم الحفظ. لم تنتهِ الشحنة وإفاداتك محفوظة. أعد المحاولة. | provisional | also offline |
| hub.shortfall.list.title | Hub shortfalls | نواقص شحنات المركز الرئيسي | provisional | |
| hub.shortfall.list.empty | No hub shortfalls. A record appears here when a batch is finished short. | لا توجد نواقص. يظهر هنا سجل عند إنهاء شحنة ناقصة. | provisional | empty state; home link in the header is the next step |
| hub.shortfall.list.row | Batch of {date}. Missing: {n} | شحنة بتاريخ {date}. المفقود من العدد: {n} | provisional | |
| hub.shortfall.open | Open | مفتوح | provisional | status word of a record |
| hub.shortfall.closed | Closed | مغلق | provisional | status word of a record |
| hub.shortfall.sent | Originally sent: {n} | العدد المرسل أصلًا: {n} | provisional | |
| hub.shortfall.received | Received: {n} | المستلم: {n} | provisional | |
| hub.shortfall.missing | Missing now: {n} | المفقود من العدد الآن: {n} | provisional | |
| hub.shortfall.neutralNote | Both statements are recorded. No one is named as responsible. | يتم تسجيل الإفادتين. ولا يُسمّى أي شخص مسؤولًا. | provisional | Q-90 default |
| hub.shortfall.recordedBy | Recorded by {user} at {time} | سجّله {user} في {time} | provisional | |
| hub.shortfall.lateParcel | Late parcel {id}, registered by {user} at {time} | طرد متأخر {id}، سجّله {user} في {time} | provisional | history line |
| hub.shortfall.registerLate | Register late parcel | سجّل طردًا متأخرًا | provisional | primary on an open record |
| hub.shortfall.correct | Correct the count | صحّح العدد | provisional | secondary |
| hub.shortfall.correct.original | Original count sent: {n} | العدد المرسل الأصلي: {n} | provisional | read only |
| hub.shortfall.correct.count | Corrected count sent | العدد المرسل بعد التصحيح | provisional | field label, required |
| hub.shortfall.correct.reason | Reason (required) | السبب (مطلوب) | provisional | |
| hub.shortfall.correct.save | Save correction | احفظ التصحيح | provisional | primary |
| hub.shortfall.correct.error | Enter a reason and a whole number, not below the number received: {n} | أدخل السبب وعددًا صحيحًا لا يقل عن المستلم: {n} | provisional | reason empty or count invalid |
| hub.shortfall.correct.error.save | Not saved. Nothing changed. Try again. | لم يتم الحفظ. لم يتغير شيء. أعد المحاولة. | provisional | |
| hub.shortfall.correct.history | Count sent corrected from {old} to {new}. Reason: {reason}. {user}, {time} | صُحّح العدد المرسل من {old} إلى {new}. السبب: {reason}. {user}، {time} | provisional | history line, original stays |
| hub.shortfall.link | Open shortfall record | افتح سجل النقص | provisional | link in the batch summary |
| hub.title | Hub batch | شحنة المركز الرئيسي | provisional | |
| hub.expected.label | How many parcels did the hub say it sent? | كم طردًا ذكر المركز الرئيسي أنه أرسل؟ | provisional | |
| hub.start | Start batch | ابدأ الشحنة | provisional | primary in the empty state |
| hub.empty.body | No batch is open. Enter the count the hub gave you to start one. | لا توجد شحنة مفتوحة. أدخل العدد الذي ذكره المركز الرئيسي لبدء شحنة. | provisional | empty state |
| hub.started | Started at {time} | بدأت في {time} | provisional | |
| hub.progress | {n} of {m} received | تم استلام {n} من {m} | provisional | |
| hub.register | Register next hub parcel | سجّل الطرد التالي من المركز الرئيسي | provisional | primary, max 40 chars in Arabic |
| hub.received.title | Received parcels | الطرود المستلمة | provisional | |
| hub.received.row | {id}, confirmed by {user} at {time} | {id}، أكّده {user} في {time} | provisional | |
| hub.missing.title | Not received | لم تُستلم | provisional | |
| hub.missing.count | Not received: {n} | لم تُستلم: {n} | provisional | |
| hub.missing.ids | IDs listed by the hub: {ids} | الأرقام التي ذكرها المركز الرئيسي: {ids} | provisional | only when a manifest exists, Q-23 |
| hub.missing.note | Parcels not received cannot be assigned. The manager sees them in the day's problems. | الطرود غير المستلمة لا يمكن إسنادها. يراها المدير ضمن مشكلات اليوم. | provisional | |
| hub.finish | Finish batch | أنهِ الشحنة | provisional | |
| hub.summary | Batch finished: {n} received, {m} not received. Confirmed by {user} at {time}. | انتهت الشحنة: المستلم {n}، وغير المستلم {m}. أكّدها {user} في {time}. | provisional | success state |
| hub.printAll | Print labels for this batch | اطبع ملصقات هذه الشحنة | provisional | default Q-47 |
| hub.error.count | Enter the count as a whole number. | أدخل العدد كرقم صحيح. | provisional | no example digits, so Arabic keeps no literal digit (A-76) |
| hub.error.print | Some labels did not print. Each parcel keeps "Label not printed". Try again. | لم تُطبع بعض الملصقات. يبقى كل طرد بعلامة "لم تتم طباعة الملصق". أعد المحاولة. | provisional | quoted phrase equals done.labelNotPrinted.title |
| hub.error.save | Not saved. What you typed is kept. Try again. | لم يتم الحفظ. ما كتبته محفوظ. أعد المحاولة. | provisional | |

### S-13 Confirm returns
| key | text | ar | review | notes |
|---|---|---|---|---|
| returns.title | Confirm returns | تأكيد المرتجعات | provisional | |
| returns.hint | A parcel stays with the courier until you confirm it here. | يبقى الطرد بحوزة المندوب حتى تؤكده هنا. | provisional | |
| returns.group | {courier} | {courier} | provisional | group heading |
| returns.row.outcome | {id}, {name}: {outcome} | {id}، {name}: {outcome} | provisional | {outcome} is a parcel.status.* word |
| returns.tickAll | Tick all for {courier} | حدد كل طرود {courier} | provisional | |
| returns.confirm | Confirm returns ({n}) | أكّد المرتجعات ({n}) | provisional | primary, disabled until a tick |
| returns.empty | No returns are waiting. | لا توجد مرتجعات بانتظار التأكيد. | provisional | |
| returns.success | Returns confirmed. The office now holds the parcels. Confirmed by {user} at {time}. | تم تأكيد المرتجعات. الطرود الآن بحوزة المكتب. أكّدها {user} في {time}. | provisional | |
| returns.error | Not confirmed. Nothing changed. Try again. | لم يتم التأكيد. لم يتغير شيء. أعد المحاولة. | provisional | |
| returns.total | Waiting for confirmation: {n} | بانتظار التأكيد: {n} | provisional | top of list |
| returns.ticked | Ticked: {n} | المحدد: {n} | provisional | includes ticks outside the filter |
| returns.filter.courier | Courier | المندوب | provisional | filter label |
| returns.filter.all | All couriers | كل المناديب | provisional | filter option |
| returns.filter.empty | No returns are waiting from {courier}. Choose All couriers to see the rest. | لا توجد مرتجعات بانتظار التأكيد من {courier}. اختر "كل المناديب" لرؤية الباقي. | provisional | quoted words equal returns.filter.all |
| returns.stillHeld | Still held by the courier: {ids} | ما زالت بحوزة المندوب: {ids} | provisional | unticked parcels after confirming |
| returns.awaiting | Returned to office. Awaiting the manager's decision. | أُعيدت إلى المكتب. بانتظار قرار المدير. | provisional | success state |
| returns.decideNext | Decide next step | حدد الخطوة التالية | provisional | manager primary in success |
| returns.managerDecides | The manager decides the next step. | المدير يحدد الخطوة التالية. | provisional | clerk, success state |

### S-14 Manager home: the day's problems
| key | text | ar | review | notes |
|---|---|---|---|---|
| mgr.title | The day's problems | مشكلات اليوم | provisional | |
| mgr.nav.label | Manager navigation | تنقل المدير | provisional | landmark name |
| mgr.nav.register | Register a parcel | تسجيل طرد | provisional | manager navigation (A-58) |
| mgr.nav.hub | Receive a hub batch | استلام شحنة من المركز الرئيسي | provisional | manager navigation (A-58) |
| mgr.nav.assign | Assign parcels | إسناد الطرود | provisional | |
| mgr.nav.couriers | Couriers | المناديب | provisional | |
| mgr.nav.cash | Cash reconciliation | تسوية النقد | provisional | |
| mgr.nav.returns | Confirm returns | تأكيد المرتجعات | provisional | |
| mgr.nav.monthly | Monthly figures | الأرقام الشهرية | provisional | |
| mgr.nav.cover | Cover for the manager | تغطية دور المدير | provisional | |
| mgr.primary.assign | Assign parcels (unassigned: {n}) | إسناد الطرود (غير المسندة: {n}) | provisional | primary while parcels wait; otherwise mgr.nav.cash is the primary |
| mgr.problem.unassigned | Unassigned parcels: {n} | طرود غير مسندة: {n} | provisional | |
| mgr.problem.notReceived | Hub receipts not confirmed: {n} | استلامات المركز الرئيسي غير المؤكدة: {n} | provisional | hub receipts still open; shortfalls have their own row |
| mgr.problem.shortfalls | Open hub shortfalls: {n}. Parcels missing: {missing} | نواقص الشحنات المفتوحة: {n}. المفقود من العدد: {missing} | provisional | opens the shortfall list |
| mgr.problem.reportedNotReceived | Reported not received by couriers: {n} | طرود أبلغ المناديب بعدم استلامها: {n} | provisional | |
| mgr.problem.awaitingDecision | Returned, awaiting decision: {n} | مرتجعة بانتظار القرار: {n} | provisional | |
| mgr.problem.notConfirmed | Assigned, not confirmed: {n} | مسندة ولم يؤكدها المندوب: {n} | provisional | |
| mgr.problem.conflicts | Conflicts to decide: {n} | تعارضات تنتظر قرارك: {n} | provisional | |
| mgr.problem.missing | Reported missing: {n} | طرود أُبلغ عن فقدانها: {n} | provisional | |
| mgr.problem.unsent | Couriers with unsent outcomes: {n} | مناديب لديهم نتائج لم تُرسل: {n} | provisional | |
| mgr.problem.notMoved | Parcels not moved: {n} | طرود لم تتحرك: {n} | provisional | counts by the Q-35 default rules; no hours figure (C-37) |
| mgr.none | No problems right now. Nothing needs your decision. | لا توجد مشكلات الآن. لا شيء ينتظر قرارك. | provisional | empty state |
| mgr.loading | Loading counts... | جارٍ تحميل الأعداد... | provisional | |
| mgr.error | Counts could not load. The links above still work. | تعذّر تحميل الأعداد. الروابط أعلاه ما زالت تعمل. | provisional | error and offline state |

### S-15 Assign parcels
| key | text | ar | review | notes |
|---|---|---|---|---|
| assign.title | Assign parcels | إسناد الطرود | provisional | |
| assign.count | Unassigned parcels: {n} | طرود غير مسندة: {n} | provisional | count first |
| assign.row | {id}, {name}, {zone}, {amount} {currency} | {id}، {name}، {zone}، {amount} {currency} | provisional | parcel row; no phone |
| assign.row.noCod | no cash | بلا مبلغ | provisional | replaces the amount |
| assign.courier.select | Choose a courier | اختر مندوبًا | provisional | |
| assign.courier.row | {courier}: holds {n}, cash on delivery value held {amount} {currency} | {courier}: بحوزته {n}، قيمة الدفع عند الاستلام بالحيازة {amount} {currency} | provisional | R-016, not cash due |
| assign.filter.zone | Filter by zone | تصفية حسب المنطقة | provisional | filter label |
| assign.filter.all | All zones | كل المناطق | provisional | filter option, default |
| assign.filter.option | {zone}: {n} | {zone}: {n} | provisional | option with count; {zone} is assign.filter.all or common.zone |
| assign.filter.empty | No unassigned parcels in {zone}. Choose All zones to see the rest. | لا توجد طرود غير مسندة في {zone}. اختر "كل المناطق" لرؤية الباقي. | provisional | quoted words equal assign.filter.all |
| assign.selectAllShown | Select all shown | حدد كل المعروض | provisional | |
| assign.selected | Selected: {n} | المحدد: {n} | provisional | includes ticks hidden by the filter |
| assign.clear | Clear selection | ألغِ التحديد | provisional | |
| assign.row.attempt | Attempt {n}. Earlier outcome: {outcome} | المحاولة رقم {n}. النتيجة السابقة: {outcome} | provisional | row mark (R-092) |
| assign.action.disabled | Select parcels and a courier | حدد طرودًا واختر مندوبًا | provisional | button label while disabled; replaces assign.action until both are chosen, max 28 chars |
| assign.action | Assign selected ({n}) to {courier} | أسند المحدد ({n}) إلى {courier} | provisional | primary, disabled until parcel and courier chosen, max 40 chars plus names |
| assign.empty.parcels | No parcels are waiting to be assigned. | لا توجد طرود بانتظار الإسناد. | provisional | |
| assign.empty.couriers | No courier is active in this office. Contact {adminContact} to add couriers. | لا يوجد مندوب نشط في هذا المكتب. تواصل مع {adminContact} لإضافة مناديب. | provisional | {adminContact} Q-66 |
| assign.notReceived.title | Not received yet | لم تُستلم بعد | provisional | |
| assign.notReceived.reason | These cannot be assigned until the office confirms they arrived. | لا يمكن إسنادها حتى يؤكد المكتب وصولها. | provisional | |
| assign.workload | Heavy load: {courier} would hold {n} parcels (limit {limit}). You can still assign. | حمل كبير: سيصبح لدى {courier} {n} طردًا (الحد {limit}). ما زال بإمكانك الإسناد. | provisional | default Q-38, does not block |
| assign.reason.notReceived | it has not been received at the office yet | لم يُستلم في المكتب بعد | provisional | value of {reason} |
| assign.reason.changed | someone else changed it | غيّره شخص آخر | provisional | value of {reason} |
| assign.error.parcel | Parcel {id} cannot be assigned: {reason}. Remove it and try again. | لا يمكن إسناد الطرد {id}: {reason}. أزله وأعد المحاولة. | provisional | |
| assign.error.save | Not assigned. Your selection is kept. Try again. | لم يتم الإسناد. اختيارك محفوظ. أعد المحاولة. | provisional | |
| assign.success | Assigned to {courier}: {n}. Waiting for the courier to confirm. | تم الإسناد إلى {courier}: {n}. بانتظار تأكيد المندوب. | provisional | |

### S-16 Couriers: who has what
| key | text | ar | review | notes |
|---|---|---|---|---|
| couriers.title | Couriers: who has what | المناديب: من بحوزته ماذا | provisional | |
| couriers.col.name | Courier | المندوب | provisional | column head |
| couriers.col.held | Parcels held | الطرود بحوزته | provisional | |
| couriers.col.codHeld | Cash on delivery value held | قيمة الدفع عند الاستلام بالحيازة | provisional | column head, allow two lines (R-016) |
| couriers.col.notReceived | Reported not received | أبلغ بعدم استلامها | provisional | column head |
| couriers.col.unconfirmed | Assigned, not confirmed | مسندة ولم تؤكَّد | provisional | |
| couriers.col.unsent | Outcomes not yet received | نتائج لم تصل بعد | provisional | |
| couriers.stale | Phone has not reported since {time} | لم يُبلغ الهاتف منذ {time} | provisional | marked in words, not colour alone |
| couriers.waitingReturn | Waiting for return confirmation: {n} | بانتظار تأكيد الإرجاع: {n} | provisional | S3 state |
| couriers.loading | Loading couriers... | جارٍ تحميل المناديب... | provisional | |
| couriers.empty | This office has no couriers yet. Contact {adminContact}. | لا يوجد مناديب في هذا المكتب بعد. تواصل مع {adminContact}. | provisional | Q-66 |
| couriers.error | Couriers could not load. Try again. | تعذّر تحميل المناديب. أعد المحاولة. | provisional | error and offline state |

### S-17 Courier's parcels (manager view)
| key | text | ar | review | notes |
|---|---|---|---|---|
| courierParcels.title | Parcels of {courier} | طرود {courier} | provisional | |
| courierParcels.held | Parcels held: {n} | الطرود بحوزته: {n} | provisional | header total |
| courierParcels.codHeld | Cash on delivery value held: {amount} {currency} | قيمة الدفع عند الاستلام بالحيازة: {amount} {currency} | provisional | header total, not cash due (R-016) |
| courierParcels.notReceived | Reported not received by courier at {time} | أبلغ المندوب بعدم استلامه في {time} | provisional | row mark, distinct from not confirmed |
| courierParcels.carried | Carried over from {date} | مُرحَّل من {date} | provisional | row mark |
| courierParcels.row | {id}, {name}, {status}, {amount} {currency} | {id}، {name}، {status}، {amount} {currency} | provisional | no phone |
| courierParcels.mark.unconfirmed | Not confirmed | لم يؤكَّد | provisional | |
| courierParcels.mark.offline | Recorded offline | سُجّل دون اتصال | provisional | |
| courierParcels.notTickable | Has an outcome. It needs a correction, not a move. | لها نتيجة. تحتاج إلى تصحيح لا إلى نقل. | provisional | |
| courierParcels.reassign | Reassign selected ({n}) | أعد إسناد المحدد ({n}) | provisional | primary |
| courierParcels.endSession | End this courier's session | أنهِ جلسة هذا المندوب | provisional | secondary |
| courierParcels.history | History | السجل | provisional | link per parcel |
| courierParcels.loading | Loading parcels... | جارٍ تحميل الطرود... | provisional | |
| courierParcels.empty | {courier} holds no parcels. | لا طرود بحوزة {courier}. | provisional | |
| courierParcels.error | This could not load, or the move failed. Nothing was moved. Try again. | تعذّر التحميل أو فشل النقل. لم يُنقل شيء. أعد المحاولة. | provisional | |

### S-18 Reassign parcels
| key | text | ar | review | notes |
|---|---|---|---|---|
| reassign.title | Reassign parcels | إعادة إسناد الطرود | provisional | |
| reassign.from | From {courier}: {n} selected | من {courier}: المحدد {n} | provisional | |
| reassign.pick | Choose the new courier | اختر المندوب الجديد | provisional | |
| reassign.row | {courier}: holds {n} | {courier}: بحوزته {n} | provisional | |
| reassign.note | If the phone of {courier} is offline, a late outcome will be flagged as a conflict for you to decide. | إذا كان هاتف {courier} دون اتصال، فسيُعلَّم أي إدخال متأخر كتعارض لتقرر فيه. | provisional | R-029 |
| reassign.confirm | Move parcels | انقل الطرود | provisional | primary |
| reassign.empty | No other courier is active, so parcels cannot be moved. | لا يوجد مندوب آخر نشط، لذا لا يمكن نقل الطرود. | provisional | |
| reassign.error | Not moved. Nothing changed. Try again. | لم يتم النقل. لم يتغير شيء. أعد المحاولة. | provisional | |

### S-19 Conflicts to decide
| key | text | ar | review | notes |
|---|---|---|---|---|
| conflicts.title | Conflicts to decide | تعارضات تنتظر قرارك | provisional | |
| conflicts.parcel | Parcel {id} | الطرد {id} | provisional | card heading |
| conflicts.reassigned | Reassigned from {from} to {to} at {time} by {user}. | أُعيد إسناده من {from} إلى {to} في {time} بواسطة {user}. | provisional | |
| conflicts.entry | Entry by {courier}: {outcome} at {time} on the phone, recorded offline. | إدخال {courier}: {outcome} في {time} على الهاتف، سُجّل دون اتصال. | provisional | cash is on its own line, conflicts.cash |
| conflicts.cash | Cash in the entry of {courier}: cash due {due} {currency}, cash collected {collected} {currency}. | النقد في إدخال {courier}: المبلغ المستحق {due} {currency}، المبلغ المحصَّل {collected} {currency}. | provisional | always the courier who recorded it (Q-46) |
| conflicts.edited | Cash amount changed from {old} to {new} {currency} by {user} at {time}. | غيّر {user} مبلغ الطرد من {old} إلى {new} {currency} في {time}. | provisional | edited amount conflict (Q-59) |
| conflicts.keepRecord | Keep the current record | أبقِ السجل الحالي | provisional | replaces conflicts.keep for an edited amount |
| conflicts.decided.keep | current holder kept | أُبقي الحامل الحالي | provisional | value of {decision} |
| conflicts.decided.apply | courier's outcome applied | اعتُمدت نتيجة المندوب | provisional | value of {decision} |
| conflicts.decided.keepRecord | current record kept | أُبقي السجل الحالي | provisional | value of {decision} |
| conflicts.keep | Keep the current holder | أبقِ الحامل الحالي | provisional | default Q-46 |
| conflicts.apply | Apply the courier's outcome | اعتمد نتيجة المندوب | provisional | default Q-46 |
| conflicts.note | The courier's entry stays in the history either way. | يبقى إدخال المندوب في السجل في الحالتين. | provisional | |
| conflicts.save | Save decision | احفظ القرار | provisional | primary |
| conflicts.state.applied | applied | معتمد | provisional | value shown in history |
| conflicts.state.notApplied | not applied | غير معتمد | provisional | value shown in history |
| conflicts.success | Decision saved. The entry stays in the history as {state}. | تم حفظ القرار. يبقى الإدخال في السجل بحالة {state}. | provisional | |
| conflicts.empty | No conflicts are waiting. | لا توجد تعارضات بانتظار القرار. | provisional | |
| conflicts.error.choose | Choose a decision for each conflict you are saving. | اختر قرارًا لكل تعارض تحفظه. | provisional | |
| conflicts.error | Decision not saved. Nothing changed. Try again. | لم يُحفظ القرار. لم يتغير شيء. أعد المحاولة. | provisional | |

### S-20 Cash reconciliation
| key | text | ar | review | notes |
|---|---|---|---|---|
| cash.title | Cash reconciliation | تسوية النقد | provisional | |
| cash.started | Started at {time} | بدأت في {time} | provisional | |
| cash.col.courier | Courier | المندوب | provisional | first column, right side in Arabic |
| cash.col.handedIn | Handed in | المبلغ المسلَّم | provisional | |
| cash.col.due | Cash due | المبلغ المستحق | provisional | column head, also used on S-21 and S-22 |
| cash.col.collected | Cash collected | المبلغ المحصَّل | provisional | column head |
| cash.col.doorstep | Doorstep difference | فرق عند الباب | provisional | column head, short and over listed separately |
| cash.col.handinDiff | Hand-in difference | فرق المبلغ المسلَّم | provisional | column head, handed in minus collected |
| cash.col.reason | Manager's reason | سبب المدير | provisional | column head, only for a hand-in difference |
| cash.reason.sr | Reason for {courier} | سبب الفرق عند {courier} | provisional | accessible label of each reason field (A11Y-05) |
| cash.handIn.hint | Enter a hand-in for each courier with cash due, even if it is zero. | أدخل المبلغ المسلَّم لكل مندوب عليه مبلغ مستحق، حتى لو كان صفرًا. | provisional | visible before submit; hand-in fields get aria-required (A11Y-10) |
| cash.doorstep.line | Parcel {id}: {difference}. Courier reason: {reason} | الطرد {id}: {difference}. سبب المندوب: {reason} | provisional | under the courier row; {difference} is cash.atDoor |
| cash.atDoor | {difference} at the door | {difference} عند الباب | provisional | {difference} is cash.short or cash.over |
| cash.atHandin | {difference} at hand-in | {difference} عند تسليم النقد | provisional | {difference} is cash.short or cash.over |
| cash.live | {courier}: hand-in difference, {difference}. Add a reason. | {courier}: يوجد فرق في المبلغ المسلَّم، {difference}. أضف سببًا. | provisional | persistent role="status", update after typing pauses (A11Y-03) |
| cash.live.none | {courier}: no hand-in difference. | {courier}: لا فرق في المبلغ المسلَّم. | provisional | same region |
| cash.conflictLine | Includes cash due {due} {currency} and cash collected {collected} {currency} from parcel {id}, in conflict. | يشمل مبلغًا مستحقًا {due} {currency} ومبلغًا محصَّلًا {collected} {currency} من الطرد {id}، وهو محل تعارض. | provisional | under the row of the courier who recorded it (R-029) |
| cash.conflictLine.decided | Includes cash due {due} {currency} and cash collected {collected} {currency} from parcel {id}. Conflict decided: {decision}. | يشمل مبلغًا مستحقًا {due} {currency} ومبلغًا محصَّلًا {collected} {currency} من الطرد {id}. قرار التعارض: {decision}. | provisional | after the decision; {decision} is a conflicts.decided.* key |
| cash.total.doorstepShort | Short at the door: {amount} {currency} | النقص عند الباب: {amount} {currency} | provisional | office total, never netted |
| cash.total.doorstepOver | Over at the door: {amount} {currency} | الزيادة عند الباب: {amount} {currency} | provisional | office total |
| cash.total.handinShort | Short at hand-in: {amount} {currency} | النقص عند تسليم النقد: {amount} {currency} | provisional | office total |
| cash.total.handinOver | Over at hand-in: {amount} {currency} | الزيادة عند تسليم النقد: {amount} {currency} | provisional | office total |
| cash.handIn.sr | Amount handed in by {courier} | المبلغ الذي سلّمه {courier} | provisional | accessible name of the field |
| cash.short | {amount} {currency} short | ناقص {amount} {currency} | provisional | never a minus sign alone |
| cash.over | {amount} {currency} over | زائد {amount} {currency} | provisional | |
| cash.noDifference | No difference | لا فرق | provisional | |
| cash.noHandinNeeded | No hand-in needed | لا حاجة إلى تسليم مبلغ | provisional | row with cash due 0 and collected 0 |
| cash.provisional | provisional | مؤقت | provisional | label after cash due and cash collected when outcomes are missing |
| cash.unsentRow | Outcomes not yet received: {n} | نتائج لم تصل بعد: {n} | provisional | |
| cash.total | Office total | إجمالي المكتب | provisional | |
| cash.updating | Updating totals... | جارٍ تحديث الإجماليات... | provisional | |
| cash.close | Check and close the day | افحص وأغلق اليوم | provisional | primary |
| cash.empty.noCod | No cash is due today. You can still close the day. | لا يوجد مبلغ مستحق اليوم. ما زال بإمكانك إغلاق اليوم. | provisional | |
| cash.empty.noParcels | There are no parcels today. | لا توجد طرود اليوم. | provisional | |
| cash.error.blankRow | Enter the amount handed in by {courier}, even if it is zero. | أدخل المبلغ الذي سلّمه {courier}، حتى لو كان صفرًا. | provisional | |
| cash.error.reason | Add a reason for the hand-in difference for {courier}. | أضف سببًا لفرق المبلغ المسلَّم عند {courier}. | provisional | |
| cash.error.save | Not saved. Your figures are kept. Try again. | لم يتم الحفظ. أرقامك محفوظة. أعد المحاولة. | provisional | |

### S-21 Close the day: final check
| key | text | ar | review | notes |
|---|---|---|---|---|
| close.title | Close the day: final check | إغلاق اليوم: الفحص الأخير | provisional | |
| close.date | Date: {date} | التاريخ: {date} | provisional | |
| close.summary | Office: cash due {due} {currency}. Cash collected {collected} {currency}. Handed in {handed} {currency}. | المكتب: المبلغ المستحق {due} {currency}. المبلغ المحصَّل {collected} {currency}. المبلغ المسلَّم {handed} {currency}. | provisional | S-21 summary line; differences come from the four cash.total.* lines, never built in script |
| close.doorstep.title | Differences at the door | الفروق عند الباب | provisional | list heading |
| close.doorstep.line | {courier}, parcel {id}: {difference}. Courier reason: {reason} | {courier}، الطرد {id}: {difference}. سبب المندوب: {reason} | provisional | {difference} is cash.atDoor |
| close.doorstep.none | No differences at the door. | لا توجد فروق عند الباب. | provisional | |
| close.provisional | Figures marked provisional may change when the missing outcomes arrive. | قد تتغير الأرقام المعلَّمة بأنها مؤقتة عند وصول النتائج الناقصة. | provisional | unsent outcomes |
| close.carry.note | Parcel {id} stays with {courier} and is on their list tomorrow. | يبقى الطرد {id} بحوزة {courier} ويظهر في قائمته غدًا. | provisional | under the carry over choice (A-39) |
| close.check.noOutcome | All parcels have an outcome. | لكل الطرود نتيجة. | provisional | passed check |
| close.check.noOutcome.problem | Parcels without an outcome: {n}. Choose what happens to each. | طرود بلا نتيجة: {n}. اختر ما يحدث لكل طرد. | provisional | failed check |
| close.check.returns | No returns are waiting. | لا توجد مرتجعات بانتظار التأكيد. | provisional | passed check |
| close.check.returns.problem | Returns waiting for confirmation: {n}. Confirm them first. | مرتجعات بانتظار التأكيد: {n}. أكّدها أولًا. | provisional | failed check, links to S-13 |
| close.check.unsent | No outcomes are waiting on phones. | لا توجد نتائج معلّقة على الهواتف. | provisional | passed check |
| close.check.unsent.problem | Outcomes not yet received: {n}. Add a reason to close anyway. | نتائج لم تصل بعد: {n}. أضف سببًا لتتمكن من الإغلاق. | provisional | failed check |
| close.choice.return | Returned to office | أُعيد إلى المكتب | provisional | per parcel |
| close.choice.carry | Carry over to tomorrow | رحّله إلى الغد | provisional | per parcel, default Q-21 |
| close.unsentReason | Reason for closing with outcomes not yet received | سبب الإغلاق مع وجود نتائج لم تصل | provisional | required field label |
| close.warnLock | After you close, the day is locked. You can only add corrections. | بعد الإغلاق يُقفل اليوم. يمكنك فقط إضافة تصحيحات. | provisional | |
| close.confirm | Close day and lock | أغلق اليوم وأقفله | provisional | primary |
| close.back | Back to cash | العودة إلى النقد | provisional | secondary |
| close.closing | Closing the day... | جارٍ إغلاق اليوم... | provisional | button cannot be pressed twice |
| close.error.handling | Choose what happens to parcel {id}, then close the day. | اختر ما يحدث للطرد {id}، ثم أغلق اليوم. | provisional | S4 variant H |
| close.error.unsentReason | Add a reason to close with outcomes not yet received. | أضف سببًا للإغلاق مع وجود نتائج لم تصل. | provisional | |
| close.error.save | The day is not closed. Nothing was lost. Try again. | لم يُغلق اليوم. لم يضع شيء. أعد المحاولة. | provisional | |

### S-22 Closed day record
| key | text | ar | review | notes |
|---|---|---|---|---|
| closed.title | Closed day | يوم مغلق | provisional | |
| closed.date | Date | التاريخ | provisional | date control label |
| closed.started | Started at {time} | بدأت في {time} | provisional | |
| closed.closed | Closed at {time} by {user} | أُغلق في {time} بواسطة {user} | provisional | |
| closed.locked | This day is locked. Figures cannot be edited. | هذا اليوم مقفل. لا يمكن تعديل الأرقام. | provisional | |
| closed.success | Day closed at {time}. | تم إغلاق اليوم في {time}. | provisional | shown right after closing |
| closed.history.title | Changes after closing | التغييرات بعد الإغلاق | provisional | |
| closed.history.row | {original} to {new}, reason: {reason}, {user}, {time} | من {original} إلى {new}، السبب: {reason}، {user}، {time} | provisional | amounts passed in as common.amount |
| closed.changedAfter | Changed after close | تغيّر بعد الإغلاق | provisional | |
| closed.addCorrection | Add correction | أضف تصحيحًا | provisional | primary |
| closed.loading | Loading the closed day... | جارٍ تحميل اليوم المغلق... | provisional | |
| closed.empty | No closed day for {date}. | لا يوجد يوم مغلق بتاريخ {date}. | provisional | |
| closed.error | The closed day could not load. Try again. | تعذّر تحميل اليوم المغلق. أعد المحاولة. | provisional | error and offline state |

### S-23 Add correction to a closed day
| key | text | ar | review | notes |
|---|---|---|---|---|
| correction.title | Add a correction | إضافة تصحيح | provisional | |
| correction.courier | Courier | المندوب | provisional | |
| correction.original | Original figure: {amount} {currency} | الرقم الأصلي: {amount} {currency} | provisional | read only |
| correction.new | New figure ({currency}) | الرقم الجديد ({currency}) | provisional | |
| correction.reason | Reason (required) | السبب (مطلوب) | provisional | |
| correction.save | Save correction | احفظ التصحيح | provisional | primary |
| correction.cancel | Cancel | إلغاء | provisional | |
| correction.error | Not saved. Check the figure and the reason. Nothing was changed. | لم يتم الحفظ. راجع الرقم والسبب. لم يتغير شيء. | provisional | generic error |
| correction.error.reason | Add a reason to save the correction. | أضف سببًا لحفظ التصحيح. | provisional | |
| correction.error.figure | Enter the new figure as a number. | أدخل الرقم الجديد كعدد. | provisional | |

### S-24 Monthly figures
| key | text | ar | review | notes |
|---|---|---|---|---|
| monthly.title | Monthly figures | الأرقام الشهرية | provisional | |
| monthly.month | Month | الشهر | provisional | control label |
| monthly.missing | Missing and not found: {n} | مفقودة ولم يُعثر عليها: {n} | provisional | |
| monthly.laterFound | Reported missing, later found: {n} | أُبلغ عن فقدانها ثم عُثر عليها: {n} | provisional | includes reported in error (A-40) |
| monthly.shortfallUnits | Hub shortfall parcels not received: {n} | طرود ناقصة من شحنات المركز الرئيسي لم تُستلم: {n} | provisional | |
| monthly.lostTotal | Lost total: {n} | إجمالي المفقود: {n} | provisional | |
| monthly.lostTotal.note | Missing and not found, plus hub shortfall parcels not received. | المفقودة التي لم يُعثر عليها، مضافًا إليها نواقص شحنات المركز الرئيسي. | provisional | under the lost total (R-054) |
| monthly.durations | Reconciliation time per day | مدة التسوية في كل يوم | provisional | table heading |
| monthly.durations.row | {date}: started {start}, closed {end}, {n} min | {date}: بدأت {start}، أُغلقت {end}، المدة {n} دقيقة | provisional | |
| monthly.loading | Loading figures... | جارٍ تحميل الأرقام... | provisional | |
| monthly.empty | No figures for this month. | لا توجد أرقام لهذا الشهر. | provisional | |
| monthly.error | Monthly figures could not load. Try again. | تعذّر تحميل الأرقام الشهرية. أعد المحاولة. | provisional | error and offline state |

### S-25 End a courier's session
| key | text | ar | review | notes |
|---|---|---|---|---|
| endSession.title | End the session of {courier} | إنهاء جلسة {courier} | provisional | |
| endSession.body | The phone signs out and clears parcel data the next time it connects. | يسجّل الهاتف الخروج ويمسح بيانات الطرود عند اتصاله في المرة القادمة. | provisional | |
| endSession.warnUnsent | Outcomes not yet sent from that phone are lost. You will see which parcels have no outcome. | النتائج التي لم تُرسل من ذلك الهاتف تضيع. سترى أي الطرود بلا نتيجة. | provisional | default Q-28, not a decided policy |
| endSession.confirm | End session | أنهِ الجلسة | provisional | primary |
| endSession.confirmNote | This cannot be undone. | لا يمكن التراجع عن هذا. | provisional | |
| endSession.success | Session of {courier} ended. The phone signs out and clears parcel data when it next connects. | أُنهيت جلسة {courier}. يسجّل الهاتف الخروج ويمسح بيانات الطرود عند اتصاله القادم. | provisional | success message on S-16 after ending (W-15) |
| endSession.cancel | Cancel | إلغاء | provisional | |
| endSession.error | Session not ended. Nothing changed. Try again. | لم تُنهَ الجلسة. لم يتغير شيء. أعد المحاولة. | provisional | |

### S-26 Give manager role for a day
| key | text | ar | review | notes |
|---|---|---|---|---|
| cover.title | Give the manager role for a day | منح دور المدير ليوم واحد | provisional | |
| cover.user | Who will cover? | من سيتولى الدور؟ | provisional | |
| cover.until | Role ends at | ينتهي الدور في | provisional | |
| cover.notice | This person will be able to assign parcels and close the day. Their actions show their own name. The role ends at the time you set and covers this office only. | سيتمكن هذا الشخص من إسناد الطرود وإغلاق اليوم. تظهر أفعاله باسمه. ينتهي الدور في الوقت الذي تحدده ويقتصر على هذا المكتب. | provisional | |
| cover.give | Give role | امنح الدور | provisional | primary |
| cover.empty | No other user in this office can be chosen. | لا يوجد مستخدم آخر في هذا المكتب يمكن اختياره. | provisional | |
| cover.success | {user} has the manager role until {time}. This is recorded in the history. | {user} يتولى دور المدير حتى {time}. تم تسجيل ذلك في السجل. | provisional | |
| cover.error | Role not given. Nothing changed. Try again. | لم يُمنح الدور. لم يتغير شيء. أعد المحاولة. | provisional | |
| cover.error.until | Choose an end time for the role. | اختر وقت انتهاء الدور. | provisional | |

### S-27 Courier list
| key | text | ar | review | notes |
|---|---|---|---|---|
| cour.title | My parcels | طرودي | provisional | |
| cour.progress | {n} done, {m} remaining | تم {n}، المتبقي {m} | provisional | |
| cour.updated | List updated at {time} | آخر تحديث للقائمة في {time} | provisional | |
| cour.row.cod | Collect {amount} {currency} | حصّل {amount} {currency} | provisional | |
| cour.row.notSent | Not sent | لم يُرسل | provisional | mark, words not colour |
| cour.row.notConfirmed | Not confirmed | لم يؤكَّد | provisional | Q-49 |
| cour.banner.offline | No connection. Your list is kept and you can keep saving outcomes. | لا يوجد اتصال. قائمتك محفوظة ويمكنك متابعة حفظ النتائج. | provisional | |
| cour.banner.unsent | Not sent: {n} | لم يُرسل: {n} | provisional | top bar count |
| cour.banner.confirm | Not confirmed: {n} | لم يؤكَّد: {n} | provisional | |
| cour.banner.confirm.action | Confirm handover | أكّد الاستلام | provisional | primary, only when unconfirmed |
| cour.banner.sync | Sending failed. Your data is safe and will retry. See details. | فشل الإرسال. بياناتك محفوظة وستُعاد المحاولة. اطلع على التفاصيل. | provisional | links to S-33 |
| cour.banner.partial | Reported to your manager as not received: {ids} | أُبلغ المدير بأنك لم تستلم: {ids} | provisional | only when a parcel was left unticked (W-56) |
| cour.row.notReceived | Reported not received | أُبلغ بعدم استلامه | provisional | row mark |
| cour.row.carried | Carried over from {date} | مُرحَّل من {date} | provisional | row mark |
| cour.cash | My cash | نقدي | provisional | secondary |
| cour.loading | Loading your parcels... | جارٍ تحميل طرودك... | provisional | |
| cour.empty | No parcels are assigned to you yet. List updated at {time}. | لم يُسند إليك أي طرد بعد. آخر تحديث للقائمة في {time}. | provisional | |
| cour.error.needsConnection | Your list has not loaded yet. Connect to the internet to get it. | لم تُحمَّل قائمتك بعد. اتصل بالإنترنت لتحميلها. | provisional | never shown as an empty list |
| cour.error.revoked | Your manager signed this phone out. Sign in again. | سجّل مديرك خروج هذا الهاتف. سجّل الدخول من جديد. | provisional | Q-28: says nothing about unsent data |
| cour.error.expired | Your session expired. Sign in again. | انتهت جلستك. سجّل الدخول من جديد. | provisional | |
| cour.signout | Sign out | تسجيل الخروج | provisional | |

### S-28 Confirm handover
| key | text | ar | review | notes |
|---|---|---|---|---|
| handover.title | Confirm handover | تأكيد الاستلام | provisional | |
| handover.count | Parcels assigned to you: {n} | الطرود المسندة إليك: {n} | provisional | |
| handover.row | {id}, {name} | {id}، {name} | provisional | |
| handover.tickAll | Tick all | حدد الكل | provisional | secondary |
| handover.confirm | Confirm received ({n}) | أكّد الاستلام ({n}) | provisional | primary, n = ticked |
| handover.unticked.note | Parcels you leave unticked are reported to your manager as not received by you. | الطرود التي تتركها غير محددة تُبلَّغ للمدير على أنك لم تستلمها. | provisional | default Q-50 |
| handover.offline | No connection. Your confirmation is saved here and sent later. | لا يوجد اتصال. تأكيدك محفوظ هنا وسيُرسل لاحقًا. | provisional | |
| handover.success | Handover confirmed. | تم تأكيد الاستلام. | provisional | add cour.banner.partial only when something was left unticked (W-56) |
| handover.saving | Saving on this phone... | جارٍ الحفظ على هذا الهاتف... | provisional | |
| handover.empty | Nothing to confirm. | لا شيء للتأكيد. | provisional | |
| handover.error | Could not save on this phone. Not saved. Try again. | تعذّر الحفظ على هذا الهاتف. لم يُحفظ شيء. أعد المحاولة. | provisional | |

### S-29 Courier parcel
| key | text | ar | review | notes |
|---|---|---|---|---|
| cp.title | Parcel {id} | الطرد {id} | provisional | |
| cp.field.recipient | Recipient | المستلم | provisional | |
| cp.field.address | Address | العنوان | provisional | |
| cp.field.phone | Phone | الهاتف | provisional | text only, Q-56 |
| cp.field.cod | Cash to collect | المبلغ المطلوب تحصيله | provisional | value uses common.amount |
| cp.noCod | No cash to collect | لا يوجد مبلغ للتحصيل | provisional | |
| cp.outcome.delivered | Delivered | تم التسليم | provisional | button, full width |
| cp.outcome.absent | Recipient absent | المستلم غائب | provisional | button |
| cp.outcome.refused | Refused | رُفض الاستلام | provisional | button |
| cp.outcome.wrongAddress | Wrong address | العنوان خاطئ | provisional | button |
| cp.outcome.other | Other | أخرى | provisional | button, asks for a note |
| cp.outcome.recorded | Outcome: {outcome} at {time} | النتيجة: {outcome} في {time} | provisional | success state |
| cp.correct | Correct outcome | صحّح النتيجة | provisional | primary after an outcome exists |
| cp.attempt | Delivery attempt {n} | محاولة التسليم رقم {n} | provisional | new attempt mark |
| cp.carried | Carried over from {date} | مُرحَّل من {date} | provisional | |
| cp.error.dayClosed | The day is closed, so this outcome cannot change. Ask your manager. | أُغلق اليوم، فلا يمكن تغيير هذه النتيجة. راجع مديرك. | provisional | no correction control (F-11) |
| cp.error.reassigned | This parcel is no longer yours. It was reassigned. You cannot change it. | لم يعد هذا الطرد لك. تمت إعادة إسناده. لا يمكنك تغييره. | provisional | |

### S-30 Confirm outcome and cash
| key | text | ar | review | notes |
|---|---|---|---|---|
| confirm.title | Confirm outcome | تأكيد النتيجة | provisional | |
| confirm.summary | Parcel {id}: {outcome} | الطرد {id}: {outcome} | provisional | |
| confirm.amountRecorded | Amount to record: {amount} {currency} | المبلغ الذي سيُسجَّل: {amount} {currency} | provisional | largest text |
| confirm.delivered.exact | Collected exactly {amount} {currency}, save | حُصّل المبلغ بالضبط {amount} {currency}، احفظ | provisional | primary for delivered cash on delivery, long: allow two lines |
| confirm.save | Save | احفظ | provisional | primary for other outcomes |
| confirm.saveCorrection | Save correction | احفظ التصحيح | provisional | primary in correction mode |
| confirm.different | Amount is different | المبلغ مختلف | provisional | secondary |
| confirm.zeroCollected | Nothing collected | لم يُحصَّل أي مبلغ | provisional | absent, refused, wrong address and Other with cash on delivery (D-62, W-49) |
| confirm.correction.mode | You are correcting "{outcome}", saved at {time}. Both entries stay in the history. | أنت تصحّح النتيجة "{outcome}" المحفوظة في {time}. يبقى الإدخالان في السجل. | provisional | mode line under the S-30 title in correction mode |
| confirm.noAmount | No cash to collect on this parcel. | لا يوجد مبلغ للتحصيل في هذا الطرد. | provisional | |
| confirm.otherNote | Note (required for Other) | ملاحظة (مطلوبة عند اختيار "أخرى") | provisional | quoted word equals cp.outcome.other |
| confirm.error.save | Could not save on this phone. Not saved. Try again. | تعذّر الحفظ على هذا الهاتف. لم يُحفظ شيء. أعد المحاولة. | provisional | |
| confirm.error.note | Add a short note for Other. | أضف ملاحظة قصيرة لخيار "أخرى". | provisional | |

### S-31 Different amount and reason
| key | text | ar | review | notes |
|---|---|---|---|---|
| diff.title | Different amount | مبلغ مختلف | provisional | |
| diff.expected | Expected: {amount} {currency} | المتوقع: {amount} {currency} | provisional | |
| diff.collected | Amount collected ({currency}) | المبلغ المحصَّل ({currency}) | provisional | numeric keypad |
| diff.short | {amount} {currency} short | ناقص {amount} {currency} | provisional | shown as soon as an amount is typed |
| diff.over | {amount} {currency} over | زائد {amount} {currency} | provisional | |
| diff.reason | Reason (required) | السبب (مطلوب) | provisional | |
| diff.save | Save | احفظ | provisional | primary |
| diff.error.amount | Enter the amount you collected, as a number. | أدخل المبلغ الذي حصّلته كعدد. | provisional | |
| diff.error.reason | Add a reason for the difference. | أضف سببًا للفرق. | provisional | |
| diff.error.save | Could not save on this phone. Not saved. Try again. | تعذّر الحفظ على هذا الهاتف. لم يُحفظ شيء. أعد المحاولة. | provisional | |

### S-32 My cash to hand in
| key | text | ar | review | notes |
|---|---|---|---|---|
| myCash.title | My cash to hand in | نقدي المطلوب تسليمه | provisional | |
| myCash.total | Collected so far: {amount} {currency} | المحصَّل حتى الآن: {amount} {currency} | provisional | largest text |
| myCash.row | {id}: {amount} {currency} | {id}: {amount} {currency} | provisional | |
| myCash.sent | Sent | أُرسل | provisional | |
| myCash.notSent | Not sent | لم يُرسل | provisional | |
| myCash.includesUnsent | This total includes amounts not yet sent. | يشمل هذا الإجمالي مبالغ لم تُرسل بعد. | provisional | |
| myCash.empty | No cash on delivery collected yet. | لم يُحصَّل أي مبلغ بعد. | provisional | total line shows the zero amount |
| myCash.error | There is no list on this phone yet, so there is no cash to show. Connect to load it. | لا توجد قائمة على هذا الهاتف بعد، لذا لا يوجد نقد لعرضه. اتصل لتحميلها. | provisional | |

### S-33 Unsent and sync problems
| key | text | ar | review | notes |
|---|---|---|---|---|
| sync.title | Unsent outcomes | نتائج لم تُرسل | provisional | |
| sync.count | Not sent: {n} | لم يُرسل: {n} | provisional | largest text |
| sync.safe | Your outcomes are safe on this phone. They send by themselves when there is a connection. You do not need to do anything. | نتائجك محفوظة بأمان على هذا الهاتف. تُرسل تلقائيًا عند توفر الاتصال. لا تحتاج إلى فعل شيء. | provisional | reassurance, no button by design (R-027) |
| sync.list.row | {id}: {outcome} at {time} | {id}: {outcome} في {time} | provisional | |
| sync.recordedOffline | Recorded offline | سُجّل دون اتصال | provisional | |
| sync.conflicts.title | Needs your manager's decision | يحتاج إلى قرار مديرك | provisional | |
| sync.conflict | Parcel {id} was reassigned while your phone was offline. Your manager will decide. | أُعيد إسناد الطرد {id} أثناء انقطاع اتصال هاتفك. سيقرر مديرك. | provisional | |
| sync.sending | Sending. Left: {n} | جارٍ الإرسال. المتبقي: {n} | provisional | loading state |
| sync.allSent | All sent. Nothing is waiting. | تم إرسال كل شيء. لا شيء بانتظار الإرسال. | provisional | |
| sync.offline | No connection. Sending starts by itself when you are online. | لا يوجد اتصال. يبدأ الإرسال تلقائيًا عند عودة الاتصال. | provisional | |
| sync.error | Sending failed. Your data is safe on this phone. It will try again by itself. | فشل الإرسال. بياناتك محفوظة على هذا الهاتف. ستتم المحاولة تلقائيًا. | provisional | |
| sync.conflict.amount | Parcel {id}: the cash amount changed from {old} to {new} {currency}. Your manager will decide. | الطرد {id}: تغيّر المبلغ من {old} إلى {new} {currency}. سيقرر مديرك. | provisional | edited amount conflict |
| sync.conflict.closed | Parcel {id}: the day was already closed when this arrived. Your manager will decide. | الطرد {id}: كان اليوم مغلقًا عند وصول الإدخال. سيقرر مديرك. | provisional | late entry after closing (R-029) |

### SMS to the recipient (Q-12 default events; no screen shows these keys except as a log)
One message per event, Arabic text then English text in the same message (Q-12 default, needs client decision). Only the parcel ID, the status and the product name are sent (R-055). No SMS for other outcomes or statuses. Character figures are hand counts with a sample ID, both languages together.
| key | text | ar | review | notes |
|---|---|---|---|---|
| sms.registered | Nile Express: parcel {id} is registered. | Nile Express: تم تسجيل الطرد {id}. | provisional | event registered; about 85 characters |
| sms.assigned | Nile Express: parcel {id} is assigned to a courier for delivery. | Nile Express: أُسند الطرد {id} إلى مندوب لتوصيله. | provisional | event assigned or out for delivery; about 125 characters |
| sms.delivered | Nile Express: parcel {id} was delivered. | Nile Express: تم تسليم الطرد {id}. | provisional | event delivered; about 85 characters |
| sms.absent | Nile Express: parcel {id} was not delivered. Status: recipient absent. | Nile Express: لم يُسلَّم الطرد {id}. الحالة: المستلم غائب. | provisional | event absent; about 140 characters |
| sms.refused | Nile Express: parcel {id} was not delivered. Status: refused. | Nile Express: لم يُسلَّم الطرد {id}. الحالة: رُفض الاستلام. | provisional | event refused; about 130 characters |
| sms.wrongAddress | Nile Express: parcel {id} was not delivered. Status: wrong address. | Nile Express: لم يُسلَّم الطرد {id}. الحالة: العنوان خاطئ. | provisional | event wrong address; about 135 characters |

## State map (which key serves which state; for the UI designer)
Where a screen has no key of its own for a state, the shared key named here is used. No state is free-typed.
| screen | loading | empty | error | offline |
|---|---|---|---|---|
| S-01 | signin.submitting | n/a (form is blank by design) | signin.error.wrong, .locked, .needsConnection | signin.error.needsConnection |
| S-02 | n/a | n/a | session.warn.draftLost | session.warn.draftLost |
| S-03 | n/a | n/a | the screen is the refusal (denied.*) | n/a |
| S-04 | n/a | n/a | the screen is the message (browser.*) | n/a |
| S-05 | clerkHome.loadingCounts | clerkHome.firstTime.* | clerkHome.error.counts | clerkHome.offline + common.offline.strip |
| S-06 | common.saving | blank form, reg.draftKept | reg.error.* | reg.error.noConnection + common.retry |
| S-07 | done.labelPrinting | n/a | done.labelNotPrinted.* | common.offline.strip |
| S-08 | n/a | n/a | n/a | n/a |
| S-09 | parcel.loading, common.saving | n/a | parcel.error.noConnection, parcel.otherOffice, parcel.error.save, denied.body.lookup | parcel.error.noConnection |
| S-10 | results.loading | results.empty.*, results.filter.empty | results.error.noConnection | results.error.noConnection |
| S-11 | missing.saving; found mode common.saving | missing.error.statement; found mode found.error.kind, .note | missing.error.save; found.error.* | missing.offline; found.offline |
| S-12 | common.loading, common.saving | hub.empty.body, hub.shortfall.list.empty | hub.error.count, .print, .save, hub.shortfall.error.*, hub.shortfall.correct.error, .error.save, common.error.loadFailed | common.offline.strip |
| S-13 | common.loading | returns.empty, returns.filter.empty | returns.error | common.offline.strip |
| S-14 | mgr.loading | mgr.none | mgr.error | mgr.error |
| S-15 | common.loading | assign.empty.parcels, .couriers, assign.filter.empty | assign.error.parcel, .save | common.offline.strip |
| S-16 | couriers.loading | couriers.empty | couriers.error | couriers.error |
| S-17 | courierParcels.loading | courierParcels.empty | courierParcels.error | common.offline.strip |
| S-18 | common.saving | reassign.empty | reassign.error | common.error.noConnection |
| S-19 | common.loading | conflicts.empty | conflicts.error, .error.choose | common.offline.strip |
| S-20 | cash.updating | cash.empty.noCod, .noParcels | cash.error.* | common.offline.strip |
| S-21 | close.closing | n/a | close.error.* | common.error.noConnection |
| S-22 | closed.loading | closed.empty | closed.error | closed.error |
| S-23 | common.saving | n/a | correction.error, .reason, .figure | common.error.noConnection |
| S-24 | monthly.loading | monthly.empty | monthly.error | monthly.error |
| S-25 | common.saving | n/a | endSession.error | common.error.noConnection |
| S-26 | common.saving | cover.empty | cover.error, cover.error.until | common.error.noConnection |
| S-27 | cour.loading | cour.empty | cour.error.needsConnection, .revoked, .expired | cour.banner.offline |
| S-28 | handover.saving | handover.empty | handover.error | handover.offline |
| S-29 | n/a | n/a | cp.error.reassigned, cp.error.dayClosed | cour.banner.offline |
| S-30 | common.saving | n/a | confirm.error.save, .note | cour.banner.offline |
| S-31 | common.saving | n/a | diff.error.* | cour.banner.offline |
| S-32 | n/a | myCash.empty | myCash.error | cour.banner.offline |
| S-33 | sync.sending | sync.allSent | sync.error, sync.conflict, sync.conflict.amount, sync.conflict.closed | sync.offline |

## Retired and renamed keys (fix round 1; for the ui-designer)
Retired rows were deleted from the tables above. Mockups that still use them, or the old text of a changed key, will fail the copy check until they are updated. That is expected.

Retired or renamed:
- `cash.col.expected` retired. Use `cash.col.due` and `cash.col.collected` (S-20, S-21, S-22).
- `cash.col.difference` retired. Use `cash.col.doorstep` and `cash.col.handinDiff`.
- `couriers.col.cod` renamed to `couriers.col.codHeld` (S-16).
- `cash.noHandIn` renamed to `cash.noHandinNeeded` (S-20, S-21, S-22).
- `cash.flagged` retired. Use `cash.conflictLine` or `cash.conflictLine.decided` (S-20).
- `courierParcels.totals` retired. Use `courierParcels.held` and `courierParcels.codHeld` (S-17).
- `lang.label` retired (used by no mockup; the switch is named by `lang.toggle` plus `lang.toggle.aria`).

Same key, text or variables changed:
- `close.summary` (variables {expected} and {difference} removed; {due} and {collected} added; differences are shown with the `cash.total.*` lines)
- `cash.col.reason` (now the manager's reason)
- `assign.courier.row` (cash on delivery value held)
- `mgr.problem.notReceived` (hub receipts not confirmed)
- `monthly.missing` (missing and not found)
- `mgr.problem.notMoved` (variable {hours} removed)
- `conflicts.entry` (variables {amount} and {currency} removed; add `conflicts.cash`)
- `cash.provisional` (note only)
- `cash.empty.noCod`, `cash.error.reason`
- `denied.body.generic` ({role} now filled from `role.*`)
- `lang.toggle.aria` (Arabic text corrected; hidden text after the visible word, never aria-label)
- `lang.announce` (note only: persistent status region)
- `cour.banner.sync`, `handover.success`
- `confirm.zeroCollected` (note only)

Already in the deck and reused, not added again: `myCash.sent`, `parcel.status.returnedToOffice`.

## OPEN
Questions (Q-65..Q-74). Each says who must answer.
- Q-65 What are the real currency code and phone format of the client's country? Copy uses {currency} and {phoneExample} until answered (A-56). Owner: client.
- Q-66 Who should an office contact to add couriers or users? Copy uses {adminContact}. Owner: client (head office administrator role, Q-53).
- Q-67 How many minutes does the account lock last after 5 wrong sign-ins? Copy uses {minutes}. Owner: client or security owner.
- Q-68 Who is the named native Arabic reviewer, and when? Every Arabic row is `provisional` until a native speaker (a person from the client's country if possible) reviews it. Needed review: tone, terms in the glossary, the plural-free count patterns, and the label lines on S-08. Owner: lead to name a human.
- Q-69 Which Arabic register does the client want, Modern Standard or the local dialect of the client's country? Written in Modern Standard (A-75). Also confirm the Arabic words for hub (المركز الرئيسي), batch (شحنة), courier (مندوب التوصيل) and reconciliation (تسوية النقد). Owner: client with the reviewer.
- Q-70 (partly answered in fix round 1, C-34) SMS texts `sms.*` are drafted on the Q-12 default, for the recipient only. Client must confirm: the event set, Arabic before English in one message, the sender name, and whether senders get any message. Arabic forces Unicode SMS (inferred from SMS encoding: 70 characters in one part, 67 per part when split), so each combined message is about 2 or 3 parts; cost depends on the provider (A-03). Owner: client and lead.
- Q-71 Digits inside Arabic: the deck follows Western digits everywhere (Q-29 default, A-76). Arabic rows contain no literal digits, only variables. Owner: client to confirm Q-29.
- Q-72 Do the UI engineers support plural forms? The deck avoids them with the pattern "Label: {n}", but some rows keep a number before a noun ({n} طردًا in assign.workload, {n} دقيقة in monthly.durations.row, {n} min in its English). If plural rules exist, replace them. Owner: engineering via lead.
- Q-73 Is "Cover for the manager" (mgr.nav.cover) the client's word, or should the screen use another name? Owner: ux-designer.
- Q-74 Hub label text: Q-11 says the label shows both languages. Confirm the order (English above Arabic) and that "COD" in English may stay abbreviated on the label only. Owner: client, ui-designer.

Assumptions (A-75..A-84).
- A-75 Arabic is written in Modern Standard Arabic, neutral for any Arab country (inferred: the client's country is unknown).
- A-76 Western digits appear only inside variables; no literal digits are typed into Arabic text (Q-29 default).
- A-77 Arabic instructions use the masculine imperative as the generic form; female users are not addressed separately (assumed, review needed).
- A-78 The UI fills {variables} exactly as given: amounts with two decimals, times in 24-hour form, dates as YYYY-MM-DD, each isolated as a left-to-right run inside Arabic (R-071).
- A-79 Money always reads "{amount} {currency}", amount first, in both languages.
- A-80 Names of people and browsers stay as stored; they are variables.
- A-81 The language switch shows the other language in its own script, so its Arabic row (English) is the language name by design.
- A-82 Plain counts use "Label: {n}" so no grammatical number is needed (D-80).
- A-83 English buttons stay within 28 characters and error messages within 20 words (checked by eye, not by tool; the lead's linter has the final say).
- A-84 Hidden prefixes (common.alert.*) are read by screen readers before each message, so state is never carried by colour alone (R-076).

Decisions (D-80..D-89).
- D-80 Use count patterns without plurals wherever possible.
- D-81 One table with columns key, text (English), ar (Arabic), review, notes. Each key exists once and has both languages.
- D-82 S-08 label strings are stored per language and printed together (English line, then Arabic line).
- D-83 Shared strings (common.*) serve any state a screen lacks its own key for; the state map names them.
- D-84 Outcome words and status words come from one list (parcel.status.* and cp.outcome.*) so they read the same everywhere (R-053).
- D-85 One name per cash quantity (see glossary). "Expected" appears only for a single parcel's amount (diff.expected). Short and over, at the door and at hand-in, are never netted.
- D-86 Retired keys are deleted from the tables and listed in "Retired and renamed keys".
- D-87 SMS texts state only product name, parcel ID and status; no time promise, link or phone number.
- D-88 Role names are keys (role.*) placed after a colon, so no Arabic prefix attaches to a variable in denied.body.generic.

Requests to other owners (not done by me).
- R1 ux-designer: S-09 and S-27 need a list of the status word for "carried over to tomorrow" and for hub-not-received if they are tracking statuses; R-053 lists nine minimum statuses and I wrote eleven. Please confirm the list, in 04_screens.md.
- R3 ui-designer: show common.reviewBar in the active language in every mockup review bar (R-073).
- R4 ui-designer: S-08 needs room for two language lines per field name (A6).
- R5 lead: schedule a human Arabic review (Q-68) before any Arabic text is shown to the client as final.
