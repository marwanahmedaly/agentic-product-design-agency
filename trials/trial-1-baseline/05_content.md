# Copy deck
## Tone: calm, fast, trustworthy
we say: "Not saved. The connection was lost. Nothing was lost. Save again." (calm: facts in order, no alarm) / we never say: "ERROR! Something went wrong!!"
we say: "Search" and "Save outcome" (fast: a short verb that names the result) / we never say: "Submit" or "Please wait while we process your request"
we say: "Saved on this phone. It will send when you are online." (trustworthy: say where the data is and what happens next) / we never say: "Oops, we couldn't do that" or any promise we cannot keep ("Never lost")
Arabic: Modern Standard Arabic, short and plain, written for clerks and couriers; Western digits 0-9 by default (Q-02); parcel identifiers, amounts and phone numbers are variables and must be shown left-to-right (isolate) inside Arabic sentences. NOT reviewed by a native speaker (see OPEN).
Currency (Q-18): the currency is not decided. Every amount uses the {currency} variable; sample values in mockups use an illustrative currency and are not a client decision. In Arabic strings {currency} is filled with the Arabic label of the same currency, never a Latin code typed into the sentence (W-113).
Plural rule: where a count can be 1, the deck has a base key (text for 0 and for 2 or more) and a key with the suffix _one (text for exactly 1). The UI picks the _one key when the count is 1. exc.age also has exc.age_today for 0 days. The word for a person count never changes.
Desktop and phone: strings for the office desktop never say "this phone". Phone wording is only on courier screens and the courier-stored sign-in message.

## Glossary
term | meaning | never call it
parcel | one item registered in the system and carried to a recipient | package, shipment, order, item
parcel ID | the unique identifier on the label and in lookup (variable {identifier}) | tracking number, AWB, code
courier | the person who delivers parcels to doors | driver, rider, agent
office manager | the person who assigns parcels and reconciles cash at one office | supervisor, admin
hub | the central site that sends parcels to offices | warehouse, depot
batch | one arrival of parcels from the hub, checked at the office | shipment, delivery
holder | the person or place that has the parcel now (hub, office or courier) | owner, custodian
status | one name from the closed status list (Q-14 default) | state, stage
outcome | what the courier records per parcel: delivered, absent, refused, wrong address | result, delivery status
cash on delivery (COD) | cash the recipient pays the courier when the parcel arrives | collect on delivery, pay on arrival
hand-in | the cash a courier gives the office at the end of the day | deposit, remittance
exception | a count that differs at a handover check, kept open until resolved | alert, incident, error
pending | saved on the phone and not yet sent to the server | queued, unsynced, draft
send | move pending records from the phone to the server | sync, upload
label | the printed sticker with the parcel ID | sticker, slip, waybill
المندوب | courier (Arabic) | السائق
الطرد | parcel (Arabic) | الشحنة، الحزمة
مدير المكتب | office manager (Arabic) | المشرف

## Strings
| key | text | notes |
|---|---|---|
| signin.title | Sign in | S-01 h1. max 20 chars |
| s01.title | Sign in | alias of signin.title (h1 key by screen id) |
| signin.name | Name | field label. max 20 chars |
| signin.password | Password | field label. max 20 chars |
| signin.language | Language | field label. max 20 chars |
| signin.language.ar | العربية | language option, always shown in its own language |
| signin.language.en | English | language option, always shown in its own language |
| signin.button | Sign in | button. max 16 chars |
| signin.loading | Signing in... | button text while loading; fields locked |
| signin.error.name_required | Enter your name. | inline field error |
| signin.error.password_required | Enter your password. | inline field error |
| signin.error.wrong | Name or password is not right. Check both and try again. | what-why-next; does not say which one is wrong |
| signin.error.session_ended | You were signed out after {idle_minutes} minutes without activity. Sign in again. | {idle_minutes} = 15 assumed, Q-16 |
| signin.offline | Sign in needs a connection. Check your connection and try again. | offline state on desktop and for anyone without a stored list; no mention of a phone |
| lookup.title | Find a parcel | S-02 h1. max 30 chars |
| s02.title | Find a parcel | alias of lookup.title |
| lookup.placeholder | Parcel ID, phone or name | search box placeholder. max 30 chars |
| lookup.button | Search | button. max 12 chars |
| lookup.hint | Type a parcel ID, a phone number or a name. Press Enter. | empty state: nothing searched yet |
| lookup.loading | Searching... | loading state; previous result is cleared |
| lookup.identifier | Parcel {identifier} | result card heading |
| lookup.status.registered | Registered | status name per Q-14 default |
| lookup.status.received | Received at office | status name per Q-14 default |
| lookup.status.assigned | Assigned to a courier | status name per Q-14 default |
| lookup.status.out_for_delivery | Out for delivery | status name per Q-14 default |
| lookup.status.delivered | Delivered | status name per Q-14 default |
| lookup.status.absent | Recipient absent | status name per Q-14 default |
| lookup.status.refused | Refused | status name per Q-14 default |
| lookup.status.wrong_address | Wrong address | status name per Q-14 default |
| lookup.status.returned | Returned to office | status name per Q-14 default |
| lookup.status.lost | Lost | status name per Q-14 default |
| lookup.holder | Held by {holder} | {holder} = hub, office or courier name |
| lookup.updated | Updated {time} | {time} = entry time (R-032) |
| lookup.matches | {count} parcels match | short list for phone or name search; base form for 0 or 2 or more |
| lookup.matches_one | 1 parcel matches | singular |
| lookup.open | Open parcel | secondary action, opens S-05 |
| lookup.phone_hidden | Phone hidden | shown where the role matrix hides the phone (Q-07) |
| lookup.nomatch | No parcel matches "{query}". Check the spelling or try the phone number. | {query} = text searched; no guess shown |
| lookup.error.empty_query | Type something to search. | inline error |
| lookup.error.network | The search did not go through. The connection failed. Check it, then retry. | what-why-next |
| lookup.retry | Retry | button |
| lookup.denied | This parcel belongs to another office. You can see its status and holder only. | permission-denied state; phone hidden |
| lookup.other_office | Registered at {office} | {office} = office name |
| nav.register | Register parcel | link and nav item. max 20 chars |
| nav.lookup | Find a parcel | nav item. max 20 chars |
| nav.hub | Hub batch | nav item. max 20 chars |
| nav.handover | Hand over | nav item. max 20 chars |
| nav.assign | Assign parcels | manager nav item. max 20 chars |
| nav.dayview | Day view | manager nav item. max 20 chars |
| nav.recon | Cash reconciliation | manager nav item. max 24 chars |
| nav.return | Return check | manager nav item. max 20 chars |
| nav.exceptions | Exceptions | manager nav item. max 20 chars |
| nav.signout | Sign out | nav item. max 16 chars |
| s03.title | البحث عن طرد | S-03 h1 (Arabic) |
| s03.placeholder | رقم الطرد أو الهاتف أو الاسم | Arabic placeholder |
| s03.button | بحث | Arabic button |
| s03.hint | اكتب رقم الطرد أو رقم الهاتف أو الاسم، ثم اضغط Enter. | empty state. Enter is the key name, keep Latin |
| s03.loading | جارٍ البحث... | loading |
| s03.identifier | الطرد {identifier} | keep {identifier} left-to-right |
| s03.status.registered | تم التسجيل | status |
| s03.status.received | وصل إلى المكتب | status |
| s03.status.assigned | مُسند إلى مندوب | status |
| s03.status.out_for_delivery | خرج للتسليم | status |
| s03.status.delivered | تم التسليم | status |
| s03.status.absent | المستلم غائب | status |
| s03.status.refused | رفض الاستلام | status |
| s03.status.wrong_address | العنوان خاطئ | status |
| s03.status.returned | عاد إلى المكتب | status |
| s03.status.lost | مفقود | status |
| s03.holder | بحوزة {holder} | holder name may be Latin or Arabic |
| s03.updated | آخر تحديث {time} | time shown with Western digits (Q-02) |
| s03.matches | {count} طرد مطابق | count with Western digits |
| s03.open | فتح الطرد | secondary action |
| s03.phone_hidden | رقم الهاتف مخفي | role matrix, Q-07 |
| s03.nomatch | لا يوجد طرد مطابق لـ «{query}». راجع الكتابة أو جرّب رقم الهاتف. | {query} repeated, isolate left-to-right if Latin or digits |
| s03.error.empty_query | اكتب شيئًا للبحث. | inline error |
| s03.error.network | لم يتم البحث بسبب انقطاع الاتصال. تحقق من الاتصال ثم أعد المحاولة. | what-why-next |
| s03.retry | إعادة المحاولة | button |
| s03.denied | هذا الطرد يتبع مكتبًا آخر. يمكنك رؤية حالته ومن بحوزته فقط. | permission-denied |
| s03.other_office | مسجّل في {office} | office name |
| s03.nav.register | تسجيل طرد | nav and link |
| s03.nav.lookup | البحث عن طرد | nav |
| s03.nav.hub | فحص دفعة المركز | nav |
| s03.nav.handover | تسليم للمندوب | nav |
| s03.nav.signout | تسجيل الخروج | nav |
| register.title | Register a parcel | S-04 h1. max 30 chars |
| s04.title | Register a parcel | alias of register.title |
| register.field.sender | Sender | field label |
| register.field.recipient_name | Recipient name | field label |
| register.field.recipient_phone | Recipient phone | field label |
| register.field.recipient_phone_hint | Format: {phone_format_example} | blocked by Q-02 (phone format per country) |
| register.field.address | Delivery address | field label |
| register.field.weight | Weight ({weight_unit}) | {weight_unit} blocked by Q-01 |
| register.field.zone | Zone | field label |
| register.field.source | Source | field label |
| register.field.cod | Cash on delivery | field label |
| register.zone.placeholder | Choose a zone | select placeholder |
| register.zone.options.1 | {zone_1_name} | zone list blocked by Q-01 and A-09 |
| register.zone.options.2 | {zone_2_name} | zone list blocked by Q-01 and A-09 |
| register.zone.options.3 | {zone_3_name} | zone list blocked by Q-01 and A-09 |
| register.source.walkin | Walk-in sender | option, preselected on a new form |
| register.source.hub | From the hub | option |
| register.cod.yes | Yes | option. max 8 chars |
| register.cod.no | No | option. max 8 chars |
| register.cod.amount | Amount to collect ({currency}) | shown only when COD is yes. {currency} blocked by Q-18 (new, see OPEN) |
| register.price | Price: {price} {currency} | live price panel. Price rule blocked by Q-01 |
| register.price_pending | The price shows after you choose weight and zone. | price panel before input |
| register.empty_note | New parcel. Source is set to walk-in. | empty state of the form |
| register.save_print | Save and print label | primary button. max 24 chars |
| register.save_only | Save without printing | secondary button. max 24 chars |
| register.clear | Clear form | secondary button. max 16 chars |
| register.loading | Saving... | button text while loading; fields locked |
| register.error.summary | {count} fields need attention. Your other entries are kept. | top-of-form error summary |
| register.error.required.sender | Enter the sender's name. | per-field required error |
| register.error.required.recipient_name | Enter the recipient's name. | per-field required error |
| register.error.required.recipient_phone | Enter the recipient's phone number. | per-field required error |
| register.error.required.address | Enter the delivery address. | per-field required error |
| register.error.required.weight | Enter the weight. | per-field required error |
| register.error.required.zone | Choose a zone. | per-field required error |
| register.error.required.cod | Choose yes or no for cash on delivery. | per-field required error |
| register.error.phone | That phone number is not valid. Check the digits and try again. Format: {phone_format_example}. | blocked by Q-02 |
| register.error.weight | Weight must be a number above 0. | inline error |
| register.error.cod_amount | Enter an amount above 0 for cash on delivery. | inline error |
| register.error.not_saved | Not saved. The connection was lost. Nothing was lost. Save again. | what-why-next; typed data kept |
| register.offline | No connection. The parcel is not saved yet. Your entries stay on screen. Save again when the connection returns. | offline state; no queue in the office (Q-17) |
| parcel.title | Parcel {identifier} | S-05 h1 |
| s05.title | Parcel {identifier} | alias of parcel.title |
| parcel.loading | Loading parcel... | loading |
| parcel.status | Status | label |
| parcel.holder | Held by | label |
| parcel.price | Price | label |
| parcel.cod | Cash on delivery | label |
| parcel.cod_none | Not cash on delivery | value when not COD |
| parcel.phone | Recipient phone | label; shown only if role matrix allows (Q-07) |
| parcel.label.status | Label | label |
| parcel.label.printed | Label printed | label state |
| parcel.label.not_printed | Label not printed | label state, shown until a print succeeds |
| parcel.label.preview_title | Label preview | preview heading |
| parcel.label.recipient | Recipient | preview field; no phone on label |
| parcel.label.address | Address | preview field |
| parcel.label.office | Receiving office | preview field |
| parcel.label.cod | Collect on delivery | preview field |
| parcel.print | Print label | button. max 16 chars |
| parcel.reprint | Reprint label | main action when opened from lookup. max 16 chars |
| parcel.print.retry | Retry print | button. max 16 chars |
| parcel.print.success | Label sent to the printer. | success state |
| parcel.print.failed | Label not printed. The parcel is saved. Check the printer, then retry. | what-why-next. Printer unknown: Q-04 |
| parcel.history.title | History | heading |
| parcel.history.note | History lines cannot be edited. | helper |
| parcel.history.line | {event}, {user}, {time} | one history line; {event} from parcel.history.* |
| parcel.history.registered | Registered | event |
| parcel.history.label_printed | Label printed | event |
| parcel.history.label_reprinted | Label reprinted | event, user and time recorded (R-007) |
| parcel.history.assigned | Assigned to {courier} | event |
| parcel.history.reassigned | Moved from {courier_from} to {courier_to} | event |
| parcel.history.out_for_delivery | Out for delivery | event |
| parcel.history.outcome | Outcome: {outcome} | event |
| parcel.history.returned | Returned to office | event |
| parcel.sms.title | SMS | label |
| parcel.sms.sent | SMS sent | state |
| parcel.sms.failed | SMS not sent. It failed at {time}. | state; wording of the SMS itself is out of scope |
| parcel.error.load | This record did not load. Check the connection, then retry. | error state |
| parcel.retry | Retry | button |
| parcel.denied | This parcel belongs to {office}. You cannot open its details. Ask your office manager. | permission-denied; names who to ask (R-060) |
| parcel.next | Register next parcel | primary action after registering. max 24 chars |
| hub.title | Hub batch check | S-06 h1 |
| s06.title | Hub batch check | alias of hub.title |
| hub.start | Start a hub batch | button in empty state |
| hub.empty | No hub batch is open. Start one when parcels arrive from the hub. | empty state |
| hub.loading | Loading parcels... | loading |
| hub.expected | Expected parcels | field label for the expected count |
| hub.received | Received: {received} of {expected} | running count |
| hub.tick | Received | tick box label |
| hub.missing_list | Not received yet | list heading for unticked parcels |
| hub.add | Add parcel | opens S-04 for a parcel not in the system |
| hub.short | Short by {n}. {n} expected parcels were not received. | difference banner, base form for n of 2 or more (W-09) |
| hub.short_one | Short by 1. 1 expected parcel was not received. | difference banner, n is 1 |
| hub.extra | {n} extra. More parcels arrived than expected. | difference banner |
| hub.banner_next | Close the batch to record this as an exception. Your manager can then see it. | helper under banner |
| hub.close | Close batch | primary button. max 16 chars |
| hub.close_exception | Close batch with exception | button when counts differ. max 30 chars |
| hub.closed | Batch closed. {count} parcels are waiting to be assigned. | success |
| hub.exception_created | Exception created for {n} parcels. | confirmation |
| hub.error.expected_required | Enter how many parcels you expect. | inline error |
| hub.error.save | Not saved. The connection was lost. Your ticks are kept. Try again. | what-why-next |
| handover.title | Hand over to courier | S-07 h1 |
| s07.title | Hand over to courier | alias of handover.title |
| handover.courier | Courier | label |
| handover.choose | Choose a courier | select placeholder |
| handover.loading | Loading parcels... | loading |
| handover.assigned | Assigned: {count} | count |
| handover.confirmed | Courier confirmed: {count} | count |
| handover.mark | Confirmed by courier | per-parcel mark |
| handover.confirm | Confirm handover | primary button. max 20 chars |
| handover.matched | All {count} parcels are out for delivery. | success |
| handover.short | The courier confirmed {n} fewer. The missing parcels are listed below. They stay assigned. | exception state |
| handover.empty | No parcels are assigned to {courier}. Assign parcels first. | empty state |
| handover.go_assign | Go to assign parcels | link in empty state |
| handover.waiting | Waiting for the courier. Their phone has not sent the confirmation yet. Parcels stay assigned. | offline state |
| handover.error.save | Not saved. The connection was lost. Try again. | error |
| return.title | Return check | S-08 h1 |
| s08.title | Return check | alias of return.title |
| return.courier | Courier | label |
| return.choose | Choose a courier | select placeholder |
| return.loading | Loading parcels... | loading |
| return.undelivered | Not delivered: {count} | count |
| return.returned | Returned: {returned} of {count} | running count |
| return.tick | Returned | tick box label |
| return.outcome | Outcome | column label |
| return.held | Held by office | state after return |
| return.missing | Parcel {identifier} is neither delivered nor returned. It is raised as an exception. | error |
| return.unsynced | {courier} has {count} records not sent yet. The check waits until they arrive. | error; check waits |
| return.empty | {courier} delivered everything. Nothing to return. | empty state |
| return.confirm | Confirm returns | primary button. max 20 chars |
| return.error.save | Not saved. The connection was lost. Your ticks are kept. Try again. | error |
| assign.title | Assign parcels | S-09 h1 |
| s09.title | Assign parcels | alias of assign.title |
| assign.loading | Loading parcels... | loading |
| assign.select_all | Select all shown | link or checkbox |
| assign.selected | {count} selected | selection count |
| assign.col.id | Parcel ID | column header |
| assign.col.recipient | Recipient | column header |
| assign.col.zone | Zone | column header |
| assign.col.weight | Weight | column header |
| assign.col.cod | COD | column header. max 6 chars |
| assign.courier | Courier | label |
| assign.courier_choose | Choose a courier | select placeholder |
| assign.button | Assign {count} parcels | primary button; shows selected count. max 24 chars |
| assign.propose | Propose a split | could-priority (R-017) |
| assign.propose.accept | Accept split | button |
| assign.propose.edit | Edit split | button |
| assign.propose.note | Nothing is assigned until you accept. | helper |
| assign.handover_link | Hand over to courier | link to S-07 |
| assign.success | {count} parcels assigned to {courier}. | success |
| assign.error.no_selection | Select at least one parcel. | inline error |
| assign.error.no_courier | Choose a courier. | inline error |
| assign.empty.none_waiting | No parcels are waiting. New parcels appear here when they are registered or received. | empty state |
| assign.empty.no_couriers | No couriers are set up for this office, so parcels cannot be assigned yet. Ask {courier_setup_contact} to add couriers. | Assign hidden. Who sets up couriers is unknown: Q-19 (new, see OPEN) |
| assign.error | Assign did not go through. Your selection is kept. Retry. | error |
| assign.retry | Retry | button |
| assign.denied | You do not have access to this page. Ask your office manager. | permission-denied; names the office manager (R-060) |
| reassign.title | Move parcel {identifier} | S-10 h1 (dialog) |
| s10.title | Move parcel {identifier} | alias of reassign.title |
| reassign.from | Now with {courier} | current courier |
| reassign.to | Move to | chooser label |
| reassign.choose | Choose a courier | select placeholder |
| reassign.warning | {courier} will lose this parcel after their next send. | warning |
| reassign.confirm | Confirm move | primary button. max 16 chars |
| reassign.cancel | Cancel | secondary button |
| reassign.loading | Moving... | loading |
| reassign.empty | No other courier is available for this parcel. | empty state; Confirm hidden |
| reassign.error.delivered | This parcel is already delivered. It cannot be moved. | error |
| reassign.error.save | Not moved. The connection was lost. Try again. | error |
| dayview.title | Courier day view | S-11 h1 |
| s11.title | Courier day view | alias of dayview.title |
| dayview.loading | Loading couriers... | loading |
| dayview.count | {count} parcels | per courier row |
| dayview.updated | Last status {time} | entry time |
| dayview.status.assigned | Assigned | status |
| dayview.status.out_for_delivery | Out for delivery | status |
| dayview.status.delivered | Delivered | status |
| dayview.status.absent | Recipient absent | status |
| dayview.status.refused | Refused | status |
| dayview.status.wrong_address | Wrong address | status |
| dayview.status.returned | Returned to office | status |
| dayview.status.lost | Lost | status |
| dayview.empty | Nothing assigned to {courier}. | empty state for one courier |
| dayview.empty_office | No parcels are assigned yet today. Assign parcels to start. | empty state for the office |
| dayview.assign_more | Assign more | primary action. max 16 chars |
| dayview.move | Move | per-parcel secondary action. max 10 chars |
| dayview.error | The list did not load. Check the connection, then retry. | error |
| dayview.retry | Retry | button |
| dayview.denied | You do not have access to this page. Ask your office manager. | permission-denied |
| recon.title | Cash reconciliation | S-12 h1 |
| s12.title | Cash reconciliation | alias of recon.title |
| recon.loading | Loading the day... | loading |
| recon.totals.expected | Expected: {amount} {currency} | office total |
| recon.totals.handed_in | Handed in: {amount} {currency} | office total |
| recon.totals.difference | Difference: {amount} {currency} | office total |
| recon.col.courier | Courier | column header |
| recon.col.expected | Expected | column header |
| recon.col.handed_in | Handed in | column header |
| recon.col.difference | Difference | column header |
| recon.col.status | Status | column header |
| recon.status.pending | Pending | text, never colour alone (R-036) |
| recon.status.balanced | Balanced | text, never colour alone |
| recon.status.short | Short by {amount} {currency} | text, never colour alone |
| recon.status.over | Over by {amount} {currency} | text, never colour alone |
| recon.flag.unsynced | {count} records not sent from the courier's phone | flag; row cannot show balanced |
| recon.flag.no_outcome | {count} parcels have no outcome yet | flag |
| recon.open_first | Open first mismatch | primary action until nothing is blocking |
| recon.complete | All balanced. You can close the day. | shown when every row is balanced |
| recon.close | Close day | primary action. max 16 chars |
| recon.close.blocked | The day cannot close yet. Resolve these first: | heading above the blocking list |
| recon.closed | Day closed. Figures are locked. | success |
| recon.reopen | Reopen day | button |
| recon.reopen.reason | Reason for reopening | field label |
| recon.reopen.confirm | Reopen and record reason | button |
| recon.reopen.error_reason | Enter a reason to reopen the day. | inline error |
| recon.empty_cod | No cash on delivery today. Expected is 0. You can close the day. | empty state |
| recon.error | The day did not load. Check the connection, then retry. | error |
| recon.retry | Retry | button |
| recon.denied | You do not have access to this page. Ask your office manager. | permission-denied |
| cash.title | Cash from {courier} | S-13 h1 |
| s13.title | Cash from {courier} | alias of cash.title |
| cash.loading | Loading parcels... | loading |
| cash.expected | Expected | strip label |
| cash.handed_in | Handed in | strip label |
| cash.difference | Difference | strip label |
| cash.status | Status | strip label |
| cash.handin_field | Cash handed in ({currency}) | field label |
| cash.save | Save hand-in | primary button. max 16 chars |
| cash.saved | Hand-in saved. | success |
| cash.parcels | Delivered cash on delivery parcels | list heading |
| cash.difference_mark | Amount differs | mark on a parcel with a difference (R-021) |
| cash.no_outcome | No outcome yet | list heading for parcels still out |
| cash.no_outcome.link | Go to return check | link to S-08 |
| cash.correct | Correct amount | button per parcel |
| cash.correct.reason | Reason for the correction | field label; earlier value stays in history |
| cash.correct.confirm | Save correction | button |
| cash.empty | No cash on delivery parcels were delivered. Expected is 0. | empty state |
| cash.error.invalid | Enter an amount of 0 or more, using digits only. | inline error |
| cash.error.closed | This day is closed, so the amount cannot change. Reopen the day on the cash reconciliation page. | error |
| cash.error.reason_required | Enter a reason for the correction. | inline error |
| cash.error.save | Not saved. The connection was lost. Try again. | error; also covers connection loss |
| exc.title | Exceptions | S-14 h1 |
| s14.title | Exceptions | alias of exc.title |
| exc.loading | Loading exceptions... | loading |
| exc.parcels | Parcels involved | heading |
| exc.step | Step: {step} | step where the count differed |
| exc.step.hub | Hub receipt | step name |
| exc.step.handover | Courier handover | step name |
| exc.step.return | End-of-day return | step name |
| exc.holder | Last held by {holder} | label |
| exc.age | Open for {days} days | oldest first. base form for 2 or more days (W-60) |
| exc.age_one | Open for 1 day | singular |
| exc.age_today | Opened today | for 0 days |
| exc.resolve | Resolve | primary action |
| exc.resolution.title | How was it resolved? | heading |
| exc.resolution.found | Found | choice |
| exc.resolution.confirmed_lost | Confirmed lost | choice |
| exc.resolution.other | Other | choice, needs a note |
| exc.resolution.note | Note | field label |
| exc.resolution.confirm | Save resolution | button |
| exc.conflict | Conflict on parcel {identifier}: {courier_a} and {courier_b} both recorded it. | conflict item (R-028) |
| exc.cash_difference | Cash difference: {courier}, {amount} {currency} | cash difference item |
| exc.lost_count | Confirmed lost this month: {count} | manager sees own office |
| exc.lost_count_office | {office}: {count} | reporting role lists all offices; see flows OPEN |
| exc.override.start | Complete for courier | button on a parcel (R-022) |
| exc.override.reason | Reason for completing without the cash amount | field label |
| exc.override.confirm | Complete with reason | button |
| exc.empty | No open exceptions. New ones appear here when a count differs. | empty state |
| exc.error | The list did not load. Check the connection, then retry. | error |
| exc.retry | Retry | button |
| exc.error.resolution_required | Choose how this was resolved. | refusal text |
| exc.error.note_required | Add a note when you choose Other. | inline error |
| exc.denied | You do not have access to this page. Ask your office manager. | permission-denied |
| courier.list.title | My parcels | S-15 h1 |
| s15.title | My parcels | alias of courier.list.title |
| courier.list.loading | Loading your parcels... | loading |
| courier.list.empty | Nothing assigned yet. Ask your manager. | empty; never shown when load failed |
| courier.list.error | Your list did not load. Check the connection, then retry. | error; never an empty list |
| courier.list.retry | Retry | button |
| courier.online | Online | indicator. max 12 chars |
| courier.offline | Offline. Your list is saved on this phone. | indicator |
| courier.pending | {count} waiting to send | pending count |
| courier.confirm_banner | Confirm parcels received | banner leading to S-20 |
| courier.parcel.status.assigned | Assigned | status |
| courier.parcel.status.out_for_delivery | Out for delivery | status |
| courier.parcel.status.delivered | Delivered | status |
| courier.parcel.status.absent | Absent | status |
| courier.parcel.status.refused | Refused | status |
| courier.parcel.status.wrong_address | Wrong address | status |
| courier.parcel.status.pending_send | Saved on phone | outcome saved offline |
| courier.parcel.done | Done | done mark |
| courier.call | Call {name} | tap-to-call link, own assigned parcels only |
| courier.cashlink | Cash and sync | link to S-19. max 16 chars |
| s16.title | طرودي | S-16 h1 (Arabic) |
| s16.loading | جارٍ تحميل طرودك... | loading |
| s16.empty | لا توجد طرود مسندة إليك بعد. اسأل مدير المكتب. | empty |
| s16.error | تعذّر تحميل قائمتك. تحقق من الاتصال ثم أعد المحاولة. | error |
| s16.retry | إعادة المحاولة | button |
| s16.online | متصل | indicator |
| s16.offline | بلا اتصال. قائمتك محفوظة على هذا الهاتف. | indicator |
| s16.pending | {count} بانتظار الإرسال | pending count |
| s16.confirm_banner | أكّد استلام الطرود | banner |
| s16.status.assigned | مُسند | status |
| s16.status.out_for_delivery | خرج للتسليم | status |
| s16.status.delivered | تم التسليم | status |
| s16.status.absent | غائب | status |
| s16.status.refused | رفض | status |
| s16.status.wrong_address | عنوان خاطئ | status |
| s16.status.pending_send | محفوظ على الهاتف | status |
| s16.done | تم | done mark |
| s16.call | اتصل بـ {name} | phone number itself stays left-to-right |
| s16.cashlink | النقد والإرسال | link to S-19 |
| outcome.title | Parcel outcome | S-17 h1 |
| s17.title | Parcel outcome | alias of outcome.title |
| outcome.parcel | Parcel {identifier} | heading |
| outcome.cod_label | Cash on delivery: {amount} {currency} | shown only for COD |
| outcome.delivered | Delivered | big button. max 20 chars |
| outcome.absent | Recipient absent | big button. max 20 chars |
| outcome.refused | Refused | big button. max 20 chars |
| outcome.wrong_address | Wrong address | big button. max 20 chars |
| outcome.amount | Cash collected ({currency}) | field label |
| outcome.expected | Expected: {amount} {currency} | helper under amount |
| outcome.difference.confirm | The amount differs from expected by {difference}. Confirm it is correct. | warning (R-021) |
| outcome.difference.tick | Yes, I collected {amount} {currency} | confirm step |
| outcome.note | Note (optional) | field label |
| outcome.note.hint | Up to 140 characters | helper; 140 assumed, Q-16 |
| outcome.save | Save outcome | the one primary button. max 16 chars |
| outcome.loading | Saving... | loading |
| outcome.success | Outcome saved. | success |
| outcome.saved_offline | Saved on this phone. It will send when you are online. | offline state; nothing refused |
| outcome.error.choose | Choose one outcome first. | inline error |
| outcome.error.amount_required | Enter the cash you collected. A cash on delivery parcel needs an amount to be delivered. | error |
| outcome.error.difference_unconfirmed | Confirm the different amount before saving. | error |
| outcome.error.closed | This day is closed, so the outcome cannot change. Ask your manager. | error |
| outcome.error.save | Not saved. Try again. Your entries are kept. | error |
| s18.title | نتيجة الطرد | S-18 h1 (Arabic) |
| s18.parcel | الطرد {identifier} | identifier left-to-right |
| s18.cod_label | الدفع عند التسليم: {amount} {currency} | amount left-to-right |
| s18.delivered | تم التسليم | big button |
| s18.absent | المستلم غائب | big button |
| s18.refused | رفض الاستلام | big button |
| s18.wrong_address | العنوان خاطئ | big button |
| s18.amount | المبلغ المحصّل ({currency}) | field label, Western digits (Q-02) |
| s18.expected | المبلغ المطلوب: {amount} {currency} | helper |
| s18.difference.confirm | المبلغ يختلف عن المطلوب بمقدار {difference}. أكّد أنه صحيح. | warning |
| s18.difference.tick | نعم، حصّلت {amount} {currency} | confirm step |
| s18.note | ملاحظة (اختياري) | field label |
| s18.note.hint | حتى 140 حرفًا | helper |
| s18.save | حفظ النتيجة | primary button |
| s18.loading | جارٍ الحفظ... | loading |
| s18.success | تم حفظ النتيجة. | success |
| s18.saved_offline | حُفظت على هذا الهاتف وستُرسل عند عودة الاتصال. | offline state |
| s18.error.choose | اختر نتيجة واحدة أولًا. | inline error |
| s18.error.amount_required | اكتب المبلغ الذي حصّلته. الطرد المدفوع عند التسليم يحتاج إلى مبلغ. | error |
| s18.error.difference_unconfirmed | أكّد المبلغ المختلف قبل الحفظ. | error |
| s18.error.closed | تم إغلاق هذا اليوم ولا يمكن تغيير النتيجة. اسأل مدير المكتب. | error |
| s18.error.save | لم يتم الحفظ. حاول مرة أخرى، فبياناتك محفوظة. | error |
| sync.title | Cash and sync | S-19 h1 |
| s19.title | Cash and sync | alias of sync.title |
| sync.loading | Sending... | loading |
| sync.pending | {count} waiting to send | large count at top |
| sync.online | Online | indicator |
| sync.last | Last sent {time} | label |
| sync.last_never | Nothing sent yet today. | label |
| sync.cash_total | Cash to hand in: {amount} {currency} | total of own delivered parcels |
| sync.outcomes | Outcomes saved: {count} | count |
| sync.handin_note | Your manager records your hand-in. This page shows what to hand in. | helper |
| sync.send | Send now | primary button. max 16 chars |
| sync.offline | Offline. Send now is off until you are online. | offline state; reason given |
| sync.error | Send failed. Your records are kept. Waiting to send stays {count}. Try again. | error |
| sync.success | All sent. Nothing is waiting. | success |
| sync.empty | Nothing recorded yet today. Outcomes you save appear here. | empty state |
| sync.conflict | Kept for your manager. Parcel {identifier} clashed with another record. Nothing was lost. | conflict state |
| receive.title | Confirm parcels received | S-20 h1 |
| s20.title | Confirm parcels received | alias of receive.title |
| receive.loading | Saving... | loading |
| receive.parcel | Parcel {identifier}, {name} | row text |
| receive.tick | Received | tick row label |
| receive.count | {ticked} of {assigned} received | running count |
| receive.confirm | Confirm received | primary button. max 20 chars |
| receive.short_warning | You ticked fewer than assigned. Your manager will be told which parcels are missing. | warning |
| receive.offline | Saved on this phone. It will send when you are online. Parcels stay assigned until then. | offline state |
| receive.error | Not confirmed. Your ticks are kept. Try again. | error |
| app.name | {app_name} | app wordmark and name; the product name is not given (Q-22). Shown in the sign-in header and the page title |
| form.required_legend | Fields marked * are required. | explained once at the top of a form (A11Y-04, A11Y-08) |
| form.required_marker | * | visible marker after a required label |
| form.required_sr | required | read by screen readers after the label; also usable as "(required)" |
| header.signed_in | Signed in as {name} | shared header, S-02 to S-14 |
| courier.back | Back | back control on courier screens S-17, S-19, S-20. max 8 chars |
| signin.required | Both fields are required. | S-01 marker note, explained once (A11Y-04) |
| signin.session_ended.kept | Your typed work is kept. Sign in to carry on. | shown with signin.error.session_ended; name stays filled |
| signin.returning | Signed in. Restoring your screen... | success after a session ended; same user returns to the interrupted screen |
| signin.offline.courier_stored | No connection. Your list is stored on this phone, so you can carry on without signing in again. | courier with a stored list (R-084); phone wording allowed here |
| lookup.back | Back | link from S-02 to the previous screen. max 8 chars |
| lookup.scope | Phone and name searches show parcels of {office} in full. Parcels of other offices show status and holder only. | scope line under the search box; no new policy, same rule as lookup.denied (C-19) |
| lookup.header_label | Find a parcel | label of the header lookup box |
| s03.back | رجوع | Arabic twin of lookup.back |
| s03.scope | ببحث الهاتف أو الاسم تظهر طرود {office} كاملة. أما طرود المكاتب الأخرى فتظهر حالتها ومن بحوزتها فقط. | Arabic twin of lookup.scope |
| s03.header_label | البحث عن طرد | Arabic twin of lookup.header_label |
| s03.matches_one | طرد واحد مطابق | singular of s03.matches |
| register.required_marker | Fields marked * are required. | S-04 marker note, explained once (A11Y-04) |
| register.source.line | Source: {source} | preset line; {source} is Walk-in sender or From the hub |
| register.source.change | Change | small control beside the source line. max 10 chars |
| register.batch.counter | Parcel {n} of {total} in this batch | batch counter |
| register.batch.saved | Saved. {n} of {total} in this batch. | success in batch mode before the next form |
| register.batch.kept | Kept from the previous parcel. You can edit it. | note under sender and zone in batch mode |
| register.save_next | Save and next parcel | primary button in batch mode. max 24 chars |
| register.batch.back | Back to batch | secondary button in batch mode. max 16 chars |
| register.draft.restored | Your earlier entries are back. Check them, then save. | shown when typed data returns after a session end or leaving the page (R-062); no retention time stated |
| parcel.back | Back | link on S-05 to the previous screen. max 8 chars |
| hub.progress | {received} of {expected} received | running count line, announced when it changes |
| hub.closed.summary | {received} of {expected} received. {count} parcels are now waiting to be assigned. | success when counts match; base form for 0 or 2 or more |
| hub.closed.summary_one | {received} of {expected} received. 1 parcel is now waiting to be assigned. | singular |
| hub.closed_one | Batch closed. 1 parcel is waiting to be assigned. | singular of hub.closed |
| hub.exception_created_one | Exception created for 1 parcel. | singular of hub.exception_created |
| hub.exception_id | Exception {exception_id} created. | names the exception on close with exception |
| hub.next_batch | Start next batch | button after success. max 20 chars |
| hub.exception_clerk | Your office manager will see this exception. | clerk sees words only, no link |
| hub.go_assign | Go to assign parcels | manager link after close and in the empty state |
| hub.go_exceptions | Open exceptions | manager link after close with exception |
| handover.desk_confirm | Courier confirms here at the desk | offers the desk tick-off when the phone confirmation has not arrived |
| handover.desk_recorded | Confirmed at the desk | recorded mark on a parcel ticked at the desk |
| handover.next | Hand over to the next courier | button after success. max 30 chars |
| handover.matched.summary | {count} parcels are out for delivery with {courier}. | success summary; base form for 0 or 2 or more |
| handover.matched.summary_one | 1 parcel is out for delivery with {courier}. | singular |
| handover.matched_one | The 1 parcel is out for delivery. | singular of handover.matched |
| handover.short_one | The courier confirmed 1 fewer. The missing parcel is listed below. It stays assigned. | singular of handover.short |
| return.progress | {returned} of {count} returned | running count line, announced when it changes |
| return.confirmed.summary | {returned} of {count} returned. Held by the office. | success |
| return.next | Next courier | button after success. max 16 chars |
| return.go_recon | Go to cash reconciliation | manager link after success |
| return.flag.pending | {count} records not sent from this courier's phone | flag by the courier selector; base form |
| return.flag.pending_one | 1 record not sent from this courier's phone | singular |
| return.unsynced_one | {courier} has 1 record not sent yet. The check waits until it arrives. | singular of return.unsynced |
| assign.selected_count | {count} selected | selection count line that follows every tick; same text for 1 |
| assign.button_one | Assign 1 parcel | singular of assign.button |
| assign.button_zero | Assign parcels | inactive button when nothing is ticked |
| assign.hint_zero | Select at least one parcel to assign. | hint beside the inactive button |
| assign.courier_load | {courier}, {count} today | courier chooser option |
| assign.filter.zone | Filter by zone | filter label |
| assign.filter.cod | Filter by cash on delivery | filter label |
| assign.filter.all | All | filter option. max 8 chars |
| assign.filter.clear | Clear filters | button. max 16 chars |
| assign.success.line | {count} parcels assigned to {courier}, now {total} today. | success line; base form for 0 or 2 or more |
| assign.success.line_one | 1 parcel assigned to {courier}, now {total} today. | singular |
| assign.view_day | View who has what | link to S-11 after success |
| assign.check_hub | Check a hub batch | link in the empty state |
| reassign.success | Moved to {courier}. | success line in the dialog result |
| reassign.counts | {courier_from} now {count_from}. {courier_to} now {count_to}. | both counts after a move |
| dayview.count_one | 1 parcel | singular of dayview.count |
| dayview.split | Delivered {delivered}. Out for delivery {out}. Not delivered {undelivered}. | per courier row |
| dayview.move.success | {identifier} moved to {courier}. | one line after a move |
| dayview.handover_link | Hand over to courier | link to S-07 |
| recon.progress | {done} of {total} hand-ins recorded | progress line |
| recon.progress_one | {done} of 1 hand-in recorded | when the office has one courier |
| recon.totals.short | Short: {amount} {currency} | separate figure, never netted |
| recon.totals.over | Over: {amount} {currency} | separate figure, never netted |
| recon.totals.pending | {count} couriers not yet handed in ({amount} {currency} expected) | pending is not counted as short; base form |
| recon.totals.pending_one | 1 courier not yet handed in ({amount} {currency} expected) | singular |
| recon.status.not_handed_in | Not yet handed in | row status in words; no difference figure |
| recon.close.blocked_list | Blocking items | accessible name of the list of blockers |
| recon.blocker.pending | {count} couriers have not handed in. | blocker for Close day; base form |
| recon.blocker.pending_one | 1 courier has not handed in. | singular |
| recon.blocker.mismatch | {count} couriers are short or over. | blocker; base form |
| recon.blocker.mismatch_one | 1 courier is short or over. | singular |
| recon.blocker.unsynced | {courier} has {count} records not sent. | blocker; base form |
| recon.blocker.unsynced_one | {courier} has 1 record not sent. | singular |
| recon.blocker.no_outcome | {count} parcels have no outcome yet. | blocker; base form |
| recon.blocker.no_outcome_one | 1 parcel has no outcome yet. | singular |
| recon.close.reason_line | Close day is off until the items above are resolved. | reason beside the inactive button |
| recon.close.refused | The day was not closed. Items still block it. Resolve the items listed, then try again. | error when Close day is refused |
| recon.row.field | Cash handed in by {courier} ({currency}) | label of the row field; field starts empty |
| recon.row.save | Save | row button. max 10 chars |
| recon.row.saved | {courier}: {amount} {currency} recorded, {status}. | one line after a row hand-in is saved; {status} from recon.status.* |
| recon.error.invalid | Enter an amount of 0 or more, using digits only. | row inline error |
| recon.error.closed | This day is closed, so hand-ins cannot change. Reopen the day first. | row error when the day is closed |
| recon.reopened | Day reopened. Your reason is recorded. | success |
| recon.progress.pending_note | Not yet handed in is not counted as short. | helper under the totals |
| cash.back | Back to reconciliation | link. max 24 chars |
| cash.next | Next courier to check | link. max 24 chars |
| cash.difference_amount | {amount} {currency} less than cash on delivery | mark on a parcel recorded lower than its amount |
| cash.difference_amount_over | {amount} {currency} more than cash on delivery | mark on a parcel recorded higher than its amount |
| cash.not_handed_in | Not yet handed in | status when no hand-in is recorded; no difference shown |
| exc.resolution.none_selected | Nothing is selected yet. Choose how this was resolved. | helper above the choices; none preselected |
| exc.resolution.saved | Resolved. {identifier} is off the open list. | success line |
| exc.resolution.saved_lost | Resolved as lost. This month's confirmed-lost count is now {count}. | success line when confirmed lost |
| exc.open_list_title | Open exceptions | h2 above the list (A11Y-09) |
| exc.conflict.both_kept | Both records are kept. | line on the sync-conflict card |
| exc.override.title | Complete without the cash amount | card heading for the COD override (R-022) |
| courier.saved_line | Saved on this phone. {count} waiting to send. | one line on S-15 after an outcome or a confirmation |
| courier.done_today | Done today ({count}) | collapsed group heading |
| courier.session.kept | You stay signed in until your records are sent. | note shown while records are pending or the phone is offline (R-084) |
| s16.back | رجوع | Arabic twin of courier.back |
| s16.saved_line | حُفظت على هذا الهاتف. {count} بانتظار الإرسال. | Arabic twin of courier.saved_line |
| s16.done_today | تم اليوم ({count}) | Arabic twin of courier.done_today |
| s16.session.kept | تبقى مسجّل الدخول حتى تُرسل سجلاتك. | Arabic twin of courier.session.kept |
| outcome.use_expected | Use the expected amount | secondary control that fills the amount field visibly. max 30 chars |
| outcome.group_label | Outcome | legend of the outcome group (A11Y-06) |
| outcome.saved_line | Saved on this phone. {count} waiting to send. | success line back on S-15 |
| outcome.back | Back | back control on S-17 |
| s18.use_expected | استخدم المبلغ المطلوب | Arabic twin of outcome.use_expected |
| s18.group_label | النتيجة | Arabic twin of outcome.group_label |
| s18.saved_line | حُفظت على هذا الهاتف. {count} بانتظار الإرسال. | Arabic twin of outcome.saved_line |
| s18.back | رجوع | Arabic twin of outcome.back |
| sync.signout | Sign out | text link. max 16 chars |
| sync.signout.pending_warning | {count} records are still on this phone. They stay here and are sent the next time you sign in. | warning when pending is above 0 |
| sync.signout.confirm | Sign out anyway | button in the warning. max 20 chars |
| sync.signout.cancel | Stay here | button in the warning. max 16 chars |
| sync.cash_so_far | Cash collected so far: {amount} {currency} | equals the manager's expected figure for the same records |
| sync.outcomes_count | Outcomes saved: {count} | count |
| sync.back | Back | back control on S-19 |
| receive.zero_warning | Nothing is ticked. Tick the parcels you hold, then confirm. | shown when confirming with 0 ticked |
| receive.success | You confirmed {ticked} of {assigned}. | line back on S-15 |
| receive.waiting_desk | Some parcels were not confirmed. The office will check them. | shown after a confirm with fewer ticked |
| receive.back | Back | back control on S-20 |
| session.warning.title | Your session is about to end | S-21 modal heading |
| session.warning.body | You will be signed out in {time_left}. Stay signed in to keep working. | live countdown, {time_left} as minutes and seconds; announced politely. Timing from Q-16 |
| session.stay | Stay signed in | primary button. max 20 chars |
| session.signout_now | Sign out now | secondary button. max 20 chars |
| session.extending | One moment... | button text while extending |
| session.extended | You are still signed in. | success, closes the modal; announced politely |
| session.error.extend | Could not extend your session. The connection is down. Your typed data is kept. If the time runs out, sign in again. | error and offline state |
| session.draft_kept | Your typed data is kept. | line in the modal |
| session.ended | You were signed out after {idle_minutes} minutes without activity. | session-ended line; full message is signin.error.session_ended |
