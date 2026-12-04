# 🗺️ خارطة الكود — v3.36.95
> `sha256 41f85625f550c…` · الفهرس الآلي وأرقام أسطر اللوحة بالأقسام أدناه **مولّدة لهذي البصمة** (أُعيد ترقيمها آلياً من v3.36.94 بمطابقة الأسطر — `devtests/tools/map_remap.py`، وأقسام 🪜 مع أسطر محركه) · أرقام أقسام `reinvest.py` تخص ملفه هو (ما تغيّر) · أقسام المحركات بأسطر ملفات المحرك.

## 💎 v3.36.95 — ربح «شبكة عملتين» الكبير حسب «الربح يذهب إلى»
> `p192_pair_big_both` — JS `pairTot` 34610 (الربح الكلي: نصفان ⇒ العملتان · عملة واحدة ⇒ هي · مثل `pairDay` 34604 لليوم) ⇐ نموذج الأشكال `skModel` فرع `pair` 40817 (`M.big` · `M.unit` · `M.big2` · `M.unit2` · `M.lbl` «💎 الربح بالعملتين / بالعملة الرئيسية / بالعملة الثانية» · الدولار كما كان) ⇐ `skBig2` 34612 ⇐ القوالب `skC` 40876 · `skB` 40885 · `skO` 40896 (OKX: عملة بكل سطر) · ⚙ `pairDetails` 34729 «💎 الربح». الحركة `caNumChk` 40484 تعدّ الرقم الأول فقط.
> الفحص: `devtests/pair/ui_pair_card.js` ⑩ (الأشكال الثلاثة · ⚙ · هاتف 390 · الثانية وحدها · الرئيسية وحدها).

## 🏷️ v3.36.94 — تشغيل نسخة جديدة والقديمة تعمل (التحديث)
> `p190_takeover` — `main` 46575 ⇐ المنفذ مشغول ⇒ `_startup_peer` 46547 ⇐ `_port_peer` 46488 (لا ببصمة المحرك وحدها: نبضة هذا المجلد `HEARTBEAT` 23779 حديثة < `HB_FRESH_S` 46468 ⇒ العاملة منه: أقدم ⇒ «take» ⇐ `_kill_port_squatter` 46440 · نفسها أو أحدث ⇒ «same» · بلا نبضة ⇒ «other» مجلد آخر لا يُوقَف أبداً · لا ترد ⇒ «take» كما كان) · `_peer_get` 46479 (`/api/overview` · `/api/app/info` ⇐ رقم نسختها) · `_vtuple` 46471 · رسالة «مجلد آخر» `_peer_note` 46521 (فصحى · `_in_temp` 46510 «من داخل الملف المضغوط») ⇐ `_win_notice` 46534 (ويندوز فقط · ليس مع `--headless`).
> `p191_takeover_bots` — `_boot_army` داخل `main`: `took` ⇒ انتظار `ALIVE_WINDOW` 100 + 1 قبل `start_all_bots` 46225 (القديمة كتبت «stopped» بحالة كل بوت ⇒ `is_alive` 594 «external» 12 ثانية ⇒ كانت تُتخطى وتبقى واقفة) · الإيقاف نفسه `stop_bot` 8334 ⇐ «die» بـ`/api/control`.
> الفحص: `devtests/t_takeover.py` (لوحتان حقيقيتان بعمليتين · المجلد نفسه · مجلد آخر · النسخة نفسها · الأحدث · كلمة مرور 401 · منفذ عالق · البوت يعود · `--old=<ملف أقدم>`).

## 🔀💵 v3.36.93 — شبكة عملتين: «الربح يذهب إلى: الدولار»
> المحرك `devtests/pair/eng/main_pair.py` (`pt = usd`: الرجل الثاني يشتري الكلفة فقط `_pu_left` · الباقي `profit_usd` · `daily_usd` · `swaps[].usd` · `last_trade.usd`) مدمج بـ`_GRIDX_B64`.
> `p188_pair_usd_profit` — الدفتر الدولاري `_pair_usd_book` 1338 (كل بيعة مرة بمعرّفها بيومها · `pair_usd` المقيّد · `pair_gap` ما فات سجل البوت) ⇐ `ledger_tick` 8649 · دفتر العملات `_pair_coin_events` 1326 (بيعة دولار بلا فرق رئيسية لا تُعد) · البطاقة `_pair_snapshot` 1406 (`usd_profit` · `today_usd` · `per_day_usd` · المحفظة بالرئيسية + ربح الدولار) · «🧾 سجل اليوم» `bot_day_events` 15485 ⇐ `trade_log` 15586 (قسم الدولار) · الفحص الذاتي `link_audit` 11606 (📒 الدفتر ⇄ البوتات) · `alltime_view` 15106 · الأرشيف `_gone_archive` 25067 · النشر `_pair_args` 24481 ⇐ `deploy_pair` 24679 (إشعار النشر) · إشعار كل بيعة بفرع grid_pair بـ`notifier_loop` 29418 · `export_md` 1757 · JS `pairU` 34593 · `pairDay` 34604 · `buildPairCard` 34613 · `updPairCard` 34657 · `pairDetails` 34729 · المعاينة `paPlanHtml` 40103 · الأشكال (`M.big` · `M.unit`).
> `p189_pair_usd_tile` — صندوق «💎 الربح (USDT)» بالبطاقة `updPairCard` 34657 يكتب «+2.7500$» (اللافتة تقول USDT · الكامل بـ`title`) فيتسع للهاتف 390.
> الفحص: `devtests/pair/t_dash_usd.py` (الدفتر · العملات · البطاقة · السجل · الفحص الذاتي · الأرشيف · الإشعارات · النشر) · `pair/t_usd` ⑦⑧ (③ بمسار سوق ثابت · `--salt=X` لمسار آخر) · `pair/t_core` ⑰⑱ · `pair/t_cut --pt=usd` · `pair/ui_pair_card` ⑨ (لا صندوق رقم مقصوص على الهاتف).

## 🔀 v3.36.92 — شبكة عملتين: تبديل لم يكتمل (منذ متى ولماذا) + فحص الدولار بين الرجلين
> `p187_pair_stuck_swap` — `_pair_op` 1338 (التبديل الجاري: العمر · النوع · مرات الرفض · ينتظر سعراً) ⇐ `_pair_snapshot` 1348 (`op`) · `PAIR_STUCK_S` 29374 = 900 ث ⇐ `_pair_stuck_tick` 29390 (إشعار واحد + إشعار الاكتمال · يُنادى من فرع grid_pair بـ`notifier_loop` 29418) · العدّ العربي `_ar_cnt` 29377 · `_ar_mins` 29383 · JS `pairOpLate` 34596 · `pairOpTxt` 34597 ⇐ `updPairCard` 34657 · `pairDetails` 34729 · الأشكال (`M.chips` · `M.pl` بـ`pairDay` 34604).
> الفحص: `devtests/pair/t_usd.py` (الدولار من جهة المنصة = الدفاتر · لا ينزل تحت الصفر · كل تبديل صرف ما يقدر · هوية الربح).

## 🔀 v3.36.91 — شبكة عملتين: ربح اليوم حسب «الربح يذهب إلى»
> `p186_pair_two_profits` — `_pair_snapshot` 1338 يحمل `today_other` (من `daily_other`) · JS `pairDay` 34604 (الرئيسية · الثانية · نصفان ⇐ «+0.2 XRP · +0.4 LINK») ⇐ `cmpToday` 33539 (السطر المختصر) · `updPairCard` 34657 (البطاقة) · `pairDetails` 34729 (⚙ التفاصيل).

## 🧹 v3.36.90 — إزالة إعلانات الإدراج والشطب · الإشارات المبكرة = أسواق التوقعات
> `p185_no_listings` — كتلة الإشارات المبكرة أُعيدت بلا إعلانات: `EARLY_FILE` 16214 · `early_fetch_pm` 16230 · `early_build` 16279 (أسواق التوقعات فقط) · `early_tick` 16295 (يحذف `ann` القديمة من الملف · قفزة ⇐ إشعار للحدث في اليوم) · `early_view` 16343 · `early_tape` 16349 · JS `earlyRender` 36800 (قسم واحد 🎲) · `newsMini` 36812 · `_NEWS_T` 15959 بلا موضوع `listing` · لا `early_fetch_ann` ولا `_early_mine` ولا `/api/v5/support/announcements`.

## ⚡🗞️ v3.36.89 — الإشارات المبكرة · الأخبار داخل «📈 شريط الأسعار والأحداث»
> `p184_early` — `EARLY_FILE` 16214 (`Holy_Early.json`) · `_early_mine` 16230 (عملات البوتات + الشريط) · `early_fetch_pm` 16230 (Polymarket كل 30 دقيقة · موضوعاتنا لا رهانات السعر · `pmh` تاريخ كل سوق) · `_early_ago` 16273 · `early_fetch_ann` 16279 (OKX عبر `_okx_pub` · Binance عبر `_http_json` · كل 15 دقيقة · 30 يوماً) · `_early_pair_only` 16315 · `early_build` 16320 · `early_tick` 16295 (من `news_loop` 16204 · قفزة ⇐ إشعار للحدث في اليوم · إعلان يذكر عملتك · الشطب عاجل · الحد والهدوء مشتركان عبر `NEWS_FILE` `sent`) · `early_view` 16343 (`/api/early`) · `early_tape` 16349 · `_news_cfg` 15986 (`early`) · `news_set` 16175 (`early`) · JS `openNews(tab)` 36795 (تبويبان) · `earlyRender` 36800 · `newsMini` 36812 ⇐ `pxaRender` 36358 (مربع بأسفل نافذة الشريط) · زر `newsBtn` أُزيل من الشريط · النافذة «📈 شريط الأسعار والأحداث» · فحص المصادر الحقيقية `ci/early_check.py`.

## 🧭📰🏦🗞️ v3.36.88 — فحص نظام المؤشرات · شريط السوق والأحداث · صناديق ETF · الأخبار المهمة فقط
> `p180_ind_audit` — مكتبة الإشارات `_SG_LIB` (= `ci/sig_check6.py`): `sma` 19767 (مجموع نافذته) · `pivots_prev` 19975 (كتل الساعة من `T`) · `xup` 20015 (التساوي ليس تقاطعاً) · `mirror` يمرّر `T` · `_fc_lc` 19238 (كل 4 شموع على الساعة) · `_no_nan` 28313 ⇐ `Handler._json` 30468 (`allow_nan=False` ثم تنظيف) · `_mac_rows` 18441 (`SG_MLAG + 4`) · `GP_VER` 22156 = 2 · `FC_VER` 18948 = 6 · الفحص `devtests/t_ind_audit.py` · على الأسعار الحقيقية `ci/ind_real_check.py`.
> `p181_tape_events` — `tape_items` 16363 (تنبيهات السوق 24 ساعة · `news_tape` · الخبر الأمريكي القادم · `mkt_view` · ذاكرة 30 ث) ⇐ `indic_view` 16404 (`items`) · `_cal_ar` 17937 · JS `indicSync` 36747 (جمل بدل قراءات العملات) · `tkAgo` 36785 · `tapeTap` 36788 (ضغطة لا سحب ⇒ `openInd`/`openNews`).
> `p182_etf` — `ETF_A` 16982 · `_etf_parse` 16987 · `_mkt_etf` 17014 (كل 3 ساعات · `Holy_Market.json` `etf`) · `_mkt_build` 17133 (صف لكل صندوق خارج الجو العام) · مداخل الدليل `etf_btc/eth/sol`.
> `p183_news` — `NEWS_FEEDS` 15946 · `_news_parse` 16007 (RSS 2.0 · Atom · RDF) · `news_fetch` 16046 (كل 15 دقيقة · 72 ساعة · المواقع العربية العامة بالكريبتو والاقتصاد فقط) · `news_build` 16068 (موضوع + مصدران أو جهة رسمية) · `news_tick` 16113 (إشعار · الحد اليومي · الموضوع كل 6 ساعات · الهدوء · أول تشغيل صامت) · `news_view` 16156 · `news_set` 16175 · `news_tape` 16193 · `news_loop` 16204 · `/api/news` · `news_set` بـ`/api/control` · JS `openNews` 36794 · `newsRender` 36815 · زر `newsBtn` 33268.

## 🖥️💲↔️ v3.36.87 — إشعار واحد للإصدار وإشعار واحد للبوتات · بلا «آخر التداولات» بعد التشغيل · تذكير السعر كل ساعة · اتجاه الشريطين
> `p179_boot_px_dir` — 🖥️ `_BOOT` 23782 (`quiet` = التشغيل + 600 ثم جولة الحارس + `BOOT_QUIET_S` 120) · `boot_quiet` 23786 · `_hb_write` 23791 (النبضة بحقل `v` = الإصدار) · `_boot_notice_inner` 23803 (إشعار واحد: الإصدار · تحدّثت من · بالإصدار نفسه · أول تشغيل · متوقفة كم) · `_graceful_bye` 23825 (إشعار التوقف بالفصحى) · 🤖 `_wd_boot_pass` 8433 (إطلاق المعلَّمة كما كان ثم إشعار واحد «تعمل N من M» · الديمو خارجه · ثم يقصّر الصمت) · `watchdog_loop` 8463 · 🔕 `_TG_QUIET` 28286 (لكل خيط) ⇐ `tg_send` 28324 (يعود بلا إرسال) ⇐ `notifier_loop` 29418 (أول سطر بكل دورة: `_TG_QUIET.on = boot_quiet()` — المؤشرات تتقدم كما هي فلا يعود القديم) · `_feed_number` 7097 (أسطر البوتات الجديدة أثناء الصمت = 0 · `dash|` تبقى جديدة) · 💲 `NOTE_PX_REPEAT` 30225 · `notes_px_tick` 30252 (`px_done` ثم كل ساعة `px_last` حتى `px_off`) · `notes_do` 30086 (`px_off` 30101 · سعر جديد يحذف الثلاثة) · JS `noteCard` 37008 («🔁 وصل السعر — يذكّرك كل ساعة» + زر «🔕 أوقف تذكير السعر») · `notePxOff` 37073 · ↔️ `ticker_cfg` 15759 (`dir`) · `ticker_set` 31059 (`ticker_dir`) · JS `openTicker` 36698 (`tk_dir`) · `tkSave` 36739 · `class Tape` 36842 (`setDir` 36870 · `target`/`kick`/`halt`/`cur`/`glide` بالاتجاه) · `TAPES.p.setDir` 36260 · `TAPES.i.setDir` 36783.

## 💲🗺️ v3.36.86 — تذكير الملاحظة عند سعر · عقدة Earn صغيرة · ⚙️ بلا Earn
> `p178_note_px` — `notes_do` 30086 (`px` · `px_done` · سعر جديد يُعيد التذكير) · `_NOTE_PX_RX` 30223 · `_note_px_parse` 30228 (العملة ⇐ «-USDT» · السعر > 0 · الاتجاه: auto من `_acc_price` الآن · up ⇒ ≥ · down ⇒ ≤ · لا سعر ⇒ يُحدَّد بأول فحص) · `notes_px_tick` 30252 (كل 20 ثانية مع `notes_remind_loop` 30314 · عملة واحدة = طلب سعر عام واحد · مرة واحدة · العنوان وسعر العملة فقط · السجل سطر عام) · JS `noteCard` 37008 («💲 تذكير بالسعر») · `noteEdit` 37033 (`notePxS` · `notePxD` · `notePxP`) · `noteSave` 37068 · 🗺️ `_flow_earn_node` 14721 (`tot_usd`) · `flEarn` 38445 (ثلاثة أسطر بالدولار — العملات في صفحة Earn) · ⚙️ بلا مجموعة «🏦 Earn» (زر 🏦 Earn بالشريط العلوي يفتحه).

## 🔔🕐🏦 v3.36.85 — الإشعارات القديمة لا تعود جديدة · أسطر المحركات بالفصحى · توقيت البرنامج · Earn بكلمات واضحة · Earn كأنه بوت
> `p174_feed_msa` — **السبب:** 🔔 = أحدث 60 سطراً من كل البوتات · حذف بوت يُخرج أسطره ⇒ تدخل أسطر أقدم لبوتات أخرى والصفحة كانت تعدّ كل سطر لم تره جديداً · `_FEED_REG` 7093 · `_feed_number` 7097 (رقم أول ظهور لكل سطر بين **كل** المرشّحين قبل القصّ والإخفاء · `n` · `m` أكبر رقم · `b` تشغيل اللوحة) · `feed_all` 7126 · JS `pollNotif` 33653 (جديد = رقم أكبر مما قيل للصفحة · `NBOOT` · `NMAXN`) · **الفصحى للعرض:** `_ENG_MSA` 7048 · `eng_msa` 7065 (كلمة كاملة · الأطول أولاً) · `history_view` 7075 (`/api/history`) · `last_event` بالكرت — الملف وكل ما يقرؤه (الأرباح · الرقابة · الصحة) بكلمات المحرك · `style_baseline.json` + مفاتيح الجدول.
> `p175_tz` — أول التشغيل: `TZ_FILE` 46 · `tz_posix` 50 (+180 ⇐ «HTZ-3») · `_tz_set` · `_tz_boot` 71 (قبل أي قراءة للوقت · `HOLY_TZ_FILE` · `HOLY_TZ0` للمحركات) · `TZ_ZONES` 7893 (38 منطقة: −12:00 … +14:00 بأنصاف وأرباع الساعات) · `tz_label` · `_tz_old_runners` · `tz_view` 7932 (`DATA.tz`) · `tz_do` 7942 · POST `/api/tz` 30915 · `_ONE_SRC` 7830 (`_tz_follow`: المحرك الذي يعمل يتبع Holy_TZ.txt كل 10 ثوانٍ — لينكس/ماك) · JS `TZS` · `tzBody` 36137 · `tzSave` 36146 · ⚙️ «🕐 التوقيت» · نموذجا الدوري ومسار القيمة «— بتوقيت البرنامج».
> `p176_earn_clear` — `_pk_needs` 27306 (`per`: حصة كل بوت ⇐ `_PK_PER` 27352) · `park_view` 27891 (`per` بكل صف) · JS `parkHtml` 41030 (`.pkper` «🤖 حصة كل بوت») · `pkExample` 41067 (جدول الركن بمثال حقيقي من أكبر حاجة دولار وأرقام المالك) · «🌾 حصاد» بدل «فتات» · «✅ بعته» بدل 🧹 · «❓ كيف تُحسب الأرقام».
> `p177_earn_map` — `_eb_tick` (`days[d]["wc"][محفظة][عملة]`) · `_ct_earn_book` 13830 (يوم انتهى ⇒ مرة واحدة: `earn|محفظة|عملة` بعملتها · `earn_days` · يحترم «بداية جديدة») · `_CT_TL["earn"]` · `_ct_name` («XRP · 🏦 Earn · 👛 W1») · `_flow_earn_wallets` 14704 · `_flow_earn_node` 14721 · `flow_view` 14742 (`earn` لكل محفظة · محفظة Earn بلا بوت لها مسار) · JS `flEarn` 38445 (عقدة «🏦 Earn» بلا خط · الضغط ⇐ `openEarnW`).

## 🏦 v3.36.84 — علامة المنصة بمكانها (المختصر كتابة · الكرت شارة بكل الأشكال) · Earn خانات (خانة لكل محفظة ⇐ صفحتها)
> `p172_compact_ex_text` — السطر المختصر `cmpApply` 33552: اسم المنصة **كتابة فقط** بأول السطر الثاني (`exText` 41025 · `.cm-exn` 32008 — كانت الشارة داخل صندوق عمودي فتمتد بعرض السطر) · الكرت الكامل يحتفظ بالشارة `exBadge` 41026 **وبكل الأشكال**: `skHead` 40870 (ج · ب) و`skO` 40896 (OKX) يرسمان رأسهما بنفسهما ⇐ الشارة بجنب الرمز (`M.ex` من `skModel` · لا شارة للديمو) + قاعدة تمنع خط الرمز من تكبير نص الشارة.
> `p173_earn_tiles` — `_eb_tick` 26758 (ربح كل محفظة وحدها `days[d]["w"][name]` 26794) · `_eb_sums` 26806 (`w`: محفظة واحدة) · `_earn_coins` 26944 (صفوف العملات من محافظ معيّنة) · `_earn_wkey` 27005 (أول 6 أرقام من مفتاح API — فقط حين تتشارك محفظتان منصة) · `_earn_tiles` 27013 (خانة لكل محفظة: ما في Earn · ربح اليوم · الفتات الأخضر · حالة الركن) · `earn_view(now, wallet)` 27032 (`wallets` = الخانات · `wallet` = صفحة محفظة: عملاتها وركنها وحدها) · GET `/api/earn?w=` 30691 · `earn_do` 27997 (🧹 بـ`w` ⇐ تلك المحفظة وحدها) · JS `earnRe` 41082 · `earnTile` 41086 · `openEarn` 41094 (الخانات + الإشعارات + تشغيل الركن ونطاقه) · `openEarnW` 41109 (صفحة المحفظة + «→ كل المحافظ») · `parkHtml(r, part)` 41030 (`cfg` للرئيسية · `rows` لصفحة المحفظة) · `.erws` 33167.

## 🔌 v3.36.83 — طبقة المنصات (البرنامج يتكلم «لغة OKX» ولكل منصة مترجم) · Earn حسب منصة المحفظة · شارة المنصة على الكروت
> `p168_exch_layer` — `ExchangeAdapter` 26206 (المترجم: `pub` · `get` · `post` · `get_on` · `key_test` · `engine_runner` · `features`) · `_ExOKX` 26246 (الكود الأصلي: `_okx_get_raw` · `_okx_post_raw` · `_okx_get_on_raw` · `_okx_key_test` 26384) · `EXCHANGES` 26275 · `ex_register` 26278 (منصة جديدة = سطر) · `ex_get` 26288 · `_ex_keymap` 26304 (مفتاح ⇐ منصة: المحافظ ثم البوتات · كل 30 ثانية) · `ex_for_key` 26334 · `ex_id_of_wallet` 26343 · `ex_id_of_bot` 26347 · **الموجّه** `_okx_get` 26359 · `_okx_post` 26365 · `_okx_get_on` (كل طلب موقّع لمنصة مفتاحه) · `key_test` 26376 (بمنصة المحفظة) · `wallet_op` 25954 (المحفظة تحمل `exchange` · منصة بلا Passphrase يكفيها مفتاحان) · `wallet_keys` 23910 (البوت يرث المنصة) · `_launch_do` 7926 (بوت غير OKX ⇐ مشغّل منصته `engine_runner` مثل مشغّل الديمو · بلا مشغّل ⇐ لا ينطلق) · GET `/api/exchanges` 30689.
> `p169_earn_per_exchange` — `_wallet_earn` 26587 (Earn بمترجم منصة المحفظة · لا يدعم ⇐ `unsupported` بلا طلب) · `ex_spec` 26557 (مواصفة العملة على منصة) · `_earn_key` 26743 (OKX بالعملة وحدها · غيرها «منصة|عملة») · `_earn_wallets` 26851 · `_earn_held`/`_earn_rates_round` 26879 (العائد من منصة كل عملة) · `earn_view` (صف لكل منصة × عملة · `unsup`) · `_pk_wallets` 27121 (منصات تنقل Earn فقط · `ex`) · `_pk_bot_on` 27133 (بوت على نفس المنصة والحساب) · `_pk_needs` 27306 (`eid`) · JS `EXS` 41023 · `exBadge` 41026 (أيقونة المنصة من موقعها وقت العرض + اسمها المختصر).
> `p170_exch_badges` — `"ex"` ببيانات كل بوت (`ex_id_of_bot`) · `_acc_ex` 2176 (منصة المُراكِم = منصة محفظته) · الشارة برؤوس الكروت الخمسة وكرت المُراكِم والسطر المختصر (لا شارة للديمو) · 💰 محفظتي و🔗 الارتباط · اختيار المنصة `nw_ex` 33375 · `nwExFill` 38731 · `exOpt` 38736 (اسم المنصة بقوائم المحافظ بنماذج النشر حين تتعدد).
> `p171_exch_audit` — `ex_keys_ok` 26338 (المفاتيح كاملة حسب المنصة: الرسوم · الرقابة · الأرصدة · المُراكِم · حذف الأوامر) · `_ex_tag` 26352 + `okx_errmsg` 26453 (نص الرفض باسم المنصة التي ردّت) · `_acc_spec` 2276 (`ex`: المُراكِم يبيع بمواصفة منصته) · الرقابة: الأدلة فقط حيث تعطيها المنصة 9352 · بيانات السوق العامة (الأسعار · الإشارات · المؤشرات · التوقعات) تبقى من OKX.

## 💰🏦🅿️ v3.36.82 — كل المحفظة برقم واحد · كرت Earn · ⏰ ذكّرني · الركن التلقائي في Earn المرن
> `p159_wallet_total` — JS `wAll` 41157 · `wAllLine` (الرقم الكبير بـ💰 محفظتي = التداول + Earn المرن + الثابت + التمويل · سطر الأجزاء · «مجموع كل المحافظ») — عرض فقط.
> `p160_earn_card` — `EARN_BOOK_FILE` 26684 (`Holy_EarnBook.json`) · `earn_cfg` · `_eb_tick` 26758 (ربح اليوم = نمو `earnings` بين قراءتين لكل محفظة·قسم·عملة · النقص لا يُحسب · يناديه `_wallet_earn` 26587) · `_eb_day_close` 26823 (إشعار واحد بنهاية اليوم) · `_earn_rates_round` 26879 (العائد الحقيقي من `lending-rate-history` العام — `rate` بالرصيد هو أقل سعر إقراض) · `_earn_apr_check` 26912 (مرة باليوم لكل عملة) · `earn_view` 26944 (الكرت · الفتات الأخضر ≥ 1.5 × minSz و> 2$) · `earn_do` 27997 (الإعدادات · 🧹) · GET `/api/earn` 30691 · POST `/api/earn` 30920 · الزر `bEarn` 33255 · JS `openEarn` 41080 · `earnRow` 41127 · ⚙️ «🏦 Earn والركن التلقائي».
> `p161_note_remind` — `_note_rem_parse` 30170 · `notes_do` 30086 (`rem` · `rem_done`) · `notes_remind_tick` 30188 (العنوان فقط · 🔔 دائماً · `tg_send(nolog=True)` 28324) · `notes_remind_loop` (خيط 45050) · JS `noteRemIn` 37006.
> `p162_earn_park` (+ `p163`…`p166`) — `PARK_FILE` 27066 (`Holy_EarnPark.json`: coins · ops · ev · log · uid · scan) · `park_cfg` 27084 (متوقف افتراضياً · 20/10/30 · الحد 100$) · `_pk_uid_round` 27151 (رقم الحساب لكل مفتاح مرة) · `_pk_future` 27215 (شبكات: دولار تحت + عملات بيع فوق · DCA: ما بقي + دورة كاملة · الدوري · مسار القيمة) · `_pk_needs` 27306 (+ `_gd_free_claims` + المُراكِمات + `_cw_held`) · `park_bill_ours` 27390 (للرقابة) · `_park_cover` 27413 (لمراقبة الدولار 10930 · 11383) · `_pk_free` 27477 (الحر = الكلي − المحجوز) · `_pk_young` 27488 · `_pk_pulled` 27507 · `_pk_step0` 27596 (تحويل بـclientId · شراء/سحب Earn · الرد الضائع من `transfer-state` ثم رصيد التمويل · مهلة الإعادة `t_next`) · `_pk_advance` 27733 · `_pk_wallet` 27750 (القرار من `WDET`+`WEARN` · حركة وحدة لكل محفظة) · `park_tick` 27851 · `park_loop` (خيط 45051) · `park_view` 27891 · `park_do` 27933 · POST `/api/park` 30910 · الرقابة: الحركة معروفة 9519 · سطر «🅿️ ركن Earn» 9568 (`p165`: مرة وحدة) · JS `parkHtml` 41030.

## 🏦📝 v3.36.81 — المحفظة تقرأ Earn والتمويل · الكتم ينحفظ · 📝 الملاحظات
> `p156_wallet_earn` — `WEARN` 26549 · `_earn_px` 26577 · `_wallet_earn` 26587 (قراءة فقط GET: `/finance/savings/balance` · `/finance/staking-defi/orders-active` · `/asset/balances` · كل قسم وحده بقيمته وربحه المتجمّع وعائده · كل دقيقتين · `WEARN_FORCE` من 🔄) · `balances_once` 28042 يناديها لكل محفظة · `settings_payload` 25927 (`earn` تحت المحفظة) · JS `earnHtml` 41140 (تحت حساب التداول في 💰 محفظتي) — **لا يدخل رصيداً حراً لأي بوت ولا أي مجموع ربح ولا أي سطر سجل**.
> `p157_mute_saved` — `TG_MUTED` يُقرأ من `monitor_config.json` («tg_muted») بالسطر 200 · `act == "mute"` 30996 يحفظه · سطر ⚙️ «✈️ تنبيهات تيليغرام» يقول ما يشمله (كل البوتات واللوحة والتطبيق والإشارات والأسعار والسوق — عدا رسالة الاختبار وصورة البطاقة حين تطلبها).
> `p158_notes` — `NOTES_FILE` 30014 (`Holy_Notes.json`) · `NOTES_DIR` (`notes_img/`) · `notes_view` 30032 · `_note_img_put` 30049 (النوع بأول البايتات · الحجم · الاسم يصنعه الخادم) · `note_img_path` 30078 · `notes_do` 30086 (حفظ/تعديل · تثبيت · حذف مع الصور · صورة ملاحظة ثانية ما تنأخذ) · GET `/api/notes` و`/note_img/<اسم>` 30687 (بعد فحص الجلسة) · POST `/api/notes` 30925 (قبل سطر السجل — لا يُكتب بالسجلات) · الزر `bNotes` 33257 (بين 🛡️ و🗄️) · JS `openNotes` 37021 · `noteEdit` 37033 · `noteShrink` 37058 (تصغير ≤ 1600 بكسل JPEG بالصفحة).

## 🔢 v3.36.80 — «شبكة عملتين»: عدد المستويات فوق وتحت بيد المالك · يتوقف عند آخر مستوى تكفيه العملة أو حد المنصة
> `p155_pair_levels` — `_pair_args` 24481 (`up_max` / `dn_max` · الكميات اختيارية: فارغ = بلا حد) · `pair_plan` 24523 (فوق: حتى العدد · بقدر الكمية · ويتوقف حين يصغر المستوى عن 1.5 × أدنى حجم — **بلا رفض** · تحت: حتى العدد · بقدر الرئيسية · لا تصفير من فوق إلا بملاحظة · `notes` تقول أين يتوقف ولماذا) · `deploy_pair` 24679 (الحر لا يكفي ⇐ `short` 24698: يُعاد الحساب على الحر ويتوقف عند آخر مستوى يكفيه — كان يرفض · ولا مستوى ⇐ يرفض بالأرقام) · `redeploy_info` فرع «pair» 25254 (`up_max`/`dn_max`) · `openDeployPair` 40060 (حقلا «⬇️/⬆️ عدد المستويات (الأقصى)») · `paBody` 40092 · `paPlanHtml` 40103 (`.pa_note` 40108) · `TUT.grid_pair` 34003 (خطوة «عدد المستويات» + «هل فيه خسارة؟»).

## 🔀 v3.36.79 — «شبكة عملتين»: عملة رئيسية مثل الدولار وعملة ثانية تتداول على سعرها بها عبر USDT · محرك منفصل · البطاقة · الديمو برجلين
> **المحرك الجديد ملف منفصل** `devtests/pair/eng/main_pair.py` (`main.py` و`dca.py` ما تغيّروا) — مضمّن `_GRIDX_B64` 40881 · `GRIDX_SRC` 41057 · `engine_for` 42496 (grid_pair ⇒ main.py من GRIDX) · `_BOT_KINDS["grid_pair"]` (fam «pair» · cur «coin») · `_NONGRID`.
> `p146_pair_core` + `p147_pair_coinbooks` — `_pair_parts` 1265 · `_pair_coin_events` 1271 (معرّف `pair:<t×10>:<j>`) · `_pair_snapshot` 1283 (أقرب 30 مستوى لكل جهة · البيعات · `bf`/`sc`/`pb`/`ps` — p152) · `bot_snapshot` (اليوم من `daily` · حقل `pair`) · `_gd_free_claims` 8972 (الرئيسية · الثانية · USDT المحجوز · قبل الولادة من الإعداد) · `price_loop` 28271 (`PX[الزوج] = PX[الثانية] ÷ PX[الرئيسية]`) · `coin_ledger_tick` المصدر الرابع «pair» 13624 · `ledger_tick` يتخطاه (دفتر الدولار).
> `p148_pair_notices` — `notifier_loop` 29468 (رسالة لكل بيعة بالرئيسية عبر `last_trade.n`) · `reconcile` و`alltime_view` يتخطونه · `export_md` بالرئيسية · `_gone_archive`/`archive_view` ربحه عملة.
> `p149_pair_deploy` — `PAIR_MAX_LV`… 24475 · `_pair_args` 24481 · `_pair_min_step` 24518 (≈ 1.2%) · `pair_plan` 24523 (= معادلة `_born` بالمحرك · ربح الدورة بالعمولات الأربع وفرق السعر) · `_pair_taken` 24600 (واحد لكل زوج · الديمو منفصل) · `_pair_free` 24612 · `deploy_pair` 24679 · `/api/pair_plan` 31107 · `/api/deploy_pair` 31109.
> `p150_pair_usdhold` — `_gd_gather` 9127 (`pair_hold` تحت USDT) · `_cw_low` و`_tp_budget` يطرحونه (ولا بوت ياخذ دولاره).
> `p151_pair_form` — زر «🔀 شبكة عملتين» · `openDeployPair` 40060 · `paBody` 40092 · `paPlan` 40098 · `paPlanHtml` 40103 · `TUT.grid_pair` 34003 · `TUT_SETS.pair`.
> `p152_pair_card` — `pairMN` 34588 · `buildPairCard` 34613 · `updPairCard` 34657 · `pairPause` 34705 (الاستئناف يسأل أول) · `pairLevels` 34716 · `pairDetails` 34729 · `skKind` «pair» + فرع `skModel` 40817 · `cmpToday`/`cmpState` · القوائم (`CMP_T` · `CMP_RGB` · `BT_LBL` · `flIco` · `gtLabel` · `_FREE_T` · `_PV_TYPE_ALL` · `_WD_E` · `ico` · `_RD_FORM` «pair» + `redeploy_info` + `rdOpen`) · `_pv_cfg_txt` · خارج `calcFund` ومقارنة الدولار · `_control_do` 25561 (⏸/▶️ بالنسبة عبر `_pair_pause` 25295 · أزرار الشبكي مرفوضة) · `_pair_del_wait` 25328 + `delete_bot` 25351 + `delete_purge` 45339 (لا حذف وتبديله بالطريق).
> `p153_pair_demo` — `_DEMO_PAIR_TAIL` 7385 (`_PairPaper`: رجلان كلٌّ `_BtEx` نفسه بمحفظة مشتركة · `_pair_route` بالـinstId · `_pair_fakes` · `_feed_loop` للرجلين) · `demo_runner_src(pair)` 7660 · `_demo_write_runner(d, pair)` 7776 · `_launch_do` (المشغّل برجلين لـgrid_pair) · `_demo_bal` يتخطى محفظته · `deploy_demo_pair` 24632 · `paDemo` 40096.
> `p154_pair_nopending` — `balances_once` 28067 (لا سؤال عن أوامر «SOL-XRP» — لا زوج بالمنصة).

## 🎯 v3.36.78 — الإشارة الصحيحة (فحص 18): الساعة على الأربع التالية · الأربع ساعات ويّا 🤝 حال السوق · اليوم كما هو · 📏 مسار كل إشارة
> `p144_engine_options` (+ `p144_engine_v2.txt`) — `GP_P` (+ h · win · help · grade) · `GP_TPX` 22112 · `_GPdq` 22114 · `_gp_keys` 22191 (+ combo 2 الصارمة · «عضو + مساعد» st) · `_gp_outs` 22225 (h · «tp») · `_gp_pb` 22265 (العادي بالجهتين) · `_gp_states` 22273 (S-comp · S-brd · S-btc) · `_gp_svol` 22318 (S-vol) · `gp_walk` 22331 (h · win بنافذة للنتائج والعادي · combo · help + S · `path` · `U2`) · `_gp_path` 22470 · `gp_pathst` 22481 · `gp_pack` 22503 (+ «U2» · «px» · «px1») · `gp_build` 22588 (`_gp_states` للمساعدين) · `gp_now` 22621 (+ cdb · المساعدون بالحي).
> `p145_right_signal` — `GP_PF` 22113 (`1H` h 4 · `4H` help + combo 2 · `1D` كما هو) · `gp_build` (قاعدة كل إطار `pf`) · `gp_now` (قاعدة بناء الحزمة) · `gp_proven` 22703 (+ متوسط الحركة > 0 لمجاميع الجهة) · `gp_hz` 22712 (المدة بالكلام) · `_gp_pxln` 22720 (سطر المسار) · `_gp_facts` 22725 (المدة الحقيقية · المسار · الشرط) · `gp_coin_now` 22774 · `gp_view` 22792 (+ «hz» · «helpers» · أسماء المساعدين) · `GP_NM` 21415 (+ S-comp · S-brd · S-btc · S-vol) · `gpG` 36389 · `gpCell` 36391 (المسار تحت النسبة · ✅ بالشرط نفسه) · `gpDet` 36402 (⏳ المدة · 🤝) · `gpTab` 36418 (سطر شرح المدة) · `.gp-px` 32726 · `APP_VERSION` 3.36.78.
> الفحص: `devtests/t_groups.py` (36 — ⑰) · `ui_sig` (35 + 5) · `ci/sig_check18.py` (كل خيار على الأسعار الحقيقية — HANDOFF §٧ر١٦٥).

## 🧩 v3.36.77 — المؤشرات من جديد: مجاميع للعملة وللسوق · 🏦 بيانات العقود · 🇺🇸 كوينبيس · 💵 العملات المستقرة · 🗓️ الأخبار الأمريكية · 🧹 الجداول والميل انشالوا
> `p138_group_engine` — **🧩 المحرّك**: `GP_FR` 22106 · `GP_FRN` 22107 · `GP_HIST` 22108 (ساعة 2160 · 4 ساعات 3000 · يوم 2600) · `GP_MV` 22109 · `GP_BIGX` 22110 · `GP_P` 22111 (dmin 30 · lift 5% · gap 2% · cap 2 · combo) · `GP_SAY` 22115 (📲 للمجموعة المثبتة: ≥ العادي + 3% على 30) · `GP_ONE` 22116 · `GP_JOBS` 22117 (dir · big · rs) · `GP_GROUPS` 22122 (🪙 8 · 🌐 7: القسم · الأيقونة · الاسم · الشغل · ما يقوله الإشعار · fam/add/no · المستوى) · `GP_SECN` 22153 · `GP_MKTWIDE` 22154 · `GP_FILE` 22155 (`Holy_Groups.json`) · `GP_VER` 22156 · `_gp_codes` 22159 · `gp_members` 22170 · `_gp_fires` 22179 · `_gp_keys` 22191 (المؤشرات + التوليفات — نفسها للتاريخ وللحي) · `_gp_med` 22215 · `_gp_outs` 22225 (نتيجة كل شمعة لكل شغل) · `_gp_pb` 22265 (العادي) · `gp_walk` 22273 (بترتيب الزمن · الأبطال · ما كان سيصل) · `gp_score` 22491 · `gp_pack` 22503 · `_gp_surge` 22533 · `_gp_wide` 22542 (🌊 🚀 📊 🧭 على التاريخ أو آخر الشموع) · `gp_build` 22588 (البناء اليومي بالعامل) · `gp_now` 22621 (الفحص الحي).
> `p139_groups_wired` — `SG_N` 20396 (الساعة 2160) · `sg_scan_calc` 20890 (آخر الشموع · `_gp_wide` · `build` ⇒ `gp_build` · `gpn` ⇒ `gp_now`) · `sg_tick` 21328 (`_gp_need` · `Holy_Groups.json` · `st["gpn"]` · يمسح `Holy_Board.json`) · `GP_NM` 21415 (الأسماء المحايدة — بدل `SB_ROWS` · + P-fund) · `AN_TY` 21785 (بلا «tend») · `_an_facts` 21966 (بلا الميل) · `an_feed` 22045 (+ `_gp_facts` · `dup` لكل إشعار) · `AN_TY.update` 22658 (نوع `g_<المجموعة>` لكل مجموعة) · `GP_DUP` 22659 · `gp_load` 22663 · `_gp_need` 22675 · `gp_name` 22683 · `_gp_grp` 22693 · `_gp_best` 22697 · `gp_proven` 22703 · `_gp_facts` 22725 (النص · عملاتك بس · السوق · 📲 للمثبتة) · `gp_recs` 22764 (⚙️) · `gp_coin_now` 22774 (🔮) · `gp_view` 22792 (`/api/groups`) · `sg_view` 22823 (+ `gpr` · `frs`) · `fc_api` 19729 (`gp`) · **انشال:** `SB_*` · `_sb_*` · `sb_feed` · `sb_view` · `sb_off` · `/api/board` · `TD_P` · `td_walk` · `td_score` · `td_prep` · `td_pack`.
> `p140_groups_tab` — `.gp-secs` … 32722 (CSS بمتغيرات المظهر) · `GPV` 36383 · `gpLoad` · `gpSec` · `gpCoin` · `gpNm` · `gpG` · `gpRec` · `gpCell` 36391 · `gpNow` 36398 · `gpDet` 36402 · `gpCard` 36410 · `gpTab` 36418 (🪙 العملات · 🌐 السوق) · `sgCfg` 36481 (🔴 · 🪙 المجاميع بنسبها · 🪙 الحقائق · 🌐 المجاميع · 🌐 الحقائق) · `fcGp` 36562 (🔮 سطر 🧩) · **انشال:** `sbLoad` · `sbTable` · `sbRow` · `sbCell` · `fcTdTop` · `fcTd` وCSS `.sb-*` (بقى `.sb-tabs` · `.sb-top`).
> `p141_pro_no_lookahead` — `SG_PLAG` 20402 (قراءة العقود بعد يومها) · `_sg_ctx` (مفاتيح العقود + `SG_PLAG`).
> `p142_new_data` — `PRO_EVERY` (+ oi · top · fund · basis · cbp · stb) · `pro_tick` (كل عملات المجاميع) · `_pro_q` 17665 · `_pro_top_sig` 17671 · `_pro_fund_sig` 17677 · `_pro_basis_sig` 17683 · `_pro_oi_sig` 17689 · `_mkt_cbp_sig` 17701 · `_mkt_stb_sig` 17707 · `_SG_PSF` 17718 · `_SG_MSF` 17720 · `_sg_oi_px` 17723 · `_sg_mkt2` 17737 (العلاوة مقابل إغلاق OKX · المستقرة · مواعيد الأخبار) · `_sg_cal_ev` 17756 (M-cal) · `_pro_page` 17983 · `_pro_rubik` 18001 · `_pro_oi` 18028 · `_pro_top` 18033 · `_pro_fund` 18038 · `_pro_basis` 18067 · `_pro_cbp` 18099 · `_pro_stb` 18130 · `_SG_XNM` (+ P-oi · P-top · P-basis · M-cbp · M-stb · M-cal) · `_sg_mkt` (+ `cdb`) · `_an_newdata` 21827 (أسطر 📈) · `_cal_facts` 21863 (🗓️ قبل نص ساعة) · `AN_TY["cal"]` · `p143_version_words` — `APP_VERSION` 3.36.77 · نص التجربة و⚙️ واللوحة المصغرة.
> الفحص: `devtests/t_groups.py` (31) · `t_newdata.py` (19) · `t_market` (32) · `t_plain` (14) · `ui_sig` (35 + 5) · `ci/sig_check16.py` (المجاميع على الأسعار الحقيقية) · `ci/sig_check17.py` (البيانات الجديدة) — HANDOFF §٧ر١٦٤.

## 🔔 v3.36.76 — الإشعارات منظّمة · 🎯 الميل اليومي · 🔮 على نفس الأساس · 🧹 كود المحلل القديم انشال
> `p131_tendency_engine` — **🎯 الميل اليومي**: `TD_P` 22100 (dmin 50 · up 0.60 · dn 0.52 · dec 1.0 · cap 2 · k 1 · mv 0.002 — فحص 15 ثبّتها) · `_td_fires` 22159 (قاعدة الجداول: الجهتان معاً ⇒ لا شيء) · `_td_fam` · `td_walk` 22215 (بترتيب الزمن: سجل كل صف للعملات معاً · الأبطال بما عُرف وقتها · فجوة الأمان · بطلان من كل أسرة · ميل العملة وحكمه) · `td_score` 22491 · `td_prep` 22503 (كل عملة بكامل تاريخها اليومي — يستعمله ci/sig_check15.py) · `td_pack` 22533 · `sg_scan_calc` 20890 (اليومي بكامل تاريخه ⇒ «td»).
> `p132_grade_move` — `SB_MV` 21429 = 0.2% · `_sb_grade` 21586 (أصغر منها لا يُحسب) · `p133_poc_hourly` — `_an_levels` 21569 (`h1`: 720 شمعة ساعة · السعر النموذجي × الحجم · 40 خانة).
> `p134_notify_cards` — `AN_TY` 21785 (14 نوعاً: الأيقونة · الاسم · المجموعة urgent/coin/mkt · المستوى الافتراضي) · `AN_LV` · `AN_DUP` (bstorm 6 س · wave/surge 12 س) · `AN_COOL` 6 س · `_an_lv_cfg` 21018 (an_lv · القديم an_types) · `_an_mv`/`_an_mine_mv` 21951 · `_an_facts` 21966 (سطور البطاقات · 🎯 · 🪙 · 🔴 🌊 🚀 ⚡) · `an_feed` 22045 (`A["td"]` · سطر 🔮 الغد) · `_sg_deliver` 21169 (المستويات · الطارئ يوقف البطاقات · بطاقة لكل عملة · `st["cool"]` · الحد 12 · الهدوء) · `_sg_flush` 21239 · الصفحة: `sgCfg` 36481 (📲 · 👁 · ⛔ لكل نوع) · `anLog` 36475 (وصلك/بالنافذة/…) · `.an-ty`/`.an-seg`/`.an-tag` 32718.
> `p135_cleanup_catalog` — انشال: `sg_build` · `_sg_search` · `_sg_compass_hist` · `sg_catlist` · `sg_record` · `sg_rebuild` · `sg_est`/`sg_estimate` · `sg_fc` · `_sg_process` · `_sg_analyst` · `_sg_rec` … (39 دالة · 20 ثابتاً · 12 دالة صفحة) · `sg_cfg` 21025 (on · coins · cap 12 · quiet · ch · alv) · `sg_set` 21060 · `sg_view` 22823 · `sg_api` 22850 · `sg_tick` 21328 (بلا دليل · ينظّف بقايا الحالة وcatalog.json مرة).
> `p136_fc_same_basis` — `fc_api` 19729 (`an` · `rec` · `hz2` · `td`) · `fcTdTop` 36562 · `fcTd` 36567 · `fcRng` 36566 · `fcRender` 36570 · `.fc-tdt`/`.fc-td` 32719 · `p137_range_month` — `AN_HZ` 21802 (+ «1m» · «3m») · `AN_WIN` 21804 (90 شمعة) · `_an_range` 21809 · `_an_issue` 21933 (الشهر يوم 1 · الأشهر الثلاثة يناير/أبريل/يوليو/أكتوبر).
> الفحص: `devtests/t_tendency.py` (11) · `t_market` (33) · `t_board` (26) · `t_sigs` (26 — الحي فقط) · `ui_sig` (36 + 5) · `ci/sig_check15.py` (الميل والمدى — HANDOFF §٧ر١٦٣).

## 📈 v3.36.75 — السوق: الآن والمتوقع (المحلل من الصفر كخبير تداول · بعد فحصي 13 و14)
> `p130_market_now` — **🔎 الحاضر** (بعامل الفحص): `AN_TREND` 21504 · `_an_ema` 21507 · `_an_sd` · `_an_lr` · `_an_trend_seq` 21526 (صاعد/نازل/عرضي يتأكد بيومين) · `_an_since` · `_an_volstate` 21558 (تذبذب 30 يوم مقابل السنة: هادئ < 25 · هائج > 75) · `_an_levels` 21569 (قمم وقيعان 30 يوم + منطقة أكثر تداول) · `_an_rsi` · `_an_coin` 21618 (سطور العملة: الاتجاه · القصير · مقابل البيتكوين وترتيبها · التذبذب · الحجم ×24 ساعة/معدل 20 يوم · الدعم والمقاومة · السيولة · التشبّع) · `an_present` 21700 (السوق: البيتكوين · كم فوق متوسط 50 · موسم البيتكوين/البديلة · الحركة · المزاج · أكثر حركة) · `sg_scan_calc` 20890 يرجّع `"an"` (`an_scan`).
> **🔮 المدى وسجله**: `AN_TY` 21785 (العشرة: trend · rs · vol · lvl · out · ad للعملة · mtrend · storm · wave · fng للسوق) · `AN_FILE` (`Holy_Market.json`) · `AN_HZ` 21802 (4h ⇐ `c1`×√4 · 1d ⇐ `c4`×√6 · 1w ⇐ `c`×√7) · `AN_Z` 1.2816 · `_an_range` 21809 · `an_scan` 21889 · `_an_load` 21899 · `_an_grade` 21909 (بنهايته من إغلاقات الساعة · البيتكوين وحده `btc_*` · 3 أيام بلا شمعة ⇒ ينشال) · `_an_issue` 21933 (بإغلاق إطاره بس · 1w يوم الاثنين) · `_an_facts` 21951 (ما تغيّر · كل نوع بزره · الكسر من `lvd` = مستويات إغلاق أمس) · `an_feed` 22045 (يحفظ · يحكم · يصدر · `lvd` بإغلاق اليوم · مرة كل 20 ساعة) · `an_view` 22083 ⇐ `/api/market` 30633.
> **الجولة والتسليم**: `sg_tick` 21328 (`build_now = False` — الدليل القديم ما ينبني · `an_feed` بدل إشعارات المحلل) · `sg_cfg` 21025 (`cap` 12 داخلي · `sum` None · `atypes` من `an_types`) · `sg_set` 21060 (`atypes` + رسائل «📈 تنبيهات السوق») · `_sg_deliver` 21169 («📈 السوق — تنبيهات جديدة» · «🔕 وصلت حد تنبيهات السوق اليوم») · `_sg_flush` 21239 («🌙 تنبيهات السوق أثناء ساعات الهدوء»).
> **الصفحة**: `.an-card` 32712 (+ `.an-l` · `.an-rng` · `.an-rr` · `.an-mv`) · `openInd` 36362 («📈 السوق — الآن والمتوقع» · `now`⇒🪙 · `an`⇒🌐 · `cat`⇒📋) · `sgTab` 36372 · `ANV`/`ANO` 36447 · `anLoad` 36448 · `anLines` · `anRng` 36451 · `anHelp` 36454 · `anMkt` 36460 · `anCoin` 36467 · `anCoins` 36471 · `anLog` 36475 · `sgSet` 36480 · `sgCfg` 36481 (🪙 عملاتك · 🌐 السوق كله · العملات · الهدوء · القناة) · `sgRender` 36507 (🌐 · 🪙 · 📋 · 📜 · ⚙️) · `sgFcTop` 36512 («📈 السوق الآن» بـ🔮) · `sgFcAn`/`sgFc`/`fcAn` ترجّع فاضي · `sgMini` 36513 (لوحة الشريط) · `holyGoNow` 38167 (`sig` ⇒ 🪙) · انشالت: `sgAn` · `sgCatUI` · `sgCat` · `sgLog` · `sgEst` · `sgRecDl` · `sgRow` · `sgHead` · `SGCOMP` · **ميت للإصدار B**: `_sg_build` · `sg_catlist` · `sg_fc` · `/api/signals_cat`.
> الفحص: `devtests/t_market.py` (20) · `ui_sig` (انكتب من جديد — 35 + 5) · `ci/sig_check13.py` · `ci/sig_check14.py` (الدليل — HANDOFF §٧ر١٦٢).

## ⏳ v3.36.74 — وقف الشراء المؤقت: العدد يلحق السعر
> `p129_tp_follow` — `_tp_split` 11043 (الفايتة ≥ السعر · والتي تحته) · سجل الرقابة بـ`_cash_watch` 11347 (`n` الفايتة · `w` تنتظر · `k` يغطيه الدولار) · `_cw_card` 11476 (+`w`) · `_tp_open` 11294 (`na` · `nw` · `ka` · `kw` · الرسائل) · الصفحة: `accChipsOf` 34337 (⏳ و📦 من `accx` الحي للمؤقت) · `tempOpen` 34325 (الفايتة · والتي تنتظر).
> الفحص: `devtests/t_temp_follow.py` (♾️ ➕ 🎚️ بقصة SUI).

## 📋 v3.36.73 — جداول المؤشرات (السوق · كل عملة) · كل صف يتنبأ ويُحكم من الصفر
> `p127_board_engine` — الإطارات: `SG_BAR` 20392 (+ «1H» = `c1` · `SG_SEC`/`SG_LK`/`SG_HZ`/`SG_N` 720/`SG_MIN`/`SG_FN`/`SG_NST_AGE` بالساعة) · `_fc_cache` (خطوة الساعة) · `_sg_events`/`_sg_extra` بـ`dx` (لا `F-` على الساعة) · الفحص `sg_scan_calc` يحسب `SB_FR` ويرجّع «e1» 20933 (ما انطلق على الشمعة نفسها) + `_sb_surge`/`_sb_wide` · `sg_tick`: `due` بعلامتين (`b_` للجداول كل شمعة · `t_` للمحلل حين يجهز دليله — 21387) · `sb_feed` بعد كل فحص 21391 · المحلل يأخذ 4H و1D بس · الجلب الجزئي ما يمحو ⚠️.
> الجداول: `SB_FR` 21423 · `SB_FRN` · `SB_FILE` (`Holy_Board.json`) · `SB_MKT` «MKT» · `SB_ALL` «*» · `SB_MINN` 10 · `SB_ONE` · `SB_ROWS` 21431 (70 صفاً — الرقم ثابت · اسم محايد) · `SB_NUM`/`SB_NM` · `SB_COMBOS` 21509 (101+ — فاضية لحد فحص 13) · `_sb_load` 21513 · `_sb_surge` 21523 (🚀) · `_sb_wide` 21532 (🌊 الساعة · 📊 عدد العملات بتخلّف · 🧭 البوصلة) · `_sb_count` 21576 ([✅ · ❌ · أيام مختلفة · آخر يوم]) · `_sb_grade` 21586 (الشمعة الجاية من نفس الإطار · ما تحرك ⇒ ما ينحسب · قديم ينشال) · `_sb_fired` 21618 (المؤشرات + التوليفات: الاتفاق يبدأ الآن) · `sb_feed` 21641 · `sb_view` 21675 (`/api/board?s=` 30631) · `sb_off` 21699 (`act == "sb_off"` 31077) · قراءات جديدة بـ`_SG_XNM` 20524 (`W-surge` · `W-breadth` · `W-comp`).
> `p128_board_page` — تبويب «🎯 المؤشرات»: `SBV`/`SBS`/`SBSORT`/`SBO` 36383 · `sbLoad` 36384 (كل دقيقة) · `sbOff` · `sbSort` · `sbScore` 36390 (ويلسون لمن له ≥ 10) · `sbCell` 36392 · `sbRow` 36399 · `sbTable` 36405 (🌐 السوق + عملاتك · ⭐ · 🧪 قيد الاختبار · ⏸ موقوفة · «📊 اتجاه المؤشرات الآن» للعملة) · `sgInd` 36441 · CSS `.sb-*` 32721 · انشالت `sgIndCoin`/`sgIndRow`/`sgIndTen`.
> الفحص: `devtests/t_board.py` (26) · `ui_sig` (الجداول بالمتصفح) · `ci/sig_check13.py` (الجداول بالماضي · التوليفات · وقت التنبيه).

## 🖥️ v3.36.72 — ويدجت الحاسوب (نفس ويدجتي الموبايل) · برنامج ويندوز 2.1
> `p123_desktop_widgets` — `WIDGET_PAGE` 28665 (صفحة `/widget?k=bots|px` بلا بيانات: canvas ينقل `WidgetArt.render`/`renderPx` من التطبيق 2.3 · المفتاح من `#d=` ⇒ ترويسة `X-Holy-Device` لـ`/api/app/widget` · وإلا `/api/widget` بـ`X-Dash-Pin` · كل 60 ث · الضغط يفتح `holy_main`) · الطريق `/widget` 30569 (قبل حارس الدخول) · `/api/widget` 30627 (بعد الدخول والـPIN = `app_widget_view`) · الصفحة: `winWgSec` 38368 (💻 «🖥️ ويدجت سطح المكتب» / «🖥️ ويدجت لأي حاسوب») · `winHw` 38375 (`hw:bots` · `hw:px` · `hw:top` · `hw:state`) · `wgSync` 38376 · `wgPop` 38377.
> `p124_win_hello` · `p125_win_hello_diag` — `winHello` 38303 (يعاد بـ4.2 و8 ث بعد شاشة الافتتاح · «hello-fail …» يقول ليش · `#top .brand` · `#top`) · `p126_winold_21` — `winOldBar` 38323 (`cur<2`: التنزيل لبرنامج 1.x بس · 2.0 بلا WebView2 ⇒ نصّب WebView2).
> البرنامج المدمج: `WIN_EXE_CODE` 45510 = 6 · `WIN_EXE_NAME` 45511 = "2.1" (`windows/embed.py`) · المصدر `windows/holy_win.c` 2.1.0 (build 210): صنف «HolyWidget» (WS_POPUP|WS_THICKFRAME · أداة بلا شريط مهام · زوايا 20 · الحافة 7 · `wg_bots`/`wg_px`/`wg_bots_on`/`wg_px_on`/`wg_top` بـholy.ini · قائمة الأيقونة · `--widget=bots|px` · `ensure_env` بيئة WebView2 وحدة) · فحص ويندوز `ci/win_check.ps1` 7b.
> الفحص: `devtests/t_desktop_widget.py` (17) · `ci/sig_check12.py` يقارن الفلترين (النتائج بـHANDOFF §٧ر١٥٩).

## 🎯 v3.36.71 — المؤشرات بكلام واضح · تبويب واحد · إعداد واحد · 🔮 على نفس المؤشرات
> `p121_plain_indicators` — **الجدول الواحد**: `_SG_NM` 20409 (الأنظمة الـ36: اسم الصعود · اسم الهبوط · معنى كل جهة — الفني من `SYS`) · `_SG_XNM` 20483 (الباقي: الأسرة · الاسمين · المعنيين · الفني — العشرة `O-*` · `F-*` · `X-*` · `W-crash` · `M-*` · `P-*` · `P-fund` لـ🔮) · `SG_GRP` 20573 (7 أسر: المفتاح · الأيقونة · الاسم · ماذا تقيس) · `_sg_plain` 20598 (رمز ⇒ أسرة العرض · الاسمين · المعنيين · الفني — `P-*` ⇒ «pro») · `sg_plain_all` 20612 (للنافذة · محفوظ بـ`_SG["plain"]`) · `_sg_meta` يأخذ الأسماء من الجدول ⇒ `_sg_name` = الجدول بكل مكان.
> **إعداد واحد**: `SG_MINC` 21016 = 15 · `SG_RNDC` = True (ثابتين — `sg_cfg` 21025 يتجاهل `sg_min`/`sg_rnd` القديمة · `sg_set` و`_sg_cfg_merge` ما يقبلونها) · `sg_view` 22823 يرجّع `plain` + `grp` (قبل بناء السجل أيضاً) والإشارات المفردة النشطة كلها (+ 60 مجموعة) · بحث `sg_catlist` يلقى الفني والمعنى.
> **الصفحة**: التبويبات (`sgRender` 36507): 🧠 المحلل · 🎯 المؤشرات · 📚 المجموعات · 📜 السجل · ⚙️ الإشعارات — `sgIndLoad` 36373 (معدل العشرة `/api/indicators`) · `sgPl` 36375 · `sgIndAvg` 36376 («📊 اتجاه المؤشرات الآن» — وصف لا توقع) · `sgIndRow` 36381 (إشارة نشطة: الاسم · المعنى · «صدق … من …» · العشوائي · الفني صغير) · `sgIndTen` 36386 (أحد العشرة بحاله الآن) · `sgIndCoin` 36391 (البطاقة: المعدل · «نشطة الآن» · الأسر) · `sgInd` 36409 (التبويب · عملات العشرة تبين قبل السجل) · `sgCfg` 36506 (النسبة وحدها) · **انشالت**: `sgNow` · `sgCoin` · `indRender` · `indLoad` · `indTog` (أرقامها بالأقسام القديمة صارت تأشر للجديد) · `openSig('now')` ⇒ `ind`.
> `p122_fc_same_indicators` — `fc_api` 19729 يرجّع `plain` · `FCK` 36558 (مفاتيح 🔮 ⇒ رموز الجدول) · `fcPl` 36559 (اسم الحال · المعنى · الفني) · `fcAn` 36562 («🧠 المحلل (غداً / الشهر القادم)» أول «يوم» و«شهر») · «📊 ميل المؤشرات … وصف لا توقع».
> الفحص: `devtests/t_plain.py` (حارس القاعدة 16) · `ci/sig_check12.py` (المحلل يعيش بالماضي — النتائج بـHANDOFF §٧ر١٥٨).

## 🪙 v3.36.70 — ويدجت الأسعار (التطبيق 2.3)

> `p119_price_widget` — `app_widget_view` 28541 يرجّع «px» من `app_widget_px` 28639 (عملات الشريط · السعر `_wpx_s` 28597 · التغيّر · الخط 0…1000) · الخطوط بالخلفية `_wpx_refresh` 28615 (شموع 30m × 48 · كل 5 د `WPX_SP_EVERY`) · الصفحة: صف «🪙 ويدجت الأسعار» بلوحة 📱 + `appPinPrices` 38390 · `APP_APK_*` = 2.3 (الرمز 14) · التطبيق: `android/java/com/holy/dash/HolyPxWidget.java` · `WidgetArt.renderPx/badge/spark/speakPx` · `HolyWidget.any/draw` (smali) · `MainActivity$Bridge.pinPrices` · `build.py axml_add_receiver`. · `p120_price_widget_fill`: المربعات لحد 96 dp إذا العملات أقل من المكان (التطبيق وحده — نفس أسطر اللوحة).


## 🧠 v3.36.69 — المحلل: 📊 المؤشرات هي المحلل (🎯 بداخلها) · مجموعات متفقة مثبتة بالفترات الأربع · غداً والشهر القادم

> `p115_analyst_engine` — المدد `SG_HZ` 20394 (4 ساعات × 6 = غداً · يومي × 30 = الشهر القادم · `SG_HZW` · `SG_PMIN` · `SG_W`) · `SG_N` 20396 (اليومي 2600) · `_sg_sig` 20833 (تذبذب العملة قبل الدخول × √المدة ⇒ بُعد الهدف والوقف) · `_sg_out` 20851 (الحَكَم: الهدف قبل الوقف · الاثنين = خسارة · وإلا حركة السعر بعد العمولة) · `_sg_search` 20876 (جديد: اتفاق صارم بلا معاكس — 🌊 ليس «ضد» نفسه وقراءة السوق وحدها بلا فلتر · 4 فترات · `c4` = غلب العشوائي بكل فترة · `pp` لكل فترة · `nd` نوافذ مستقلة · لا 💎) · `_sg_backfill` 21274 (تاريخ أقدم مرة وحدة) من `_sg_refresh` 21293 · `sg_scan_calc` 20890 يحمل `s` و`m50`/`m200` · `_sg_grade` 21319 بالهدف/الوقف · `_sg_pass` 21088 يشترط `c4` · `SG_CAT_VER` 3.

> `p116_analyst_window` — `_sg_strict_on` 22846 (المجموعة شغّالة = كل إشاراتها بجهتها ولا معاكس) بـ`_sg_process` 21386 (والإطلاق edge بنفس القاعدة · `nowv` يحفظ `s`/`m50`/`m200` · `st["nst"]` حالات «الآن في السوق» `SG_NST` 22832) · `_sg_analyst` 22856 (الكلمة buy/buyc/wait/avoid/risk · `hz` غداً/الشهر: الاتجاه · الدقة · الهدف · الوقف · لماذا من `SG_WHY` · `nst` · الاتجاه) · `sg_view` 22823 (`an` لكل عملة · `mkt`) · الصفحة: `openInd` 36362 نافذة وحدة بستة تبويبات · `openSig` 36370 اسم بديل · `sgHz` 36510 · `sgAnCoin` 36514 · `sgAnMkt` 36520 · `sgAn` 36528 · `sgRender` 36507 (تبويب 📈 يحمّل `indLoad` داخل `#ind_body`) · لا 💎 بالواجهة.

> `p117_analyst_notify` — `_sg_tyk` 21156 (المفتاح: 🌊 😨 🗞️ بنوعها · العملة 🟢 buy / 🔴 sell بالجهة) · `_sg_why` 21161 · `_sg_block` 21171 (جديد: «🟢 دخول شراء — … · غداً» · تحليل لا أسعار ولا أسماء مؤشرات) · `_sg_nst_block` 21195 (🔎 حالة جديدة · مرة باليوم) · قراءة السوق غير المثبتة لا تصل (عدا 🌊) · `sg_record` 21207 + `_sg_mon` 21225 (الإجراء `sg_rec` · 3000 محكوم) · `sg_fc` 22871 (`an` لكل عملة بـ🔮) · الصفحة: `sgLog` 36459 (📅 الشهري · 📥) · `sgCfg` 36506 (🪙 عملاتك: 🟢 · 🔴 · 🔎 · 🌐 السوق) · `sgRecDl` 36533 (`holySave` ⇒ `holy_analyst_record.csv`) · `sgFcAn` 36514 (🧠 ملخص المحلل) · `sgMini` 36518.

> `p118_analyst_quiet` — `SG_NST_NOTE` (🔎 يُشعَر بس بـ`X-ad` و`P-tk`) بعد `SG_NST_AGE` · عناوين الرسائل بـ`_sg_deliver`/`_sg_flush` باسم المحلل.

## 🗑️ v3.36.68 — «📊 تنبيهات المؤشرات» القديمة أُزيلت · 🎯 المكان الوحيد

> `p114_remove_old_alerts` — كتلة القديمة (`ina_*` · `INA_*` · `mkt_scan` · `_mkt_rows/_at` · `MKT_REAL` · `_ina_rel/_levels/_lvtxt`) انقصّت ⇒ بقى بسطر 23076: `INA_SQ_MIN` + `_ina_sq` 23082 (الانضغاط بـ📊) + `MKT_COINS` (عملات القياس بـ🎯) · `indic_loop` و`fc_loop` بلا «أو التنبيهات» · `O-botv` (القاع المؤكد بالحجم) بـ`_sg_old` سطر 20666 + اسمه بـ`_SG_XNM` · 🌊 بـ`_sg_process`/`sg_estimate` بلا شرط القديمة · الصفحة: `pxaRender` 36358 (🔔 الأسعار + 🎯 بس) · بلا `inaPanel/inaSet/inaTest/INAV/INAO` · بلا أوامر `ina_set/ina_test` · `SG_CAT_VER` (نسخة الدليل: دليل أقدم بلا `O-botv` يُعاد بناؤه وحده · `cv` بالدليل).

## 🪙 v3.36.67 — عملات الإشارات بيد المالك

> `p113_signal_coins` — السيرفر: `sg_set` 21060 (عملة جديدة ⇒ جولة `sg_tick` بالخلفية · رسالة «🪙 أُضيفت …») · `sg_view` يرجّع `bad` (المنصة لا تعرفها) و`short` (تاريخ قصير) بسطر 22832 · الصفحة: قسم «🪙 عملات إشعاراتك» `#sg_coins` بسطر 36518 (عملاتك بـ✕ `.sg-cn` · «➕ أضف» `#sg_cadd` · «↩️ مثل الشريط» · عملات القياس مطوية `details`) · `sgCoinAdd` 36499 (الاسم ⇒ `-USDT` · رفض الغلط · ≤ 40) · `sgCoinTog` · CSS `.sg-add` `.sg-cn`.

## 🎯 v3.36.66 — الإشارات: كل المؤشرات وتركيباتها بسجلها · البوصلة · إشعارات بنسبتك · داخل 🔮

> `p112_signals` (+ `p112_signals_server.py` يحمل كود السيرفر) — **السيرفر** من سطر 19766: `_SG_LIB` 19766 = كتلة `ci/sig_check6.py` حرفياً (المؤشرات + الأنظمة الـ36 + `mirror` + `fwd` · `t_sigs` ① يتأكد) · الثوابت `SG_DIR` 20388 · `SG_MLAG` 20401 (تأخر النشر: الخوف والطمع 0 · VIX/الدولار/السندات/النبرة 1 · عدم اليقين 2 · المخاطر الجيوسياسية 8) · `_SG_NM` 20409 (أسماء الأنظمة بالعربي شراء/بيع) · `_SG_XNM` (القديمة · 🔮 · 🧲 · 💪 · 🌊 · 😨 · 🗞️ · 🏦).
> **الأحداث** (نفس `ci/sig_check7.py`): `_sg_lib` 20585 (مساحة أسماء خاصة) · `_sg_meta` 20597 · `_sg_type` 20630 (🧲/🔻 فيها X-ad · 📈/📉 كلها اتجاه+زخم · 🟢/🔴 · وحدها: 🌊 😨 🗞️) · `_sg_series` 20630 · `_sg_old` 20648 (📊 العشر + الحكم + 🟢 القاع) · `_sg_extra` 20674 (🔮 · 🧲 · 💪 · 😨🗞️ مؤخّرة · 🏦) · `_sg_events` 20743 (عملة · فريم ⇒ `{(رمز, جهة): [شموع ≥ t0]}`) · `_sg_mkt` 20768 · `_sg_crash` 20816 (🌊 ≥ 30% من ≥ 10 عملات z ≤ −2.5).
> **الدليل** (عامل منفصل · بلا شبكة): `_sg_search` 20876 (كل إشارة وحدها + شعاع 2…6 مثل `ci/sig_check9.py` · تعلّم 60% · اختبار 40% · 💎 6–30 حالة ≥ 75%) · `_sg_compass_states` 20851 (منعّمة 3 أيام) · `_sg_compass_hist` 20886 · `sg_build` 20890 ⇒ `_signals/catalog.json` · `sg_scan_calc` 20890 (آخر شمعة: الشغّالة الآن والسابقة + 🌊) · `sg_child` 20947 (بعملية: كل دوال الجلب والإرسال معطّلة · `nice`) · `_sg_spawn` 20967 (`--holy-sig` · خيط في البرنامج المجمّع أو `HOLY_SIG_THREAD=1`) · المدخل `"--holy-sig"` بسطر 45522.
> **الإعدادات والسجل**: `sg_cfg` 21025 (`sg_on/thr/min/rnd/rare/rmin/types/fr/coins/cap/quiet/sum/ch` بـ`Holy_Settings`) · `_sg_universe` 21044 (عملاتك + الشريط + `MKT_COINS` ⇒ ≤ 34) · `_sg_cat` 21060 · `_sg_rec` 21074 (الاختبار + الحي · 💎 كل التاريخ) · `_sg_pass` 21088 · `sg_estimate` 21105 (إشعارات بالأسبوع: مجموعات عملة·نوع·شمعة من أحداث الاختبار) · `sg_set` 21060.
> **النصوص والإرسال**: `_sg_ar` 21112 (العدد ومعدوده) · `_sg_wlb` 21119 (حد ويلسون الأدنى — ترتيب «الأصدق» و«أقواها») · `_sg_mktwide` 21130 / `_sg_days` (قراءة للسوق كله ⇒ «اختبارها في N أيام مختلفة» من `nd` · `_sg_dtxt` الأيام بالكلام · `_sg_rec` يرجّع `d` = الحالات المستقلة: أيام مختلفة لا عملات · `_sg_pass` يقارن «أقل عدد» بها) · `_sg_chunks` 21130 (تيليغرام ≤ 3800 حرف) · `_sg_block` 21171 (إشعار عملة لنوع) · `_sg_tg` 21144 (تيليغرام/التطبيق قناة `ind` تفتح `sig` · الكتم) · `_sg_deliver` 21169 (رسالة للجولة · الحد اليومي · 🌙 الهدوء · 🗓️ الملخص) · `_sg_flush` 21239 · `_sg_compass` 21253 · `_sg_comp_block` 21273 · `_sg_refresh` 21293 (`_fc_cache` بملف `_signals/candles.json` · 4400/1100) · `_sg_grade` 21319 (السجل الحي بعد 18/7 شموع صافي بعد 0.2%) · `_sg_res_block` 21366 · `_sg_process` 21386 (أُطلقت = كلها شغّالة الآن ولم تكن كلها في السابقة · مرة كل LK · لا تكرار يوم/3 أيام إلا +10 نقاط) · `_sg_mkt_block` 21477 (🌊 لا يتكرر إذا «📊 تنبيهات المؤشرات» مفعّلة) · `_sg_cidx` 21319 · `sg_tick` 21328 · `sg_loop` 22808 (كل 5 د · الخيط بسطر 45059).
> **العرض**: `sg_view` 22823 · `sg_catlist` 22839 · `sg_test` 22839 · `sg_rebuild` 22850 · `sg_api` 22850 · `sg_fc` 22871 (🔮) · `_sg_cfg_merge` 22889 · `sg_est` 22910 · المسارات `/api/signals` و`/api/signals_cat` بسطر 30629 · أوامر `sg_set/sg_est/sg_test/sg_rebuild` بسطر 31075.
> **الصفحة**: `openSig` 36161 (`<h2>🎯 الإشارات …` · 4 تبويبات) · `sgRow` 36375 · `sgHead` 36379 (🧭 + 60 يوماً) · `sgCoin` 36375 · `sgNow` 36408 · `sgCatUI` 36445 · `sgCat` 36456 · `sgLog` 36459 · `sgEst` 36469 (المؤشر ⇒ التقدير حياً) · `sgCfg` 36506 · `sgRender` 36507 · `sgFcTop` 36512 / `sgFc` 36286 (🔮 فوق النافذة وعلى كل عملة بسطر 36577) · `sgMini` 36290 (إعدادات الشريط) · ⚙️ صف «الإشارات وإشعاراتها» بسطر 36207 · `holyGoNow` `sig` بسطر 38179 · CSS `.sg-*` بسطر 32731.
> **الملفات**: `_signals/candles.json` (شموع عامة) · `_signals/catalog.json` (الدليل) · `_signals/job_*` (العامل) · `Holy_Signals.json` (الحي: `pend` · `rec` · `now` · `sent` · `log` · `comp`) — بلا مفاتيح · الفحوص `t_sigs` (59) · `ui_sig` (22+3) · CI `ci/sig_dash_check.py`.

## ♻️ v3.36.65 — البوت المحذوف يرجع بنموذج نشره معبّأ

> `p111_redeploy` — السيرفر: `_RD_FORM` + `redeploy_info` بسطر 25203 (قراءة فقط: الإعداد المؤرشف ⇒ حقول نموذج النشر · المحفظة باسمها · الديمو بأرصدة بدايته · بلا مفاتيح) · المسار `/api/archive_redeploy` بسطر 30751 · `_delete_bot_do` يرجّع `arch`/`sym` (سطر 25391) · الصفحة: `rdSet` 33467 · `rdOffer` 33471 (بعد 🗑/💣 من `ctl` 33510) · `rdOpen` 33475 (النموذج الصحيح يتعبّى بأزراره) · زر الأرشيف بسطر 37102 · `.rdnote` · نموذج 🪜 `demoFld('st',!!pre.demo)`.

## 🔒 v3.36.64 — الكرت المقفل ينفتح من سطره المختصر · 📉 زر «DCA»

> `p108_lock_compact` — مستمع قفل البطاقات (الالتقاط) بسطر 40924: `if(e.target.closest('.lkbtn,.cmini'))return;` (السطر يفتح ويسد بلا فتح القفل ولا تجديد دقيقته) · CSS بسطر 31983 (`.card.lk button:not(.lkbtn):not(.cmini)` · `.card.lk>.cmini .cm-sym::after{content:" 🔒"}`) · `p109_dca_label` — زر الشريط بسطر 33240: «📉 DCA» (كان «📉 نشر DCA»). · `p110_compact_cancel` — نهاية حركة `cmpToggle` (`fin`): `finish` · `cancel` من برّا · مؤقّت `el._cmT` (340+400ms) — أول وحدة تكمّل.

## 📏 v3.36.63 — الكروت المختصرة

> `p107_compact_cards` — صفحة بس · CSS بسطر 31989 (`.card>.cmini{display:none}` · `.card.cmp:not(.cmpo)>:not(.cmini){display:none}` · `.card.cmp{content-visibility:visible}` · `.card.cmp:not(.cmpo){align-self:start}` · `.cmini` · `.cm-*`) · مفتاح ⚙️ بسطر 36189 (`T('📏','الكروت المختصرة','uiCmpToggle()','bCmp',…)` تحت «🃏 شكل البطاقات») · النداء بـ`syncCards` (33523 `cmpApply(el,cmpBot(b),b)`) وبـ`renderAccum` (33524 `cmpApply(el,cmpAcc(a),a)`).

| السطر | الدالة | الوصف |
|---|---|---|
| 30475 | `uiCmp` | 📏 المختصر مشغّل لهذا الجهاز؟ (`dash_cmp=on`) |
| 30476 | `cmpAll` | يطبّق السطر على كل الكروت (`CARDS` + `ACARDS`) |
| 30478 | `uiCmpToggle` | مفتاح ⚙️: يقلب · يسد كل المفتوح · يعيد ⚙️ · توست |
| 30481 | `CMP_T` · `CMP_RGB` | اسم النوع ولونه (خط السطر — `--cm-rgb`؛ `--k-rgb` موجود بس مع الأشكال) |
| 30488 | `cmpType` | نوع البوت بالسطر (⚡ DCA+ بيعي/شرائي من `b.dca.plus`) |
| 30489 | `cmpState` | الحالة ولونها: متوقف · ⏳ مؤقت (`cashw.tp`) · 🚨 (`health.state=bad`) · ⏸ موقوف الشراء · نشط |
| 30495 | `cmpToday` | ربح اليوم بوحدته (`b.today`: العملة لـ`dca` و`rec_sell` · $ للباقي) |
| 30498 | `cmpBot` | نموذج سطر البوت (🧪 للديمو · السعر `JPX`→`cp`→`rec.cp`→`dca.cp`) |
| 30501 | `cmpAcc` | نموذج سطر 🏦 المراكم: يجمع/موقوف/⏸ خارج النطاق/🚨 فشل الشراء · «الربح» = `pl` (+`pl_pct`) أو «المخزون» قبل أول عملة |
| 30507 | `cmpApply` | يبني السطر `button.cmini` أول ابن (أيقونة العملة نسخة) ويحدّثه · `cmp`/`cmpo` حسب المفتاح و`_cmO` |
| 30527 | `cmpMotion` | الحركة؟ لا بـ⚡ الخفيف ولا بـ«تقليل الحركة» (إلا `hwForce`) |
| 30529 | `cmpToggle` | فتح/سد بحركة ارتفاع `el.animate` 340ms (القياس بنفس الإطار) · ضغطة أثناء السد ⇒ يفتح (`_cmC`) · `cmpa` = overflow hidden |

## 🔒 v3.36.62 — نسخة وحدة من المحرك لكل بوت

> `p106_one_run` (`ONE_RUNNER` = `holy_one.py` · `ONE_LOCK` `.holy_run.lock` · `ONE_PID` `.holy_run.pid` · `_ONE_SRC` (قفل fcntl/msvcrt طول عمر العملية · نسخة ثانية تطلع بـ«HOLY-ONE» ورمز 3 · `runpy.run_path` للمحرك نفسه) · `_one_write` · `_one_held` (نطلّ على القفل — ويندوز ولينكس) · `_one_pid` · `is_alive` «lock» · `bot_pids` ويندوز من ملف القفل · `kill_external` ويندوز · `launch` ⇐ قفل لكل مجلد + «يعمل أصلاً» + `_launch_do` (الأمر = `python -u <مجلد>/holy_one.py [holy_demo.py] <المحرك>`) · `_ENG_SCRIPTS` + holy_one.py) · الفحوص `t_one_run` · `t_temp_pause` J · HANDOFF §٧ر١٤٩

## ⏳ v3.36.61 — المؤقت يُغلق على رفض المنصة نفسها لنفاد الدولار

> `p105_tp_on_refusal` (`_TP_REJ_RE` · `_tp_rej_line` (🪜 «⚠️ … Insufficient USDT» · ♾️➕🎚️ «💵 … الدولار الحر ما يكفي») · `_tp_rej_usd` (الكمية × السعر من السطر) · `_tp_rej(b, since, now)` (السجل خلال 15 دقيقة بعد آخر غلق/فتح · أو عدّاد `nocash` بحالة محركات الشبكة) · `_cash_watch`: `short = un < u or rj` · `u = max(u, rj)` · بلا فحص ثانٍ) · الفحوص `t_cash_watch` C · `t_temp_pause` I · HANDOFF §٧ر١٤٨

## 🚨 v3.36.60 — تنبيه «فشل أوامر متكرر»

> `p104_health_alert` (`health_of` «bad» = متتالية ≥3 **ومنها رفض بآخر ساعة** أو 5 بالساعة · `_REJ_WHY` · `_rej_why` (رمز OKX ⇒ سبب عربي: 51008 · 51020 · 51006 · 50011 · 51000) · `_rej_short` · `_rej_cash` (شراء رُفض لنفاد الدولار ⇒ بلا 🚨 — له إشعارات ⏳ 💵 🛡️) · `health_alert_tick`) · الفحص `t_health_alert` · HANDOFF §٧ر١٤٧

## 🧪⚡ v3.36.59 — الديمو بلا إشعارات وربحه بكرته · ⚡ DCA+ زر مستقل (بيعي + شرائي جديد)

> `p100_demo_quiet` (`_demo_quiet` سياق لكل خيط — `tg_send` يسكت داخله · `_tg_b` (الحارس `watchdog_loop` · «🏁» `_dca_finish_scan` · ♻️ `rebuild`) · `control` ⇐ غلاف حول `_control_do` · `delete_bot` ⇐ `_delete_bot_do` · `_START_N` · `stop_all_bots`/`shutdown_all`/`upgrade_engines` تعدّ الحقيقية · `bot_snapshot` «اليوم» للديمو من سجله · `_rate_fix` الديمو من ربحه · JS `syncCards` `benchD`) · `p101_dca_plus_buy_engine` (`dca_plus_buy` = محرك DCA الشرائي + استبدالات p94 معكوسة: `plus_levels` نازل · الهدف فوق) · `p102_dca_plus_buy_server` (`_DCAPB_B64` · `DCAPB_SRC` · `engine_for` · `deploy_dca` «dca_plus_buy» · `_plus_table` بالاتجاهين · `compute_dca_table` · `control plus_edit` · `_bt_kind_of` · `_bt_dry_cfg` · `_bt_wallet_def` · `deploy_demo`) · `p103_dca_plus_page` (زر `#bDcap` ⇐ `openDeployDca('plus')` · `dcaIsPlus` · `dcaTypeSwitch` · المحرر بالاتجاهين `PLX.buy`: `plxCalc(rows,base,trail,buy)` · `plxDd` · `plxSetP` · `plxAddAt` · `plxDel` · `plxSum` · `plxDraw` · `plxForm` · `dcaPlusEdit` · `dcaPlusRowsTbl(P,base,buy)` · `btFromForm` · الكرت · `TUT.dca_plus_buy` · `TUT_SETS.dcap`) · الفحوص `t_demo_quiet` · `ui_demo` · `t_dca_plus_buy` · `ui_dca_plus_buy` · `t_demo --kind=dca_plus_buy` · CI `ci/dcap_real_check.py` (dcab · dcapb_same · dcapb_fast) · HANDOFF §٧ر١٤٦

## ⏳ v3.36.58 — وقف الشراء المؤقت · 🔎 أسعار رسم كرت DCA

> `p99_temp_pause` (حنفيتان — `_tp_owner` · من بداية الفجوة `_tp_gap_top` · `_tp_stored` · `_tp_cover` · `_tp_live_under` · `_tp_close` · `_tp_sync` · `_tp_budget` · `_tp_open` (temp_info/temp_open) · `_tp_rec`/`_tp_own_floor`/`_tp_temp_floor`/`_tp_silent` · `_cash_watch` من جديد · `_cw_low` (المحجوز · بلا تيليغرام والمؤقت شغّال) · `_cw_load` ترحيل v3.36.44 · `_cw_release_all` = 0 · `_cw_card` tp · `TP_AVAIL_S` · لقطة الرقابة `dca_hold` · الكرت `floor`/`tfloor` · `_accx_tick` يسكت · `control` · JS: `accChipsOf` · `tempOpen` · `accumPrompt` · نافذة 🛡️) · `p98_dcaviz_labels` (`dcaViz` عمود الأسعار) · `p97_cash_owner_resume` **ما ينطبق** · الفحوص `t_gap_restart` · `t_temp_pause` · `ui_temp_pause` · `t_cash_watch` · HANDOFF §٧ر١٤٥

## ⚡ v3.36.57 — DCA+ الجديد: السلّم الحر (كل أمر بمسافته وكميته ونسبة خروجه · الجدول والرسم)

> **يحلّ محلّ DCA+ القديم (الخروج بالطبقات — p91–p93 · v3.36.56): بُنيت النسخة من v3.36.55 مباشرة.** المحرك `p94_dca_plus_ladder` (`dca_plus.py` من `dca.py` — الأصل بالبايت نفسه: `PLUS_MAX_ROWS` · `plus_rows_ok` · `plus_levels` · `_deepest_n` · `_locked_ns` · `plus_tp` · `plus_apply_rows` · `plus_edit_apply` · `compute_sell_levels` من الصفوف · `avg_and_target` ⇐ `plus_tp` · `_CTL_KEYS` + plus_edit · بداية `main` تقرأ الصفوف) · اللوحة `p95_dca_plus_server` (`_DCAP_B64` · `DCAP_SRC` · `engine_for` · `PLUS_MAX_ROWS` · `_plus_rows_ok` · `_plus_tp_n` · `_plus_locked` · `_plus_table` · `candles_view` + `/api/candles` · `deploy_dca` الصفوف قبل أي مجلد · `compute_dca_table` ⇐ `_plus_table`/`_dca_table_classic` · `_dca_live` x لكل صف · `_dca_snapshot` plus · `control` plus_edit · `_bt_wallet_def` · `_bt_dry_cfg` · `deploy_demo`) · `p96_dca_plus_ui` (المحرر `plxOpen` · `plxCalc` · `plxBad` · `plxRows` · `plxTbl` · `plxSoft` · `plxSum` · `plxDraw` · `plxDown`/`plxMove`/`plxUp` · `plxSetP` · `plxAddAt`/`plxAdd`/`plxDel` · `plxFill` · `plxSelBox` · `plxCandles` · `plxForm` · `dcaPlusEdit` · `dcaPlusRowsTbl` · النموذج `dcaTypeSwitch`/`dcaFormBody`/`dcaPreview` · `buildDcaCard`/`updDcaCard` زر ✏️ · `dcaTable` عمود النسبة · `dcaDetails` · الأشكال · `TUT.dca_plus` · `TUT_BTN.dca_plus`) · الفحوص `t_dca_plus` · `t_dca_plus_books` · `ui_dca_plus` · `t_demo --kind=dca_plus` · CI `ci/dcap_real_check.py` · HANDOFF §٧ر١٤٤

## 🩺 v3.36.55 — الفحص الشامل · الوجبة 5 (اتصالات اللوحة · برنامج ويندوز · التطبيق)

> `p90_tls_verify` (`_tls_ctx` · `_tls_bad` · `_tls_warn` قبل `_OKX_CTX` · `_http_json` · `_pro_bytes` · `_TG_CTX` · `tg_send` · `tg_photo`) · برنامج ويندوز 2.0.1 (`windows/holy_win.c`: `js_str` · `feed_parse` · `http_get` — `WIN_EXE_CODE 5` · `WIN_EXE_NAME "2.0.1"`) · الفحوص `t_tls` · `t_win_json` · HANDOFF §٧ر١٤٢

## 💻 v3.36.54 — شريط تنزيل برنامج ويندوز 2.0 داخل البرنامج القديم

> `p89_win_old_prompt` (`winOldBar` · `winOldGet` · `winOldLater` · CSS `.winold`) · الفحص `ui_winold` · HANDOFF §٧ر١٤١

## 🔒 v3.36.53 — الفحص الشامل · الوجبة 4 (الحماية)

> `p88_pw_not_in_journal` (`_do_POST_inner`: `_jpost` يحجب `new`/`cur` لـ`set_pw` · `_jr_scrub_pw` عند الإقلاع) · الفحص `t_secrets` · HANDOFF §٧ر١٤٠

## 🩺 v3.36.52 — الفحص الشامل · الوجبة 3 (الأرقام)

> `p87_ledger_first_sight` (`ledger_tick`: `_first` ⇒ `_hist_window(b, 0, now)` · `_book_split`) · الفحص `t_ledger_first` · HANDOFF §٧ر١٣٩

## 🩺 v3.36.51 — الفحص الشامل · الوجبة 2 (المحركات)

> المحركات `p84_grid_qty_lot` (♾️ ➕ 🎚️: `_q_lot` · `_floor_qty` · `fmt_price`) · `p85_dca_nocash_rest` (DCA: `_NOCASH` بـ`_xs_send`) · اللوحة `p86_grid_min_order` (`deploy`) · الفحص `t_eng_audit` · HANDOFF §٧ر١٣٨

## 🩺 v3.36.50 — الفحص الشامل · الوجبة 1 (مدخلات الخادم)

> `p82_audit_inputs` · `p83_audit_control` · الفحص `t_bad_inputs` · HANDOFF §٧ر١٣٧

| السطر | الدالة | الدور |
|---|---|---|
| 995 | `DCA_MAX_SAFETY` | حد عدد أوامر الأمان (100) — الجدول · النشر · محفظة المسار التجريبي |
| 20377 | `compute_dca_table` | يرفض فوق الحد · ولا قسمة على صفر (سعر خروج صفر) |
| 20447 | `grid_up_calc` | نسبة أصغر من أن تُحسب ⇒ رسالة |
| 24867 | `_do_POST_inner` | جسم JSON مو كائن ⇒ 400 · `value` مو كائن ⇒ فارغ · `dir` نص · `shutdown_beacon` انشال |
| 22951 | `app_pair` | رقم نسخة التطبيق يُقرأ بأمان |

## 🔌📦 v3.36.49 — أسطر الانقطاع تبقى بملف البوت ولا تُعرض · «📦 شراء N» انفحص

> `p81_hide_cut_lines` · الفحوص `t_hide_cut` · `t_plus_count` · HANDOFF §٧ر١٣٦

| السطر | الدالة | الدور |
|---|---|---|
| 6702–6711 | `_CUT_RE` · `_cut_line(e)` | سطر عن انقطاع الاتصال/الكهرباء ⇒ لا يُعرض (يبقى بالملف) |
| 6713 | `history_of` | 📜 نافذة سجل البوت بلا أسطر الانقطاع |
| 6726 | `feed_all` | 🔔 مركز الإشعارات بلاها |
| 873 | `bot_snapshot` | `last_event` = أحدث سطر عادي |
| 360 · 419 | `journal_ingest_bots` · `journal_query` | السجلات المفصّلة: ما تنسخ · ولا تعرض المنسوخ قبل |
| 23322 · 23354 | `_accx_levels` · `_accx_snap` | «📦 شراء N ≈ $X» = مستويات `accum_buys` اللي قطعها السعر بأسعارها (`t_plus_count` يتأكد) |

## 📖🔌 v3.36.48 — زر الشرح بجانب ✕ · 🧮 مثال بالأرقام بدل المتحرك · كتابة أكثر · ولا ذكر لانقطاع الكهرباء أو الإنترنت

> `p80_tutorial_text` · الفحص `ui_tut` (انعاد) · HANDOFF §٧ر١٣٥

| السطر | الدالة | الدور |
|---|---|---|
| 29311–29545 | `TUT_BTN` · `TUT_NUM` · `TUT` (لكل بوت: `t` · `idea` · `steps` · **`ex`** · `btns` · `faq`) · `TUT_FAQ` (12) | محتوى الشرح — بلا ذكر انقطاع |
| 29546 | `openTutKind(kind, back)` | الأقسام: الفكرة · خطوة بخطوة · 🧮 مثال بالأرقام · أزرار البطاقة · أرقامها · أسئلة وأجوبة (المثال المتحرك وكوده انشالوا) |
| 29565–29574 | `TUT_SETS` · `TUT_SEL` · **`TUT_LBL`** · **`tutX(set)`** · `tutQ` · `tutTab` · `tutBack` | زر «📖 شرح …» القصير بشريط العنوان · النافذة بتبويباتها · الرجوع |
| 35385 · 35015 · 31217 · 35321 · 30768 | `openDeploy` · `openDeployDca` · `openDeployRec` · `openDeployStep` · `openDeployVa` | `<h2 class="tuth"><span>العنوان</span>${tutX(…)}</h2>` — الزر جنب ✕ |
| 25722–25727 | CSS `h2.tuth` · `.tutx` · `.tutex` | العنوان flex · الزر بارتفاع ✕ · صندوق المثال |

## 📖 v3.36.47 — الشرح داخل نماذج النشر: زر واحد بكل نموذج ⇐ نافذة بتبويب لكل بوت · شيلنا 📖 البطاقة

> `p78_tutorial_deploy` + `p79_tutorial_one_button` · الفحص `ui_tut` (انعاد) · HANDOFF §٧ر١٣٤

| السطر | الدالة | الدور |
|---|---|---|
| 29507 | `openTutKind(kind, back)` | نافذة شرح النوع (كانت `openTut(dir)` من البطاقة) · من النموذج: تبويبات `.tuttabs` لبوتاته + «↩️ رجوع إلى النموذج» · الشرح بـ`.hwb.tuthwb` جنب النموذج المخفي |
| 29595–29603 | `TUT_SETS` · `TUT_SEL` · `TUT_STASH`/`TUT_SET` · `tutQ(ev, set)` · `tutTab` · `tutBack` | بوتات كل نموذج · النوع المختار يفتح أول · النموذج يختفي بمكانه (`display:none`) · الرجوع يرجّعه باللي انكتب وبمكان التمرير |
| 35418 · 35046 · 31247 · 35353 · 30797 | `openDeploy` · `openDeployDca` · `openDeployRec` · `openDeployStep` · `openDeployVa` | زر واحد «📖 شرح …» (`.tutrow .tutone`) تحت العنوان |
| 25720–25725 | CSS `.tutone` · `.tuttabs` · `.tutrow` · `.tutbk` | ألوان المظهر بس |

## 🧪📖 v3.36.46 — الديمو بالمحرك الحقيقي (منصة وهمية بسعر OKX الحي) · زر التعليم بكل بطاقة

> `p75_demo_core` · `p76_demo_ui` · `p77_tutorial` · الفحوص `t_demo` (`--kind=` · `--ri`) · `ui_demo` · `ui_tut` · HANDOFF §٧ر١٣٣

| السطر | الدالة | الدور |
|---|---|---|
| 6897 | `DEMO_RUNNER` · `DEMO_WALLET` · `_DEMO_HEAD` · `_DEMO_TAIL` | مشغّل الديمو `holy_demo.py`: المنصة الوهمية (`_Paper(_BtEx)` · المحفظة · السعر الحي · `HOLY_DEMO_FEED` للفحوص) وتشغيل المحرك الحقيقي |
| 7105 | `demo_runner_src` | يجمع المشغّل من مصدر اللوحة نفسه (`ast`: `_bt_dec` · `_bt_on` · `_bt_num` · `_BtEx` · `_BtResp` · `_bt_mod` · `_bt_route` · `_bt_fakes`) |
| 7143 | `deploy_demo` | الإعداد من دالة النشر نفسها بعملية منفصلة (`--holy-demo-cfg`) · المجلد · المحرك · المحفظة الوهمية · التشغيل |
| 7200 · 7223 | `_demo_bal` · `_demo_cfg_child` | رصيد بطاقة الديمو وأوامرها من المحفظة الوهمية · العملية المنفصلة (بلا شبكة) |
| 7235 | `launch` | الديمو ⇒ `holy_demo.py <script> <engine>` |
| 21579 | `balances_once` | الديمو ⇒ `_demo_bal` |
| 29293 · 29300 | `demoFld` · `demoMark` (`demoTgl` · `demoVal`) | «🧪 ديمو» بالنماذج الخمسة · علامة الكرت وإطاره |
| 29311–29545 | `TUT_BTN` · `TUT_NUM` · `TUT` · `TUT_FAQ` · `openTutKind` (كانت `openTut`) · `tutInit` · `tutStep` · `tutDraw` | 📖 التعليم: النافذة والمحتوى والمثال المتحرك لكل نوع (`tutMark` انشالت بـv3.36.47) |
| 29602 | `syncCards` | الحقيقية أولاً · خط `#demoSep` · الديمو · `demoMark` |

## ♾️🪜 v3.36.45 — ♾️ تصليحات البلس نفسها (بموافقة المالك) · 🪜 عدّاد الإيقاف من الخانات · 🔕 سطر «أُوقف» الكاذب

> المحرك ♾️ `p72_main_cash` (`_ENGINE_B64` — p65 · p66 · p67 · p69 كما هي) · اللوحة `p73_cash_quiet` · `p74_step_accx` · الفحوص `t_step_pause` (+`--ri`) · `t_plus_cash --grid` · `t_plus_paths --grid/--ri` · HANDOFF §٧ر١٣٢

| السطر | الدالة | الدور |
|---|---|---|
| 9500 | `_cw_pause` | 🔕 ولا سطر «⏸💵 أُوقف» لما أرضية المالك فوق السعر أصلاً (ما تغيّر شي) |
| 22915 | `_accx_src` | مخزن الإيقاف: ♾️ ➕ 🎚️ من `accum_*` · 🪜 من خاناته (خلف الأرضية/السقف: المقطوعة + بقدر النافذة) |
| 22953 · 22985 · 23069 | `_accx_levels` · `_accx_snap` · `_accx_tick` | العدّاد · الشارة · إشعار العبور — كلها من `_accx_src` |
| 36151 | `_ENGINE_B64` | ♾️ المحرك (p72) |

## ➕💵 v3.36.44 — البلس والمدى (الدولار · خطوة السعر · الأرقام) · نفاد الدولار: رسالة وحدة · ⏸ تلقائي · 🟠 الكرت

> المحركات `p65_grid_cash` · `p66_grid_spec_first` · `p67_grid_qty_text` · `p69_grid_catch_qty_text` (➕ `_GRIDP_B64` · 🎚️ `_GRIDR_B64` — `embed_engine.py --var=`) · اللوحة `p68_bt_okx_numbers` · `p70_cash_watch` · `p71_cash_release` · الفحوص `t_plus_cash` · `t_plus_paths` · `t_cash_watch` · HANDOFF §٧ر١٣١

| السطر | الدالة | الدور |
|---|---|---|
| 3147 | `_rec_notify` (`_nbk`) | الدوري ومسار القيمة: «الرصيد لا يكفي» أول مرة ثم صمت حتى يمر شراء (تذكير باليوم) |
| 4384 | `_bt_num` | الصندوق المغلق يرد الأرقام نصاً نظيفاً مثل OKX (12 خانة) |
| 6720 | `feed_all` (`_CW_FEED`) | مركز 🔔 يخفي أسطر الدولار من المحركات وقت رسالة النفاد مفتوحة |
| 8162 | `_gd_gather` | لقطة البوت تعرف مجلده (`dir`) وأمر شرائه الجاي (`usd`) |
| 8568 | `_gd_apply` ⇐ `_cw_low` | حدث «💵 نفد الدولار الحر» (بدل «رصيد … أقل من أمر») |
| 8782 | `_gd_outbox` | عمر الحدث من `rem_ts` (التذكير ينرسل) |
| 9393–9660 | `CASHW_FILE` · `_cw_low` (9442) · `_cw_pause` (9500) · `_cw_restore` (9542) · `_cash_watch` (9562) · `_cw_release_all` (9632) · `_cw_card` (9645) | ① رسالة المحفظة · ② ⏸ الإيقاف التلقائي (فوق السعر بنص درجة · يلحق السعر · أرضية المالك · `freed` · `hands_off`) · ③ الشارة |
| 9687 | `guard_scan` ⇐ `_cash_watch` | بكل جولة رقابة |
| 10933 | `guard_cfg(cash_pause=…)` | المفتاح · إيقاف الرقابة/المفتاح ⇒ استئناف فوري |
| 29041 | `accChipsOf` | «🟠 ينتظر دولار — يحتاج $X · ⏸» |
| 31901 | `#gv_cash` | صف المفتاح بنافذة 🛡️ |

## 🎨 v3.36.43 — مجموعتا ألوان هادئتان: ❄️ «جليدي» · 🩵 «سماوي نهاري» · 🧭 فحص النسق الثابت

> الرقعة `devtests/step/patches/p64_themes_calm` (`add_theme()` للمجموعات الجاية) · الفحص `devtests/ui_themes.py` + `ui_themes.js` (8) · النسق `devtests/t_style.py` + `devtests/style_baseline.json` · HANDOFF §٧ر١٣٠ · §١ قاعدة 15

| السطر | الدالة | الدور |
|---|---|---|
| 24866 | `html[data-theme="sky"]{--glint}` | لمعة الشعار بالمجموعة الفاتحة |
| 26102 · 26107 | `html[data-theme="arctic"]` · `html[data-theme="sky"]` | متغيرات المجموعتين (الفاتحة فيها `color-scheme:light` وألوان الصعود/الهبوط الأغمق) |
| 26131–26143 | قواعد المجموعات الفاتحة | كل `html[data-theme="light"] X` صار معه `html[data-theme="sky"] X` (الأرقام المتدرجة والشريط بألوانها) |
| 32262 · 34529 · 34896 | `pcPal` · `tvTheme`/`tvBg` · `stCol` | تسأل `lightThemes()` بدل `=== 'light'` |
| 34318 · 34319 | `lightThemes()` · `THEMES` | قائمة المجموعات الفاتحة (دالة — `pcPal` يشتغل قبل هالسطر) · 9 مجموعات |

## 🗣️ v3.36.42 — كل اللي يشوفه الزبون بالفصحى · تطبيق أندرويد 2.2

> النصوص تبدّلت بـ`devtests/step/patches/msa/b01…b30` (`msa_apply.py` — **عدد الأسطر ما تغيّر ⇒ كل أرقام الأسطر بهالخارطة باقية**) · `p63_msa_release` · الفاحص `devtests/tools/msa_scan.py` · التطبيق `android/tools/msa22.py` · HANDOFF §٧ر١٢٩

| السطر | الدالة | الدور |
|---|---|---|
| 44 | `APP_VERSION «3.36.42»` | |
| 18951 | `_GD_TR_WARN` | العنصر الأول (يطابق سطر سجل المحرك) ما انلمس · الثالث (اللي ينقرا) فصحى |
| 21494 · 21322 | `_app_short` | تصنيف إشعار التطبيق «تنبيه»: يعرف الصيغ الفصيحة (`لم يشتر` · `لم يستطع` · `تعذّر` · `لم يُطبَّق`) جنب القديمة |
| 21586 | `_FATE_REQFAIL` | يطابق ردود المحرك — ما انلمس |
| 28633 · 28634 | `applyFilter` | سطر «🔍 لا توجد عملة باسم …» ومقارنته بنفس النص |
| 28592 | `icFor` | أيقونة الصف حسب عنوانه — يعرف `القادم` جنب `الجاي` |
| 35695 | `APP_APK_CODE 13` · `APP_APK_NAME «2.2»` · `APP_APK_B64` | التطبيق 2.2 (`sha256 ed801c37…` · نفس المفتاح) |

## 💻 v3.36.41 — برنامج ويندوز 2.0 بلا شريط عنوان (الصفحة + البرنامج المدمج)

> اللوحة + `windows/` (المصدر · `holy_win.c` · `embed.py`) · الرقعة `devtests/step/patches/p62_win20` · الفحص `devtests/ui_win20.py` · ويندوز حقيقي `ci/win_build.ps1` + `ci/win_check.ps1` · HANDOFF §٧ر١٢٨

| السطر | الدالة | الدور |
|---|---|---|
| 26447 | CSS `.wbtn` · `.mbw` · `html.winf` | أزرار النافذة (✕ أحمر عند المرور) · بالشريط المصغّر |
| 26483 | `#wCls` · `#wMax` · `#wMin` (بمجموعة 🔔 ⛶) | — ☐ ✕ أعلى اللوحة (مخفية إلا داخل 2.0) |
| 26537 | `#mbW` بالشريط المصغّر | نفس الأزرار لما تنزل للأسفل |
| 32704 · 32705 · 32706 | `WINF` · `winCmd` · `winFree` | داخل 2.0؟ · `chrome.webview.postMessage('win:…')` · مكان فاضي يسحب (مو زر ولا صندوق) |
| 32707 · 32710 | `winHello` · `winInit` | أماكن الأزرار للبرنامج (فحص ويندوز) · الضغط والتحريك 4px ⇐ `win:drag` · نقرتين ⇐ `win:max` · ☐ ⇄ ❐ |
| 35692 | `WIN_EXE_CODE 4` · `WIN_EXE_NAME «2.0»` · `WIN_EXE_B64` | البرنامج 2.0 المبني والمفحوص بـGitHub (`sha256 8d88dc21…`) |

## 🔤🎬 v3.36.40 — خطوط المالك من مجلد fonts · «تقليل الحركة» يسأل مرة

> اللوحة بس · الرقع `devtests/step/patches/p60_motion_pc` · `p61_owner_fonts` · الفحص `devtests/t_fonts.py` · `devtests/ui_live.py` · HANDOFF §٧ر١٢٧

| السطر | الدالة | الدور |
|---|---|---|
| 23365 · 23373 | `_font_label` · `user_fonts` · `user_font_path` | مجلد `fonts` جنب اللوحة ⇐ القائمة (اسم الملف منظّف · المفتاح `u` + 10 حروف) |
| 23405 · 23428 | `user_font_add` · `user_font_del` | رفع (≤ 12 MB · أول 4 بايت = خط) · حذف بالمفتاح |
| 23690 | `GET /api/fonts` · `GET /font/<k>` | القائمة · ملف الخط (خلف الدخول · `immutable`) |
| 23897 | `POST /api/fonts` | add / del — قبل تسجيل الأوامر (ما ينكتب بالسجلات) |
| 24784 | `hUFonts` (رأس الصفحة) | `dash_ufonts` ⇐ `HFONTS` + `@font-face` (`#hufonts`) قبل الرسم |
| 30773 | `#ufRow` بـ`openSettings` | «➕ أضف خطاً من جهازك» · 🗑 لكل خط |
| 34320 · 34324 · 34329 | `ufontsLoad` · `ufontUp` · `ufontDel` | القائمة من الخادم · الرفع (يختاره فوراً) · الحذف (يسأل) |
| 33106 · 33107 · 33108 · 33115 | `rmStop` · `rmRow` · `rmAsk` · `rmBoot` | «تقليل الحركة» بالجهاز: الزر بصفّي الخلفية والبطاقات · السؤال عند اختيار خلفية (مرة بالجلسة) أو عند الفتح (مرة لهذا الجهاز) |

## 🃏📊🌌 v3.36.39 — حركات البطاقات · عناصر الشريط المصغّر · الخلفية وقت التمرير · 60 بالتطبيق

> اللوحة بس · الرقع `devtests/step/patches/p57_bg_scroll_fps60` · `p58_card_motion` · `p59_mbar_status` · الفحص `devtests/ui_live.py` (+ `.js`) · HANDOFF §٧ر١٢٦

| السطر | الدالة | الدور |
|---|---|---|
| 34254 | `hbLoop` | الخلفية المتحركة — ما توقف وقت التمرير (بس خلف النوافذ والشاشة مطفية) |
| 34158 | `fpsFirst` | التطبيق 1.5+ وما اختار قبل ⇐ 60 مرة وحدة (`dash_fps1`) |
| 25120 · 25121 | CSS `.sk-gfx rect.skb` · `.cfx-*` | أشرطة السلم تمتلئ من طرفها · البطاقة التجريبية |
| 34396 · 34409 | `HCA` · `CA` | مجموعات حركات البطاقات وخياراتها · الحركات نفسها (menu · sec · bars · enter) |
| 34431 · 34442 | `caNumChk` · `caAfterSync` | الرقم الكبير يصعد ⇐ يعدّ/وميض/نبضة · ظهور البطاقات + الأشرطة أول ما تبان |
| 34451 · 34462 · 34467 | `cfxBody` · `setCa` · `cfxRun` | ⚙️ «🃏 حركات البطاقات»: البطاقة التجريبية · الاختيار يتحرك فوراً |
| 30629 · 30631 | `X('cfx')` · `X('mbi')` بـ`openSettings` | صف حركات البطاقات · صف عناصر الشريط المصغّر |
| 26148 | CSS `#mbar` · `.mb1` · `.mb2` · `.mbprev` | الشريط سطرين: الأرباح + الحالة (يلتف بالهاتف) |
| 28125 | `mbarSync` | ينزل الشريط ⇐ حالته فوراً |
| 35048 · 35063 | `MBI` · `mbItems` | العناصر الـ11 ونصوصها (بلا سرعة OKX) |
| 35079 · 35081 · 35084 · 35088 | `mbSysPoll` · `mbStatPaint` · `mbTog` · `mbiBody` | حاسوب البوتات كل 10ث والشريط ظاهر · الرسم · زر العنصر · صف ⚙️ |
| 35101 | `tick` (`MB.rtt` · `MB.last`) | زمن رد الخادم · آخر تحديث |
| 23280 · 23330 | `_sys_cpu_times` · `_sys_ram_up` · `sys_stats` | المعالج · الذاكرة · القرص · مدة التشغيل (ويندوز ctypes · لينكس /proc) |
| 23611 | `GET /api/sys` | خلف الدخول · قراءة بس |

## 📌🎬📲 v3.36.38 — الشريط المصغّر اختياري · سبب توقف الحركة · أزرار الهاتف (تطبيق 2.1)

> اللوحة + `android/` · الرقع `devtests/step/patches/p54_mbar_optional` · `p55_motion_device` · `p56_app21_navbar` · الفحص `devtests/ui_device.py` (+ `.js`) · HANDOFF §٧ر١٢٥.

| السطر | الدالة | الدور |
|---|---|---|
| 26146 | CSS `html.nombar #mbar` (+ رأس الصفحة: `nombar` قبل الرسم) | الشريط المصغّر مطفي |
| 26505 · 26509 | `navOk` · `uiNavOn` · `uiNavToggle` · `uiMbar` · `uiMbarToggle` | أزرار الهاتف (التطبيق 2.1+) · الشريط المصغّر |
| 32866 · 32868 · 32870 | `hwStyle` · `hwDevRm` · `hwForce` · `setMotionForce` | «تقليل الحركة» بالجهاز ⇐ يوقف إلا إذا «شغّلها رغم إعداد الجهاز» |
| `android/smali/com/holy/dash/` | `Prefs.navBar/setNavBar` · `MainActivity.immersive/navShown` · `MainActivity$2` (الحواف) · `MainActivity$Bridge.setNavBar/navBar` · `MainActivity$Bridge$16` | التطبيق 2.1 |

## 🌌🎶 v3.36.37 — الخلفيات المتحركة · النغمة المستمرة · الأرقام بالخط · طبقة النافذة

> اللوحة بس · الرقع `devtests/step/patches/p50_font_numbers` · `p51_window_layer` · `p52_backgrounds` · `p53_tone` · الفحص `devtests/ui_bgtone.py` (+ `.js`) · HANDOFF §٧ر١٢٤.

| السطر | الدالة | الدور |
|---|---|---|
| 24318 | `hFontApply` | + `--fm` (الأرقام بالخط المختار · «IBM Plex» يشيله) |
| 26155 | CSS `#hbg` · `html.abg` · `.bgrid` · `.bgb` · `.tvol` | لوحة الخلفية · الأجرام ترتاح · الشريط العلوي بلا ضبابية |
| 32870 | `hwIn` (+ `hwOut`) | `will-change` من لحظة الفتح ⇒ طبقة النافذة جاهزة قبل الحركة · ينشال بنهايتها |
| 34053 · 34073 · 34118 · 34125 | `HBG` · `HBG_MAKE` · `hbgApply` · `hbPrev` (+ `hbCol` · `hbBase` · `hbSpr` · `hbLoop` · `setBg` · `uiBg` · `hbStill`) | الخلفيات: القائمة · الرسّامين بألوان المظهر · التشغيل/الإيقاف · المعاينات |
| 34129 · 34178 · 34182 | `HTONE` · `htApply` · `htDuck` (+ `HTONES` · `htInit` · `htVoice` · `htSched` · `htArm` · `setTone` · `setToneVol`) | النغمة: القائمة · التشغيل بعد أول لمسة · تخفت مع صوت الربح |

## 🔤🎬 v3.36.36 — الخط على كل حرف · الحركات أسرع وأخف · فحص السلاسة على الجهاز

> اللوحة بس · الرقع `devtests/step/patches/p47_font_all` · `p48_motion_quick` · `p49_motion_check` · الفحص `devtests/ui_fonts.py` (+ `.js`) · HANDOFF §٧ر١٢٣.

| السطر | الدالة | الدور |
|---|---|---|
| 24345 (+ 10 بالـCSS) | `.num` · `pre.rep` · `.pc-*` · `.skin svg text` · `.lg-it` | `'IBM Plex Mono',var(--ff),monospace` — الحروف العربية جنب الأرقام بالخط المختار |
| 32183 | صورة الأرباح 🖼️ (`FA` · `FM`) | بالخط المختار (`--ff`) |
| 32827 | `HW_MS` | 200–340ms (كانت 260–440) |
| 32845 · 32855 · 32898 | `hwPlay` (q = الإغلاق: إطار واحد) · `hwLight` (نسخة الإغلاق: اللي برّا الشاشة ينفرغ بحجمه) · `hwOut` (0.6 من المدة) | |
| 32864 | `motionCheck` | ⚙️ 🩺 «🎬 فحص سلاسة الحركة»: ⚙️ · تأكيد · 📊 فتح وسد ⇐ بدأت بعد · أطول فجوة · تقطّعات · الحكم + الجهاز |

## 🎬⚙️ v3.36.35 — الحركات بلا تقطيع · الإعدادات قائمة · المكان يبقى · رجوع المتصفح يبقى باللوحة

> اللوحة بس · الرقع `devtests/step/patches/p43_smooth` · `p44_keep_scroll` · `p46_back_entries` · `p45_settings_list` · الفحص `devtests/ui_smooth.py` · `devtests/ui_settings.py` (+ `.js`) · HANDOFF §٧ر١٢٢ والقاعدة 14.

| السطر | الدالة | الدور |
|---|---|---|
| 30451 · 30452 · 30456 | `STO` · `stTog` · `openSettings` | ⚙️ قائمة: `X` (صف خيارات يتفتح · `data-k` = theme · skin · font · anim · poll · fps) · `T` (مفتاح `role=switch`) · `L` (نافذة ‹) · `G` (مجموعة) · المفتوح يبقى (`STO`) · `tick`+`gpuFill` بعد الحركة |
| 32827 | `HW` | + `busy` (نهاية الحركة الشغّالة) · `pend` (رجوعات الخطوة) · `q` (نوافذ تنتظر رجوعنا) |
| 32844 · 32849 · 32854 · 32855 | `hwPlay` · `hwIn` · `hwIdle` · `hwOut` | الحركة توقف بأولها لحد أول رسم · «من الزر» بـ`transform-origin` · بلا حركة للخلفية · انتظار نهاية الحركة · النسخة بلا ضبابية |
| 32882 · 32890 · 32894 · 32897 · 32900 | `hwPush` · `hwPop` · `hwFlush` · `hwDrain` · `popstate` | سد+فتح بنفس الخطوة = `replaceState` · الرجوعات سوا (`history.go(-n)`) · الفتح ينتظر وصول رجوعنا |
| 32910 | `showModal` | نفس النافذة (الحجم + العنوان) ⇒ مكان التمرير يبقى |
| 31101 | `coverSync` | + `#btov` (الخلفية تتوقف خلف الاختبار) — ويناديه `hwSync` |
| 34435 | `tick` | يرسم بعد `hwIdle()` |
| 28452 | `tick` (أزرار ⚙️) | `#bWd`/`#bBoot`: `classList.toggle('on')` بس |
| 26003 · 26008 | CSS | الهاتف: بلا `backdrop-filter` خلف `.mbg.full` · `.btov` · `.page` · ⚙️ القائمة: `.sgrid` · `.sgrp` · `.sitem` · `.shd`/`.stg`/`.sln` · `.sval` · `.sbody` · `.ssw` |

## 🪟 v3.36.34 — نمط واحد لكل النوافذ · 🎬 حركة الفتح من ⚙️ · ↩️ الرجوع يسكّر الأعلى أولاً

> اللوحة بس · الرقعة `devtests/step/patches/p42` · الفحص `devtests/ui_windows.py` (+ `.js`) · `devtests/t_windows.py` (الحارس) · HANDOFF §٧ر١٢١ والقاعدة 14.

| السطر | الدالة | الدور |
|---|---|---|
| 32764 · 32768 | `HW_ANIMS` · `HW_MS` · `HW` · `uiAnim` · `setAnim` | الحركات السبع · مدتها · المكدّس · الاختيار (`dash_anim`) يعيد فتح ⚙️ |
| 32773 · 32784 · 32789 | `hwStyle` · `hwKF` · `hwIn` · `hwOut` | الحركة (الوضع الخفيف/تقليل الحركة = بلا) · الإطارات · الدخول · الإغلاق بنسخة `.hwclone` |
| 32806 · 32814 · 32820 · 32823 · 32826 | `hwLayers` · `hwPush` · `hwPop` · `hwSync` · `hwWatch` | الطبقات (نافذة · اختبار · صفحات · تفاصيل · إشعارات) · الترتيب z · خطوة التاريخ (مو بالتطبيق) · المراقب · `popstate` |
| 32834 · 32838 · 32839 | `hwDress` · `showModal` · `showDialog` · `hideModal` | ✕ + `.hwb` · «إغلاق» وحده ينشال · الكاملة/الصغيرة · السد بالحركة |
| 32248 | `holyBack` | «⋯» · نافذة الخط ⇐ الأعلى بالمكدّس ⇐ القديم احتياط ⇐ false |
| 30432 | ⚙️ `#animRow` | «🎬 حركة فتح النوافذ» (7) |
| CSS آخر الأنماط | `.hwx` · `.mbg.full` · `.mbg.small` · `.page .pwrap` · `.page .phead` · `#drawer` · `#notifPanel` · `.btov` · `@media (max-width:720px)` | الإطار الواحد (22px · 1180px · الهاتف كامل) |

## 🃏 v3.36.33 — معدل الربح لكل بطاقة من تداولها · الأشكال ج · ب · OKX تعرض كل شي · 🔤 خط الكتابة

> اللوحة بس · الرقع `devtests/step/patches/p38` (المعدل) · `p39` (الأشكال) · `p40` (الخط) · `p41` (المسار التجريبي: ملف `.dash_tmp` ما ينحسب — `_bt_finished` · `bt_status`) · الفحص `devtests/t_rates.py` · `devtests/ui_skins.py` (+ `.js`) · المجلد بكل الأنواع `devtests/seed_cards.py` · التفاصيل بـHANDOFF §٧ر١٢٠.

| السطر | الدالة | الدور |
|---|---|---|
| 6581 · 6584 | `_BTA_CACHE` · `_bot_trade_all` | ربح التداول لكل بوت بكل أيامه (n + 💠 r · `trade_period`) — مرة كل دقيقة |
| 6608 · 6631 | `_rate_fix` · `overview` | `rate_daily` = تداول البطاقة ÷ أيام تشغيلها (`rate_trade` · `rate_days` · `rate_unit`) · DCA والدوري البيعي بعملتهم · عدّاد الربح ما يتغيّر |
| 31077 · 31079 · 31080 | `rateNum` · `rateTxt` · `rateTip` · `cardRates` (JS) | «يومي / شهري / سنوي» بالإشارة والكسور · التلميح · صفّا 🔁/💹 الجديدين |
| 33784 · 33786 · 33795 | `SK_SEEN` · `skRest` · `skBtnRest` (JS) | كل صف بالبطاقة القديمة ما ظهر بالشكل ⇐ ينضاف · كل زر ⇐ «⋯» · بلا «كل التفاصيل» |
| 34070 | `skModel` (JS) | يبدي `SK_SEEN` (اللي يظهر بمكان ثاني) · يكمّل بالصفوف والأزرار الباقية |
| 24313 · 33746 · 33749 · 30380 | `HFONTS` · `hFontApply` · `uiFont` · `setFont` · ⚙️ `#fontRow` | 9 خطوط · قبل الرسم · لكل جهاز (`dash_font`) · الأرقام تبقى IBM Plex Mono |
| CSS `.card.sk .skin …` | — | بلا «…» بالأشكال — كل نص يلتف · الأزرار بكلامها كامل |

## 📱 v3.36.32 — تطبيق 2.0: ويدجت بشكل كرت B بنفسجي وستة أرقام · مصدر التطبيق بالمستودع · مفتاح توقيع جديد

> اللوحة: الرقعة `devtests/step/patches/p37` · الفحص `devtests/t_app20.py` + `devtests/ui_app20.js` · التطبيق: `android/` (المصدر · `build.py` · `version.json`) · المحاكيات `ci/apk_check.sh` · التفاصيل بـHANDOFF §٧ر١١٩.

| السطر | الدالة | الدور |
|---|---|---|
| 21498 · 21501 · 21324 | `_WD_E` · `_wd_n` · `app_widget_view` | «kb» ستة أرقام (اليوم · أمس · آخر 7 أيام · آخر 30 يوماً · هذا الشهر · الإجمالي) من `trade_period` واحد · «t» نوع كل بوت · «k» القديمة لـ1.9 |
| 23329 | `/api/app/info` (`_app_get`) | تطبيق 1.x (UA «HolyApp/1.») ⇐ `code 0` · «rekey» |
| 32126 | `appAuto` (JS) | داخل تطبيق 1.x: نافذة 📱 تنفتح وحدها مرة كل يومين (`holy_rekey_seen`) |
| 32145 · 32155 | `appRender` · `OLDKEY` (JS) | صف «نسخة جديدة بتوقيع جديد» + «⬇️ احفظها» · الخطوات الأربع · صف الويدجت · المتصفح: «احذف 1.x أولاً» |
| 32214 | `appRekeySave` (JS) | `Holy-2.0.apk` ⇐ «التنزيلات ← Holy» عبر `HolyApp.saveFile` + نسخ العنوان |
| 39891 · 39893 | `APP_APK_CODE` · `APP_APK_NAME` · `APP_APK_REKEY` · `APP_APK_B64` | 11 · «2.0» · أول رمز بالمفتاح الجديد · التطبيق المدمج |
| `android/java/com/holy/dash/WidgetArt.java` | `render` · `speak` | رسم الويدجت (التطبيق) — `HolyWidget.render/speak` يسلّمون له |

## 🔔 v3.36.31 — تنبيهات مقيسة: 🟢 القاع المؤكد بالحجم · 🌊 انهيار السوق كله

> اللوحة بس · التفاصيل بـHANDOFF §٧ر١١٨ · الرقعة `devtests/step/patches/p36` · الفحص `devtests/t_alerts.py` · القياس `ci/sig_check4.py` · `ci/sig_check5.py`.

| السطر | الدالة | الدور |
|---|---|---|
| 17290 · 17299 | `BOT_VOL_X` · `BOT_REAL_V` · `_bot_vx` | حجم الاستسلام (أعلى حجم بآخر 3 أيام ÷ متوسط 20 يوماً قبلها ≥ 2.5) · سجل القاع مع الحجم (69/70% · آخر 40%: 60/61% · بلا حجم 48%) |
| 17323 | `bot_coin` | جزء «vol» (تأكيد · ما يغيّر النقاط) · `vol` · `vx` · `own_v` (سجل العملة مع الحجم) · `real_v` · `novol` |
| 18546 | `INA_SENS` | `minv` (القاع المؤكد: هادئة 60 · متوسطة/حساسة 50) · `mkt` (% العملات المنهارة: 70 · 50 · 30) |
| 18622 · 18625 | `MKT_COINS` · `MKT_REAL` | 28 عملة القياس · سجل كل عتبة (يوم · 3 أيام · آخر 40% · بعد أسبوع) + العملة المنهارة مع السوق |
| — | `_mkt_rows` · `_mkt_at` · `mkt_scan` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: شموع 4 ساعات (ذاكرة · 260) · نزول الشمعة ÷ حركة 120 شمعة + الحجم ÷ 30 شمعة · آخر شمعة مغلقة: كم عملة انهارت + عملات الشريط المنهارة بحجم (≥ 3× · ≥ 3×) · مرة لكل شمعة |
| — | `ina_tick` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: القاع: بس `vol` و≥ `minv` · 🌊: حصة ≥ `mkt` · شمعة أُغلقت خلال ساعتين · مرة لكل شمعة · مرة باليوم · `mkt=` للفحص |
| — | `ina_view` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: نص القاعدة الجديد (المؤكد بالحجم · السوق · المتوقف) |
| 30551 · 30553 | `fcBot` · `fcBotDet` (JS) | «✅ مؤكد بالحجم» / «بلا تأكيد حجم» · سطر سجل الحجم ومتحقق الآن أو لا |

## ⬆️ v3.36.30 — 🪜 حتى 500 مستوى فوق السعر · 3,000 خانة

> اللوحة بس (المحرك بلا حد أصلاً) · التفاصيل بـHANDOFF §٧ر١١٧ · الرقعة `devtests/step/patches/p35` · الفحص `devtests/step/t_up500.py`.

| السطر | الدالة | الدور |
|---|---|---|
| 19869 · 19870 | `STEP_MAX_SLOTS` · `STEP_MAX_UP` | 3,000 خانة (كان 1,500) · 500 مستوى فوق السعر (كان 200) |
| 19916 | `_step_args` | يرفض أكثر من `STEP_MAX_UP` بالرقم |
| 19957 | `step_plan` | يرفض أكثر من `STEP_MAX_SLOTS` · البيعات تحت حد OKX الأدنى بعددها (يحدد أعلى سعر يوصله المبلغ) |
| 33355 | نموذج النشر (JS) | «⬆️ مستويات فوق السعر من عملاتك (0–500)» |

## 📈 v3.36.29 — المسار التجريبي على أسعار OKX الحقيقية (كل البوتات) · + 3 و6 أشهر

> اللوحة بس (صندوق الاختبار — المحركات ما تغيّرت) · التفاصيل بـHANDOFF §٧ر١١٦ · الرقعة `devtests/step/patches/p34` · الفحص `devtests/t_bt_real.py` · على OKX `ci/bt_real_check.py`.

| السطر | الدالة | الدور |
|---|---|---|
| 4316 · 4317 | `_BT_MOOD` · `_BT_PER` | «real» · `q3` (91 يوم · 900 ث) · `h6` (182 · 1800) |
| 5405 | `bt_start` | `mood=real` ⇒ `_BT_JOBS[jid]` بـ`fetch` + خيط `_bt_real_prep` (العمّال بعده) · `job.real` · `job.bar` |
| 5465 | `_BT_BAR` · `BT_CANDLES` · `_BT_FETCH` | شمعة كل مدة (أسبوع 1m · شهر 5m · 3 أشهر 15m · 6 أشهر 30m · سنة 1H) · مخزن الشموع `Holy_Backtest/candles` |
| 5470 | `_bt_hist` | الشموع المسكّرة بين t0 و t1 (الأقدم أول) — من المخزن أولاً، والناقص صفحة صفحة للخلف (`_fc_okx_rows` · `after`) |
| 5507 | `_bt_ohlc` | كل شمعة ⇒ 4 نقاط: فتح ← أدنى ← أعلى ← إغلاق (الهابطة: فتح ← أعلى ← أدنى ← إغلاق) |
| 5515 · 5525 | `_bt_spawn` · `_bt_real_prep` | تشغيل العمّال · بالخلفية: نافذة كل مسار للخلف ⇒ `px_n.json` (≥ 90% من الشموع) · نقص ⇒ `job.note` · لا شي ⇒ `err_f.json` |
| 5573 | `_bt_finished` | `err_f.json` = نهاية (فشل الجلب ⇒ ما في عمّال) |
| 5592 | `bt_status` | `fetching` ⇒ «prep» + `fetch` {done · total · pg} · `note` · `agg.real` (الوسيط · المسك · البوت مقابل المسك) |
| 5725 | `_bt_child` | الحقيقي: `px_n` ⇒ `_bt_ohlc` · `dt = sec/4` · البداية = أول فتح · حدود السعر المطلقة × (أول سعر ÷ المرجع) · العملات بنفس قيمتها بالدولار · `sum.real` · `pnl` · `hold` · `vs` · `t0` · `t1` |
| 29000 · 29003 · 29005 | `BT_PER` · `btWin` · `btRealRows` (JS) | المدد الخمسة وشمعتها · تاريخ النافذة · أسطر بطاقة النهاية الحقيقية |
| 29068 · 29082 · 29096 · 29128 | `btNote` · `btProg` · `btResults` · `btPlayer` (JS) | ملاحظة الحقيقي · «⏳ يجلب أسعار OKX الحقيقية… (صفحة)» · سطر الوسيط + عمود «📈 الحقيقي · المسك» · العنوان والتواريخ |

## 🖼️ v3.36.28 — بطاقة الأرباح: البارحة · الأسبوع السابق · الشهر الحالي · الشهر السابق

> اللوحة بس · التفاصيل بـHANDOFF §٧ر١١٥ · الرقعة `devtests/step/patches/p33`.

| السطر | الدالة | الدور |
|---|---|---|
| 11389 | `_prev_week` · `/api/profit` (`per=yday` · `pweek`) | الأسبوع السابق (الاثنين ← الأحد) · البارحة يوم واحد — نفس `profit_view(days, end)` |
| 31595 · 31608 · 31612 | `CARD_P` · `cardSet` · `cardRender` (JS) | 9 فترات بالبطاقة · مفتاح نصّي ⇐ `per=` · رقم ⇐ `days=` |

## 🔬 v3.36.27 — المؤشرات بقياس حقيقي · 🟢 مؤشر القاع · 🔔 تنبيهات القاع · 🎞️ الشريط (F22)

> اللوحة بس (المحركات = v3.36.20) · التفاصيل بـHANDOFF §٧ر١١٤ · الرقع `devtests/step/patches/p29 · p30 · p31 · p32` · القياس `ci/sig_check*.py`.

| السطر | الدالة | الدور |
|---|---|---|
| 17062 | `FC_REAL` · `FC_EDGE` | 🔮 شنو تبع كل ميل على الأسعار الحقيقية (الـCI) لكل مدى — `fc_coin` يحطه بـ`hz.real` ويّا سجل نفس الميل على العملة (`bk` بـ`_fc_bt` · `FC_VER` 5) |
| 17099 · 17110 · 17126 | `BOT_W` · `BOT_REAL` · `_bot_at` · `bot_coin` | 🟢 مؤشر القاع: النقاط (نفس `ci/sig_check3.py`) · المستوى · الأجزاء · سجل العملة · حالة البيتكوين — `fc_coin` ⇐ `out.bot` |
| — | `INA_SENS` (`min`) · `ina_tick` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: 🔔 تنبيهات مؤشر القاع بس (حسب الحساسية · مرة لكل مستوى بالنوبة) — الانقلاب والانضغاط والدعم انطفت |
| 14297 | `_tape_sum` | 🎞️ ملخص كل عملة للشريط (المعدل · «غداً» المقيس · شارة القاع) ⇐ `indic_view.cs` |
| 29924 · 29927 · 29929 · 29931 | `fcRealW` · `fcRank` · `fcBot` · `fcBotDet` (JS) | سطر «أعلى بعدها» · الصادق أولاً · سطر القاع وتفاصيله |
| 30426 | `indicSync` (JS) | الشريط: المعدل بالكلام + غداً + شارة القاع |

## 🧮 v3.36.26 — حاسبة المستويات فوق السعر (نشر الجرد) · ⏩ v3.36.25 — المسار التجريبي للمتدرج (F21)

> اللوحة بس (المحركات = v3.36.20) · التفاصيل بـHANDOFF §٧ر١١٢ · §٧ر١١٣ · الرقع `devtests/step/patches/p27 · p28`.

| السطر | الدالة | الدور |
|---|---|---|
| 19307 | `grid_up_calc` · `GRID_UP_MAX` | 🧮 حساب بس: العدد مفتوح (n) أو آخر سعر بيع (top) ⇐ المستويات · آخر بيعة · العملات المطلوبة · 🎚️ فوق السقف — ما يكتب شي (`/api/grid_up_calc`) |
| 32731 · 32750 | `nUpRun` (JS) · `gridFormBody` | قسم «🧮 حاسبة المستويات فوق السعر» المطوي بنموذج نشر الجرد — الخانتين تعبّي وحدة الثانية · `gridFormBody` ما يقرا خاناتها |
| 4583 | `_BtClock` (`settle` · `_BT_SETTLE`) | ⏩ المتدرج: 6 ث بالوتيرة الحية بعد كل نقطة سعر ثم النقطة التالية (نومة الثانية) — نفس التنفيذات بالضبط |
| 4968 · 5609 | `_bt_run` (`prog`) · `_bt_child` | ⏳ تقدّم المسار الجاري ⇐ `g_n.json` كل ثانية |
| 5481 · 28792 | `bt_status` (`prog` · المتبقي) · `btProg` (JS) | الشريط «⏳ يعمل المحرك على المسار — 37% · المتبقي ≈ …» |

## ⚠️ v3.36.24 — بلا تنبيه «ResizeObserver loop» (F20)

> اللوحة بس (JS · المحركات = v3.36.20) · التفاصيل بـHANDOFF §٧ر١١١ · الرقعة `devtests/step/patches/p26`.

| السطر | الدالة | الدور |
|---|---|---|
| 26419 | `rcFit3` (JS) | مراقب حجم صندوق 🔁 يقيس بالإطار التالي (`requestAnimationFrame`) — ما يغيّر الصندوق داخل رد المراقب ⇐ ولا حلقة |
| 33539 | ماسك `window error` (JS) | يتجاهل «ResizeObserver loop» بس (ملاحظة متصفح مو خلل) · كل خطأ ثاني ⇐ «⚠️ خلل واجهة» |

## 💠↕️ v3.36.23 — جدول إعادة الاستثمار بترتيب البيع (F19)

> اللوحة بس (سطر واحد · المحركات = v3.36.20) · التفاصيل بـHANDOFF §٧ر١١٠ · الرقعة `devtests/step/patches/p25`.

| السطر | الدالة | الدور |
|---|---|---|
| 30886 | `openReinvestLadder` (JS) | جدول 🪙 الماسك عملة بسعر البيع من الأعلى للأوطى (`sp`) — الأقرب لاصق بخط السعر · التعادل بسعر الشراء · جدول الشراء كما هو |

## 🎨 v3.36.22 — خطوط بطاقة المتدرج تبيّن التداخل (F18)

> اللوحة بس (JS البطاقة · المحركات = v3.36.20) · التفاصيل بـHANDOFF §٧ر١٠٩ · الرقعة `devtests/step/patches/p24`.

| السطر | الدالة | الدور |
|---|---|---|
| 33101 · 33103 | `ST_PAL` · `ST_PAL_L` · `stCol` (JS) | 12 لون متباعدة للمستويات (ΔE2000 ≥ 15.9 · المتجاورة ≥ 30 · بلا أحمر) + مجموعة أغمق للثيم الفاتح |
| 33111 | `stLad` (JS) | مسطرة البطاقة: سعر شراء كل مستوى داخل المدى وما عنده أمر شراء = خط منقّط `r:j` بلونه وسعره (تحت الأوامر) ⇐ التداخل يبين |
| 33200 | `stPop` (JS) | ضغطة الخط المنقّط ⇐ تفاصيل المستوى + «لا يوجد له أمر شراء منشور الآن» |

## 🆔 v3.36.21 — كود عشوائي لكل بوت (F17) · تجربة المتدرج والشبكي

> اللوحة بس (المحركات = v3.36.20) · التفاصيل بـHANDOFF §٧ر١٠٨ · الرقعة `devtests/step/patches/p23`.

| السطر | الدالة | الدور |
|---|---|---|
| 19161 | `_new_bot_folder` | مجلد بوت جديد = البادئة + كود عشوائي 6 حروف (ما يكرر مجلد موجود ولا مفتاح بالدفتر ولا مؤرشف) — كل النشر: `deploy` · `deploy_step` · `deploy_dca` · `deploy_rec` · `deploy_va` |

## 🪜🃏 v3.36.20 — البطاقة مفهومة (كل بيعة ⇐ شراؤها الخاص · السلّم الكامل · 💠 صفحة وحدة) · الإعدادات الكبيرة خفيفة (F15)

> اللوحة + سطر بالمحرك (`main_step.py` `4d0cec3e` ⇒ `cffaf9cf` · F16) · المحركات السبعة الثانية والتطبيق 1.9 وملف ويندوز = v3.36.17 بالبايت · التفاصيل بـHANDOFF §٧ر١٠٧ · الرقع `devtests/step/patches/p20 · p21 · p22`.

| السطر | الدالة | الدور |
|---|---|---|
| 19767 · 19791 · 19808 | `_step_keep_levels` · `_step_sl_far` · `_step_slots_view` | فوق 400 خانة: البطاقة = مستويات بيها أمر بالمنصة أو تنفيذ جزئي + أقرب 10 · الباقي عدّادات · `full=True` كلها |
| 19784 · 25916 | `_step_near` · `vbuyCost` (JS) | قوائم الشبكي العامة (ذاكرة) = الأقرب 40 · كلفة شراءات الذاكرة رقم واحد (`vbuy_usd`) |
| 563 | `_step_ri_snapshot` | صفوف 💠: اللي بيها قيمة + المستويات المهمة · `n_rows` · `full=True` كلها (كانت تنقطع عند أعلى 300) |
| 20073 · 22973 | `step_ladder_view` · `/api/step_ladder` | السلّم الكامل عند الطلب (كل الخانات · كل صفوف 💠) — قراءة بس · يرفض أي مجلد برّه اللوحة |
| 33200 · 33109 | `stPop` · `stRiRow` (JS) | ضغطة بيعة ⇐ «🛒 شراؤها الخاص» (المستوى · السعر · البعد · ينشر من أقرب W) + حصّالتها · ضغطة شراء ⇐ بيعاته الخاصة |
| 33213 · 33218 · 29248 | `stFull` · `stFullDraw` · `openLadder` (JS) | «🪜 السلم» للمتدرج = السلّم الكامل بالمستوى (كل جزء · منشور/بالطريق/ذاكرة · +x% فوق شرائه · 💠) · فلاتر |
| `main_step.py` 108 | `save_json` | F16: `json.dumps` (المشفّر السريع C) بدل `json.dump` — نفس البايتات · أسرع ~4× · الملف المؤقت والـfsync كما هي |
| 30864 | `openReinvestLadder` (JS) | «💠 سلّم الإعادة» صفحة وحدة · فوق/تحت/بيها إعادة · «⬇️ تحت السعر» · «💠 اللي بيها إعادة بس» · الأرقام الصغيرة · الصفوف كلها عند الطلب |

## 🪜🪟🛡️ v3.36.19 — النافذة صارمة مثل ♾️ (F13) · الرقابة تقرا 🪜 بقواعده (F14) · المُراكِم يستلم تسليم 🪜

> 🪜: المحرك المدمج `main_step.py` `75b6f8f3` ⇒ `4d0cec3e` (2175 سطر) · اللوحة: قاعدتين بالرقابة لـ🪜 بس · المحركات السبعة الثانية والتطبيق 1.9 وملف ويندوز = v3.36.17 بالبايت · التفاصيل بـHANDOFF §٧ر١٠٦ · الرقع `devtests/step/patches/p18 · p19`.

| السطر | الدالة | الدور |
|---|---|---|
| 7874 (`_gd_gather` 7748) | «💵 أصغر أمر شراء» | 🪜: `usd_value ÷ step_parts` (أمر الجزء — كان مبلغ المستوى) |
| 8441 (`_gd_apply` 8094) | «☠️ السعر تحرك» | 🪜: بس لمن السعر عبر أمر من أوامره (منشور أو ذاكرة) بهالجهة من آخر تنفيذ |
| 5934 | `accum_coin_handoff` | (ما تغيّر) يستلم تسليم 🪜 من `reinvest.handoffs` — انفحص طرف لطرف (`t_win.py` «acc») |

| `main_step.py` — السطر | الدالة | الدور |
|---|---|---|
| 1994 | `_room` | 🔢 الجهة ممتلئة (حي · منفّذ جزئياً · بالطريق = step_window) ⇒ الأبعد للذاكرة أول · ما انشال شي ⇒ الجديد ينتظر |
| 2011 | `_window` | 🪟 بعيد عن النافذة (الترتيب ≥ W — كان W + 2) ⇒ للذاكرة · قبل كل أمر جديد `_room` |

## 🪜💠 v3.36.18 — F11 · عمولة taker · واحد لكل عملة · البطاقة بالطول · إعادة الاستثمار (نفس الشبكي) · F12 · طلبات المالك 7-11

> 🪜: المحرك المدمج `main_step.py` `e2191856` ⇒ `75b6f8f3` (2156 سطر) · المحركات السبعة الثانية والتطبيق 1.9 وملف ويندوز = v3.36.17 بالبايت · التفاصيل بـHANDOFF §٧ر١٠٥ · الرقع `devtests/step/patches/p08…p17`.

| السطر | الدالة | الدور |
|---|---|---|
| 19476 · 19549 · 19560 · 19642 | `STEP_TAKER_FEE` · `_step_taken` · `step_plan` · `deploy_step` | الجدول بعمولة taker (الأسوأ) والسطر الخسران أحمر · 🪜 واحد لكل عملة · النشر يكتب `taker_rate` و💠 `reinvest` · `reinvest_pct` |
| 33111 · 33200 · 33271 | `stLad` · `stPop` · `stLadOld` (JS) | البطاقة بالطول: مسطرة السعر (خط لكل مستوى بعدّاده · خط لكل بيعة منشورة · لون لكل مستوى) · الضغطة ⇒ التفاصيل |
| 563 · 633 | `_step_ri_snapshot` · `reinvest_snapshot` | 💠 لقطة إعادة الاستثمار من الخانات: صف لكل خانة `kk = "j:k"` · `io` · التفكيك · `desync` |
| 19748 | `_step_slots_view` | الشراء = الأساس + النمو |
| 20242 | `control` (🪜 `reinvest`) | 🔄 تشغيل = الإعداد (بلا إعادة تشغيل) · إطفاء = الإعداد + `reinvest_release.flag` · 💉 ➖ ⚖️ = ملفات طلبات الشبكي |
| 6630 | `launch` | 🪜 ما يتغلّف أبداً بـ`reinvest.py` الشبكي |
| 4950 · 5102 · 5193 | `_bt_cum` · `_bt_ri_coin` · `_bt_detail` | المسار التجريبي: الربح = العادي + المعاد − المحرر · عملات 💠 · الإعادة تنتهي على رقم البطاقة |
| 30778 · 30623 · 30684 · 29226 · 32803 · 32807 | `openReinvestLadder` · `riInject` · `riWithdraw` · `askReinvest` · `stBody` · `stRiSync` (JS) | «🪜 المستوى · الجزء» بالسلّم والنوافذ · نص 🔄 للمتدرج · صندوق 💠 بالنشر |
| 1190 · 864 | `started_of` · `bot_snapshot` | ⏱️ تاريخ تشغيل ثابت لكل كرت (`Holy_BotMeta.json` · «acc:<id>» للمُراكِم) · المعدلات على مدة الربح |
| 30005 · 30009 · 31972 | `stAge` · `stAgeT` · `renderAccum` (JS) | «المدة · منذ MM-DD» بكل كرت + صف ⏱️ بالمُراكِم |
| 19958 · 20004 · 20051 · 30012 | `_arch_record` · `archive_view` · `delete_bot` · `openArchive` (JS) | 🗄️ الأرشيف: يتسجّل لحظة الحذف (`Holy_Archive.json`) · `/api/archive` · بلا مفاتيح |
| 25250 · 25253 | الأزرار | «🔗 الارتباط» (كان «👛 المحافظ») · «🗄️ الأرشيف» بين 🛡️ و📉 |
| 21122 | `app_widget_view` | 📱 الويدجت: ربح التداول (عادي + 💠) بكل الخانات |

| `main_step.py` — السطر | الدالة | الدور |
|---|---|---|
| 272 | `load_instrument_spec` | F11: MarketAPI إذا موجودة · `PublicData.PublicAPI` · `requests` · ما ردّت ⇒ سطر كل 10 د |
| 501 | `_fx_log_flush` | F12: بعد انقطاع ينكتب الباقي من أسطر التنفيذ بس |
| 634 | `_born` | شرط «ما يبدأ إذا خسارة» بأسوأ عمولة (`taker_rate`) |
| 721 · 736 · 749 · 761 · 792 · 816 · 842 | `_rem` · `_ri` · `_ri_pct` · `_ri_tick` · `_ri_pct_sync` · `_ri_convert` · `_ri_pot` | 💠 الدفتر · النسبة حيّة («⚖️») · الحصّالة ⇒ وحدات كاملة · الشراء = الأساس + النمو |
| 1853 (`_finish` 1799) | البيعة | الحصة ⇒ حصّالة الخانة · «💠 [ربح داخلي]» · «البيعة n» · بعد التحرير ينحرر نموّها بيعتها |
| 474 · 884 · 945 · 1005 · 1045 | `amend_order_direct` · `_ri_book` · `_ri_am_settle` · `_ri_am_check` · `_ri_inject` | 💉 الحقن لكل جزء حسب جهته · التعديل بحجم مطلق يتقيّد قبل ما ينرسل · الدفتر بس لمن المنصة تبيّن الحجم |
| 1161 · 1186 · 1202 · 1288 | `_ri_base_sell` · `_ri_handoff` · `_ri_book_wd` · `_ri_withdraw` | ➖ السحب حسب الجهة · العملة للمُراكِم بكلفتها (طابور الشبكي) |
| 1535 · 1573 · 1584 · 1614 · 1654 · 1699 · 1711 | `_ri_rel_plan` · `_ri_release` · `_ri_release_go` · `_ri_release_end` · `_ri_unwind` · `_ri_back_on` · `_ri_sweep` | 🔓 التحرير خطوة خطوة (يكمل بعد انقطاع) · التفكيك · رجوع التشغيل · الكنس |

| أداة الفحص (`devtests/`) | الدور |
|---|---|
| `step/t_ri.py` · `t_inj.py` · `t_wd.py` · `t_rel.py` · `t_ri_dash.py` · `ui_ri.py` | 💠 المحرك (17 · 17 · 13 · 11) · اللوحة (16) · المتصفح (10) — مع انقطاع بكل لحظة |
| `step/run_all.py` | الفحص الشامل بلا وويّا إعادة الاستثمار |
| `t_misc.py` · `ui_misc.py` | طلبات المالك 7-11 (13 · 7) |

## 🪜🔧 v3.36.17 — تصليحات المراجعة (F8 · F9 · F10 · F2) · الجدول بالطول

> 🪜 بس: المحرك المدمج `main_step.py` `9bc6d9e6` ⇒ `e2191856` (1094 سطر) · المحركات السبعة الثانية والتطبيق 1.9 = v3.36.16 بالبايت · التفاصيل بـHANDOFF §٧ر١٠٤.

| السطر | الدالة | الدور |
|---|---|---|
| 37578 · 37593 | `_step_left_orders` · `delete_purge` | F8: 🪜 ما ينحذف إلا إذا تأكدت اللوحة ما بقى أمر له ببصمته — وإلا «⛔ لم يُحذف» وإعادة التشغيل تنطفي |
| 32479 · 32491 | `stPlanHtml` (JS) | الجدول بالطول: بيعة لكل سطر (رقمها · سعرها · بعدها عن الشراء · ربحها) — `tr[data-j][data-k]` |

| `main_step.py` — السطر | الدالة | الدور |
|---|---|---|
| 540 | `_n` | F10: كل رقم بالسجل عشري عادي (بلا «e-05») · الربح بمراتب الدفتر |
| 660 | `_born` | F2: عملات المحفظة `spent` = sq × الشراء ÷ (1 − العمولة) · كل خانة `dq` · `dc` = 0 |
| 767 · 799 | `_finish` | F2: الشراء + باقي الخانة بكلفة وحدة · البيعة على عملاتها بالضبط · اللي ما انباع يبقى للخانة بكلفته |
| 858 | `destruct_now` | F8: يتأكد من المنصة بعد كل إلغاء · نفّذ ⇒ بالدفتر · باقي ⇒ ما ينسحب ويعيد كل 3 ث |
| 997 · 1051 | `monitor_and_recover` · `start_bot` | F9: الحالة تنحفظ قبل أسطر التنفيذ · بوت انسحب (`destruct_done`) ما يتداول أبداً |

| أداة الفحص (`devtests/step/`) | الدور |
|---|---|
| `t_fixes.py` | التصليحات الأربع (11) — كل وحدة تفشل على المحرك قبلها |
| `t_soak.py` · `t_osc.py` | التشغيل الطويل (ساعات · أيام · مفتوح) · سيناريوهات المالك (7) |
| `patches/p03…p07` | التعديلات نفسها كسكربتات استبدال نصي |

## 🪜📈🔢 v3.36.16 — مسافة أول بيعة منفصلة عن المسافة بين البيعات · رفض nan / inf

> 🪜 بس: المحرك المدمج `main_step.py` `5eef7453` ⇒ `9bc6d9e6` (1039 سطر) · المحركات السبعة الثانية والتطبيق 1.9 = v3.36.15 بالبايت · التفاصيل بـHANDOFF §٧ر١٠٣.

| السطر | الدالة | الدور |
|---|---|---|
| 19373 | `_step_layout` | `d1=None` جديد: `sp = bp·(1 + d1 + (k−1)·d)` · بلاه (أو d1 = d) = `bp·(1 + k·d)` بالبت · nan / inf ⇒ لا خانات |
| 19405 | `_step_args` | `step_first_pct` (فارغ = مسافة البيع) · يرفض الصفر والسالب و nan / inf |
| 19435 | `step_plan` | يرفض أي بيعة `sp·(1−f)² ≤ bp` (= شرط المحرك) · التداخل = d1 + (N−1)·d · `args.d1` |
| 19513 | `deploy_step` | يكتب `step_first` · تيليگرام «أول بيعة · بين البيعات» |
| 881 · 5189 · 7666 · 9829 · 19979 | `bot_snapshot` (`scfg.d1`) · `_bt_wallet_def` · `_gd_gather` (أكبر المسافتين) · `_pv_cfg_txt` · `control` (`clone_info.step_first_pct`) | العرض والحارس والاستنساخ |
| 30576 · 32452 · 32471 · 32758 | التفاصيل (صفّين) · النموذج (`st_d1` · `st_d`) · `stBody` · سطر البطاقة (JS) | «📈 مسافة أول بيعة» · «↔️ المسافة بين البيعات» |

| `main_step.py` — السطر | الدالة | الدور |
|---|---|---|
| 505 | `step_layout` | نفس تعديل نسخة اللوحة (الجدول = المحرك — `t_first` ②) |
| 599 · 617 · 629 · 669 | `_born` | `stp["d1"]` من `step_first` قبل أي أمر · بيعة تخسر ⇒ ما يولد (بلا أي أمر · السطر كل 10 د) · سطر الولادة بالمسافتين |

| أداة الفحص (`devtests/step/`) | الدور |
|---|---|
| `t_first.py` · `t_inputs.py` | المسافتين (22) · F7 nan / inf (5) |
| `patches/p01_first_sell_*.py` · `patches/p02_finite.py` | التعديل نفسه كسكربت استبدال نصي (كل نص قديم مرة وحدة · فحص AST) |
| `okxsim.py` (`STEP_ENGINE` · `STEP_CFG`) · `t_core` · `t_faults` · `t_ping` · `t_cut` · `t_findings` · `bt3615_test.py` | المنصة الوهمية والفحوص اللي انكتبت من جديد بعد الضياع (README بنفس المجلد) |

## 🪜 v3.36.15 — الشبكي المتدرج (بوت جديد مشتق من ♾️)

> محرك جديد مدمج `main_step.py` `5eef7453` (♾️ `main.py` والمحركات الثانية والتطبيق 1.9 = v3.36.14 بالبايت) · التفاصيل بـHANDOFF §٧ر١٠٢.

| السطر | الدالة | الدور |
|---|---|---|
| 2483 | `_BOT_KINDS["grid_step"]` | النوع التاسع: دولار · عائلة الشبكة · المحرك `main_step.py` · بلا 💠 |
| 754 | `net_factor` | 1.0 للمتدرج (ربح سجله صافٍ حقيقي) |
| 880 | `bot_snapshot` | `scfg` (N · d · G · Q · P0 · up · الخانات) + شراءات المستوى سطر واحد (`_step_merge_lv`) · التدقيق `step_audit` |
| 19359 | `STEP_MIN_PART` … `STEP_WINDOW` | أقل بيعة 2$ · حد 1500 خانة · 20 بيعة للشراء · 8 على المنصة لكل جهة |
| 19365 · 19373 | `_step_round` · `_step_layout` | الخانات (مستوى · جزء) — **حرفياً** `step_layout` المحرك (v3615_test: 60 إعداد عشوائي) |
| 19405 · 19435 | `_step_args` · `step_plan` | 📋 الجدول قبل النشر (`/api/step_plan` — حساب بس): الربح الصافي للبيعة (متوسط مع خطوة الكمية) · الرفض · الملاحظات · المجاميع |
| 19513 | `deploy_step` | 🚀 النشر: نفس الرفض · سعر البداية ثابت بالإعداد · العملات الحرة تغطي المستويات فوق · المجلد `step_<coin>` |
| 19581 · 19601 | `step_audit` · `_step_merge_lv` | تدقيق الخانات والأوامر · أوامر المستوى المنفصلة سطر واحد بالبطاقة |
| 19967 | `control` | 🪜: يرفض 💠 (`reinvest` · `ri_*`) · ⚔️ (`guard`) · التعديل الحي · `clone_info` ⇐ نموذج المتدرج |
| 4206 · 5432 | `_BT_KINDS` · `_bt_dry_cfg` | 🧪 المسار التجريبي: النوع التاسع · الإعداد = `deploy_step` بالصندوق |
| 31031 · 32647 | `_GRIDS_B64` · `engine_for` | المحرك المدمج (`GRIDS_SRC` · `GRIDS_VERSION`) · `grid_step` ⇐ `main.py` بمجلده |
| 25445 | `updCard` (JS) | بلا شارة 🔄 ولا ⚔️ للمتدرج (والتفاصيل بلا زر الدرع) |
| 23751 | CSS | `.card.sk.k-step{--k-rgb:var(--cyan-rgb)}` — لون البطاقة بالأشكال |
| 32443 · 32479 | `openDeployStep` · `stPlanHtml` (JS) | النموذج + الجدول (صف لكل مستوى · بيعاته وربحها · الرفض بالأحمر · الملاحظات) · 🧪 `btFromForm('step')` |

| `main_step.py` — السطر | الدالة | الدور |
|---|---|---|
| 109 · 488 | `save_json` · `_commit` | حفظ ذري + fsync · التنفيذ = حفظة وحدة + أسطر السجل مرة وحدة (`fx_log`) |
| 505 · 564 | `step_layout` · `_views` | الخانات (= اللوحة) · شكل ♾️ للوحة (`limit_*` / `virtual_*`) مشتق بكل حفظة |
| 599 | `_born` | الولادة: الخانات من الإعداد · مواصفات العملة بكل إقلاع قبل أي أمر |
| 697 · 750 | `_send` · `_resolve_send` | الأمر يُقيَّد (`o`: `cl` · `st:"send"`) قبل إرساله · الرد ضاع ⇒ يسأل بالمعرّف لحد 120 ث |
| 767 | `_finish` | تنفيذ كامل/جزئي ⇒ الجهة الثانية · `fee_dust` (اللي تحت خطوة الكمية يطلع ويا البيعات الجاية) · الربح صافٍ |
| 834 · 934 | `_pull` · `_window` | 8 لكل جهة + هامش 2 · السحب يتأكد من المنصة · الجزئي ما ينلغى · المتجاوَز بسعر السوق ± 0.2% |
| 917 | `_crosses_own` | شراء البوت ما يلاقي بيعه (ولا العكس) |
| 858 · 972 · 1049 | `destruct_now` · `monitor_and_recover` · `start_bot` | 💣 أوامره بس · الدورة كل 3 ث · ⏸️ = أرضية/سقف مثل ♾️ · الأيتام |

| أداة الفحص | الدور |
|---|---|
| `p3375/bt3615_test.py` | 🧪 المحرك بالصندوق · الدولار = الخانات · البطاقة = دفتر المحرك |
| `p3375/ui_3615.js` · `p3375/seed3615.py` · `p3375/lay3615.sh` | المتصفح · البطاقات الثانية نفسها بالبكسل (`seed3615.py` يحتاج `step_harness.py`) |
| ضاعت 6-11 وترجع تنكتب: `step_harness.py` · `t_step.py` · `t_cut.py` · `t_ping.py` · `v3615_test.py` · `m1_step.py` | المحرك على المنصة الوهمية · ⚡ الانقطاع · 📶 البينغ · AST اللوحة · كل البوتات بمحفظة وحدة — كلها نجحت قبل الضياع (§٧ر١٠٢) |

## 🧩 v3.36.14 — أوامر الدوري المفتوحة فوق زر «وقّف الدوري» · 3 أوامر وسلايد

> لوحة بس — المحركات والتطبيق 1.9 = v3.36.13 بالبايت · التفاصيل بـHANDOFF §٧ر١٠١.

| السطر | الدالة | الدور |
|---|---|---|
| 32228 | `skOn` | `.skin > .skv > .skt · .skx · .skf` — الصندوق (أوامر الدوري · صندوق المعدل) بين الأرقام والأزرار للأبد |
| 32251 | `skinUpd` | يقسم الـHTML عند `sk-ft`/`ok-ft` ويكتب الجزء اللي تغيّر بس (`_skt._h` · `_skf._h`) ⇒ الصندوق ما ينعاد رسمه والسلايد يبقى · 32256: لما ينفتح من «⋯» يقيس |
| 23480 | CSS | `.skt,.skf{min-width:0}` — التدفق العادي (الهوامش تنهار مثل قبل ⇒ البطاقات الثانية نفسها بالبكسل) |
| 25531 · 25537 | `rcFit3` | صندوق أوامر الدوري = 3 أوامر بالضبط (أعلى الرابع − أعلى الأول) · ≤3 ⇒ بلا حد · `ResizeObserver` · بعد الخطوط · `_f3` = نفس الأوامر والعرض ⇒ ما يقرأ التخطيط |
| 25601 | `updRecCard` | لما تتغير الأوامر (`_k`) ⇒ `rcFit3` |

| أداة الفحص | الدور |
|---|---|
| `p3374/ui_3614.js` · `p3374/seed3614.py` | المتصفح: فوق الأزرار · 3 بالضبط (وبالخط الكبير) · السلايد بعد إعادة رسم كاملة · ⋯ · صندوق المعدل · البطاقات الثانية |
| `p3374/lay3614.sh` (`layout_dump.js` · `lay_cmp.py`) | كل البطاقات v3.36.13 مقابل v3.36.14 — نفس الأجزاء والمسافات والعرض |

## 🛠️🧩🃏🎨📱 v3.36.13 — تصليحات البينغ الثلاث · أوامر الدوري على الكروت الجديدة · كرت OKX · ألوان OKX · ويدجت التطبيق 1.9

> المحركات: ♾️ `main.py` `0dc81301` ⇐ `a3fd6840` · ➕ `main_plus.py` `8a725fe6` ⇐ `e92e07a5` · 🎚️ `main_range.py` `29fa858f` ⇐ `362b2969` · 💹 `vpath.py` `9bcd71b4` ⇐ `9149f232` · 🔁 `recur.py` `66a83db0` ⇐ `955f932f` · 📉 `dca.py` `c6ecaaee` ⇐ `08ce074c` · 📈 `dca_buy.py` `d60ed160` ⇐ `04445537` · `reinvest.py` نفسه — التفاصيل بـHANDOFF §٧ر١٠٠.

| السطر | الدالة | الدور |
|---|---|---|
| 20767 · 20770 · 20782 | `_WD_E` · `_wd_n` · `app_widget_view` | 📱 ملخص الويدجت (للعرض فقط): يعمل/الكل · ربح اليوم · هذا الشهر · الإجمالي · سطر لكل بوت (رمز · عملة · يعمل · اليوم · الإجمالي) — نفس أرقام الكروت |
| 21349 · 21485 | `do_GET` ⇒ `_app_get` · `/api/app/widget` | مفتاح هذا الموبايل بس (`X-Holy-Device` — بلاه 401 حتى مع جلسة متصفح) |
| 32227 | `skinUpd` | 🧩 `_skxo='*'` افتراضي للدوري ⇒ الدرج الفعلي `el._skxe` (`lots` / `avgbox` بالمعدل) ظاهر من البداية · «⋯ ⇐ 🧩 الأوامر المفتوحة» يخفيه/يرجعه |
| 32436 · 23480 · 28698 | `skO` · CSS `.ok-*` · `#skinRow` | 🃏 شكل OKX: رأس · ربح كبير · شبكة 2×3 · زر أبيض بصف كامل والباقي بإطار · القيم الطويلة تنزل سطر (ولا رقم مقصوص) |
| 24250 · 32149 · 21317 | `html[data-theme="okx"]` · `THEMES` · `LOGIN_PAGE` | 🎨 «OKX أسود» (#000 · #121212 · أبيض · #8c8c8c · أخضر #25a750 · أحمر #ef454a) — وصفحة الدخول |
| 30847 · 30932 | صف «🧩 ويدجت الشاشة الرئيسية» · `appPinWidget` (JS) | لوحة 📱: مضاف ✓ / «📌 أضفه» (`HolyApp.pinWidget()`) / الطريقة اليدوية · «بعد البصمة» إذا القفل شغّال |

| المحرك | التصليح |
|---|---|
| ♾️ `main.py` · ➕ `main_plus.py` · 🎚️ `main_range.py` (+ `vpath.py` `_HG_MAIN_B64`) | `_ow_fly` — الدرجة مشغولة بورقة أمر بالطريق (0.3 درجة) · ورقة للأمر المقابل الثابت (`F`/`K`) ونص البيع `cl2` إذا ضاع رده (`_fyr`) |
| 🔁 `recur.py` · 💹 `vpath.py` | `_resolve_pending`: «ما موجود» بعد 60 ثانية (كان 5) |
| 📉 `dca.py` · 📈 `dca_buy.py` | `_XS` · `_xs_file` · `_xs_save` · `_xs_look` · `_xs_send` · `_xs_settle` — `dca_send_<sym>.json` (`base` · `close` · `grp` · `L<n>`) · `_XS_AMBIG` |

| أداة الفحص | الدور |
|---|---|
| `p3373/v3613_dca.py` | 📉📈 مرة وحدة بالضبط: الأساس/الأمان/الإغلاق × رد ضايع/متأخر/ما وصل × بلا/مع إعادة تشغيل |
| `p3373/ui_3613.js` · `p3373/seed3613.py` | المتصفح: أوامر الدوري على ب/ج/OKX · OKX بكل الأنواع · الألوان · لوحة التطبيق |
| `ci/apk_check.sh` (1.9) | المحاكي: التحديث من 1.8 · أندرويد يعرف الويدجت · المفتاح · «📌 أضفه» ⇒ على الشاشة · الضغط يفتح Holy · مع القفل يطلب أول |

## 🔕🔗📊📶 v3.36.12 — تبديل الشبكة ⇄ المسار بلا تنبيه · إنذار الرقابة الكاذب · «⏮️ الشهر السابق» · فحص البينغ

> المحركات كلها = v3.36.11 بالبايت (لوحة بس).

| السطر | الدالة | الدور |
|---|---|---|
| 3004 | `_rec_notify` | 🔕 الحدث اللي رسالته فاضية (التبديل `hg_park`/`hg_back`) ما ينحسب — «أحداث أخرى» بس للرسائل اللي انقطعت بعد الست |
| 9089 | `link_audit` (S5 «📒 الدفتر ⇄ البوتات») | 🔗 التسامح = 1e-6 + 0.5e-6 × عدد قيود اليوم (تقريب `_rec_ledger_book` لـ6 مراتب بكل قيد) |
| 11189 · 9911 · 11195 | `_prev_month` · `profit_view(…, end=)` · `report_html(days, end=)` | 📊 الشهر السابق كاملاً (آخر يوم + عدد أيامه) · «هذا الشهر»/«آخر 30 يوم» ما تغيّروا |
| 21422 · 21440 | `/api/profit?per=prev` · `/api/report.html?per=prev` | الخادم: `per` = `month` / `prev` / (30 يوم) |
| 24347 · 30035 | `#pcPer` · `pcQ`/`pcPerName`/`pcPerSet` (JS) | ثلاث أزرار متساوية (شبكة 3 أعمدة) · أسماء قصيرة ≤560px · بلا عنوان · `holy_pcper` يقبل `prev` |

| أداة الفحص | الدور |
|---|---|
| `p3372/lat.py` | 📶 البينغ على المنصة الوهمية: كل طلب ذهاب/إياب بالساعة · مهلة 5 ثواني · الرد يضيع · الوصول المتأخر · أقدم من 30 ثانية يرفض |
| `p3372/ping_test.py` | كل المحركات تحت البينغ: المحفظة = الدفاتر · كل تنفيذ مرة · ولا أمر غريب/شبح · أمر واحد بالدرجة |

## ⚡👛 v3.36.11 — الشبكات ما تضيّع ولا تكرّر شي بانقطاع الكهرباء · أول طلب للمسار من المحفظة · شبكة التعاوني من المحفظة

| المحرك المضمّن | البصمة | المصدر |
|---|---|---|
| ♾️ `main.py` · ➕ `main_plus.py` · 🎚️ `main_range.py` | `a3fd6840` · `e92e07a5` · `362b2969` (كانت `0eda1e70` · `6f49f75b` · `d5b7bb91`) | `p3371/eng/` = `patch_cut.py` (`_fx_cl` · `_fx_run` · `_fx_hist`/`_fx_hist_top` · `_fx_log_flush` · `_cu_keep_cl` · المراقبة/WS/سطر التجميع) + `patch_ow.py` (`_ow_file` · `_ow` · `_ow_put` · `_ow_sent` · `_ow_drop` · `_ow_settle` بـ`save_json` · `_ow_reconcile` قبل كنس الأيتام) + `patch_ini.py` (`_ini_open` · `_ini_zero` · `_ini_done` بـ`start_bot`) على `p3371/eng_old/` |
| 💹 `vpath.py` | `9149f232` (كانت `6d1ca33c`) | `p3371/patch_va.py` — `_RQ` · `_wallet_free` · `_w0_take` · `do_step` (أول خطوة من المحفظة) · `_hg_own` (`wq`/`wc`) · `_bal` (`_HG["wal"]`) · `_hg_step` (المفتاح الحي) · `_hg_ready` (`m._ini_zero`) · `set_hg_wallet` بـ`_CTL_KEYS` · ملخّص الفترة `wq`/`wc` · أرشفة `grid_ow_` |
| 💠 `reinvest.py` · 🟢🔴 · 📉📈 | `c1c71940` · `955f932f` · … | ما تغيّرت |

| السطر | الدالة | الدور |
|---|---|---|
| 4068 · 21688 | `va_w0_api` · `/api/va_w0` | 👛 قراءة بس: العملة الحرة بـOKX − اللي تحتاجه البوتات الثانية بنفس المفتاح والعملة ⇒ يأخذ/يشتري الباقي |
| 3955 · 3045 · 3054 | `deploy_va` · `_VA_SET` · `_va_p` | النشر: `first_src` · `wallet_q` · `hg_wallet` |
| 3165 · 3469 · 3691 · 3855 | `_va_gd_txt` · `_va_snapshot` · `_va_control` · `_va_msg` | الكرت/التفاصيل «أول طلب» و«👛 الشبكة من المحفظة» · ⚙️ `set_hg_wallet` · رسائل `w0`/`hg_wal` بالفصحى |
| 5156 | `_bt_wallet_def` | 🧪 محفظة الصندوق فيها عملات لخيارات 👛 |
| 26029 | `_vaW0…` (JS) | زرّين «🛒/👛 أول طلب» · القسمة قبل التشغيل + «✅ تأكيد» · `vd_hgw` · `vs_hgw` |

## ♾️×💹➕🛡️📋📊🧪 v3.36.10 — شبكة التعاوني تنتظر بأوامرها · البلس · الرقابة · الأوامر · فترة التقرير · ربح العملات

| المحرك المضمّن | البصمة | المصدر |
|---|---|---|
| 💹 `vpath.py` | `6d1ca33c` (كانت `10fb72bd`) | `p3370/eng/vpath.py` = `p3370/patch_eng.py` على `p3370/eng_old/vpath.py` — جديد: `HG_DN_CHECK` · `_hg_fix` · `_hg_lockq` · `_hg_live` · `_hg_park` · `_hg_unpark` · `_hg_cfg_changed` · `_hg_dn_tick` · فرع `hg.dn` بـ`_hg_tick` · سقف `_sell` · `qs0` · يحمل `reinvest.py` أدناه |
| 💠 `reinvest.py` | `c1c71940` (كانت `5c221417`) | `p3370/eng/reinvest.py` — `cycle_step()` (= `_cycle_step` باللوحة) و`panel_net_factor` عليه |
| ♾️ ➕ 🎚️ · 🟢🔴 | `0eda1e70` · `6f49f75b` · `d5b7bb91` · `955f932f` | ما تغيّرت (v3.36.9) |

| السطر | الدالة | الدور |
|---|---|---|
| 7224 · 7427 · 7506 · 7846 | `_gd_bot_ids` · `_gd_free_claims` · `_gd_gather` · `_gd_apply` | 🛡️ رقم شبكة التعاوني (`HG`+md5 مجلد `grid/`) · العملة المحجوزة للشبكة المنتظرة · تتبّع أوامرها الحية برقم فترتها · فحص الإلغاء يتخطّى فترة انتهت/تنسحب |
| 3467 · 3686 · 3843 | `_va_snapshot` · `_va_control` · `_va_msg` | كرت التعاوني «⏸️ تنتظر» + دفتر المسار + حصة الشبكة · ⏩ وهي تنتظر · رسائل `hg_park`/`hg_back`/«cfg» |
| 4720 · 4893 · 4755 · 4937 | `_bt_ri_nf` · `_bt_ri_coin` · `_bt_run` · `_bt_summary` | 🧪 عامل البلس = `_cycle_step` · «🪙 ربح العملات» لكل بوت بإعادة استثمار (`gst` · `ri_pct` · `ri_coin`) |
| 20279 · 20231 · 21329 · 31044 | `balances_once` · `ex_orders_view` · `/api/ex_orders` · `exOrdOpen` | 📋 أوامر المنصة بالتفصيل (`ent["ords"]` · لبوتها من بداية رقمها · قراءة بس) |
| 29887 · 29888 · 29889 | `pcQ` · `pcPerSet` · `pcPerName` | 📊 فترة التقرير «هذا الشهر» (`/api/profit?per=month` · `report.html?per=month`) / «آخر 30 يوم» (`holy_pcper`) |

## 🔙 v3.36.9 — محركات الشبكة رجعت لـv3.36.7 (بقرار المالك)

| المحرك المضمّن | البصمة | المصدر |
|---|---|---|
| ♾️ `main.py` · ➕ `main_plus.py` · 🎚️ `main_range.py` | `0eda1e70` · `6f49f75b` · `d5b7bb91` | v3.36.7 بالبايت (`p3368/eng/` · نص الـblob من `p3368/base_v3367.pyw` — `p3369/patch369.py`) |
| 💹 `vpath.py` | `10fb72bd` | v3.36.7 بالبايت (`p3367/vpath.py`) — يحمل `main.py` أعلاه للتعاوني |
| 🟢🔴 `recur.py` | `955f932f` | v3.36.8 (`p3368/eng_new/recur.py`) — باقي |

جدول المحركات بقسم v3.36.8 ⇓ تاريخ (حارس الفجوة) — اللوحة ما تغيّرت غير هالـblobs الأربعة ورقم النسخة.

## 🧱🔒🧪🃏💠 v3.36.8 — حارس الفجوة · الدوري · ربح البيع والشراء بإعادة الاستثمار · شكلا البطاقات ج وب · زر التعاوني

| السطر | الاسم | الدور |
|---|---|---|
| 5341 · 5355 · 5368 | `_bt_ri_nf` · `_bt_ri_held` · `_bt_cum` | 🧪 الشبكة بإعادة الاستثمار: الحصة العادية (دفتر المحرك × عامل الغلاف نفسه) + المعاد استثماره بالدرجات (الحصّالة + النمو × سعر الدرجة − المحقون) = ربح الدورات صافياً — يصعد بس |
| 5379 · 5401 · 5457 | `_bt_run` (`rnf` · `_pop_check` · آخر تسجيل) | 🎞️ العيّنات من `_bt_cum` · علامة لكل تسجيل بالدفتر (بعد كل بيعة يراقب الدفتر لحد ما يسجّلها) · آخر تسجيل بعد آخر نقطة علامته بالنهاية |
| 5473 · 5616 | `_bt_trade` · `_bt_detail` | «💰 ربح البيع والشراء» للشبكة بإعادة الاستثمار من `_bt_cum` · «📦 المفتوح» = الباقي (`od.q` · `od.pot`) · الإعادة نفسها بعلاماتها |
| 4233 · 4096 | `_va_control` (`va_hg_ri`) · `_va_snapshot` (`ri_now`/`rip_now`) | 💠 زر إعادة استثمار التعاوني: يكتب `set_hg_ri`/`set_hg_ri_pct` بس · الرسالة (من فترة الشبكة الجاية لو وحدة شغّالة) · الكرت: إعداد الفترة الشغّالة |
| 40033 · 40038 · 40060 | `vaHgRiChip` · `vaHgRi` · `vaHgRiPrev` | 🖥️ الشارة بصندوق الشبكة (القديم) وبالشكلين · النافذة (تشغيل/إيقاف · النسبة · ربح بيعة وحدة · متى يسري) |
| 45267 · 45268 · 41152 | `uiSkin` (`dash_skin`) · `setSkin` · ⚙️ `#skinRow` | 🃏 شكل البطاقات لهذا الجهاز: القديم (الافتراضي) · ج · ب |
| 45315 · 45323 · 45414 · 45433 · 45435 | `skOn` · `skOff` · `skinUpd` · `skinLockPaint` · `skAct` | الطبقة فوق البطاقة: تنقل الشارت/السلم/الأوامر وترجعها · ترسم بعد كل تحديث · 🔒 · كل زر يضغط زر البطاقة الأصلي · «⋯» · «🗂️ كل التفاصيل» |
| 45577 · 45605 · 45617 · 45637 | `skLadder` · `skVa` · `skRec` · `skAcc` | الرسومات: الأوامر الحية 4+4 + الشريط (والنطاق) · الهدف مقابل القيمة · حلقة الدوري + أوامره + المتوسط · المُراكِم |
| 45647 · 45730 · 45736 · 45745 | `skModel` · `skHead` · `skC` · `skB` | نموذج كل بطاقة من نصها نفسه (10 أنواع · التعاوني رسمتين جنب بعض) · القالبان ج وب |
| 39278 · 44156 · 45261 | `syncCards` · `renderAccum` · `cardLockPaint` | الربط: بعد `updCard` لكل بوت · بعد كل مُراكِم · القفل يلوّن 🔒 الشكل |
| 36639 · 36765 | CSS `.card.sk…` · `.sk-*` | الشكلان (ثيمات اللوحة · بلا تمرير جانبي) |

| المحرك (المصدر `p3368/eng_new/`) | البصمة | التغيير |
|---|---|---|
| ♾️ `main.py` · ➕ `main_plus.py` · 🎚️ `main_range.py` | `4195c621` · `232c41ff` · `08f5183f` | `place_limit_buy`: بعد «حارس الفجوة» — نزّل الشراء تحت `min_price` ⇒ `return False` (3 أسطر) |
| 🟢🔴 `recur.py` | `955f932f` | `_cl` بالثانية كاملة · `_ctl_fresh(state)` أول سطر بـ`run_cycle` |
| 💹 `vpath.py` (`p3368/vpath.py`) | `ecb011f2` | بس `_HG_MAIN_B64` = `main.py` الجديد |

## 💹🔒💠 v3.36.7 — فحص مسار القيمة الشامل (+ خللين بالمحرك) · قفل البطاقات (اختياري) · إعادة استثمار الجرد من النشر

| السطر | الاسم | الدور |
|---|---|---|
| 17323 · 17337 · 17399 | `deploy` (`_ri` · `cfg["reinvest"]`/`cfg["reinvest_pct"]`) | 💠 نسبة إعادة الاستثمار من نموذج النشر (0–100 · 100 افتراضياً · الرفض بالفصحى قبل المجلد) ⇒ الإعدادات ⇒ `launch()` يشغّل `reinvest.py` من أول لحظة · سطر تيليغرام ورسالة النشر · DEMO يتجاهلها |
| 31986 · 31992 | `control` (`clone_info`) | 📋 «انسخ الإعدادات» يحمل `reinvest`/`reinvest_pct` |
| 5768 · 5803 · 6110 | `bt_prep` · `_bt_dry_cfg` | 🧪 «💠 يعمل بإعادة الاستثمار X% من أول دورة» — الاختبار يبني إعداداته بـ`deploy()` نفسه ⇒ الصندوق يشغّل الغلاف بنفس النسبة |
| 44733 · 44741 · 45278 | `gridFormBody` · `nRiSync` · `#n_ri`/`#f_ri`/`#n_rip` | 🖥️ نموذج نشر الجرد (♾️ · ➕ · 🎚️): «💠 إعادة الاستثمار من البداية» + النسبة |
| 45255 · 45769 · 45780 · 45782 | `CLK` · `uiCardLock` (`dash_clock`) · `cardKey` · `cardLocked` · `cardLockPaint` · `cardLockDeco` · `cardLockFlip` · `cardLockAll` · `uiCardLockToggle` · التقاط `click` | 🔒 القفل لكل جهاز · زر 🔒 برأس كل بطاقة (`.lkwrap` مع الحالة) · النقرة داخل بطاقة مقفلة تنحجب قبل أزرارها (ولا طلب) · 🔒 يفتح هاي البطاقة دقيقة (كل استعمال يجدّد) · 🔓 يقفلها · كل ثانية يعيد الرسم |
| 39276 · 44077 · 41177 | `syncCards` · `renderAccum` · ⚙️ `bCLock` | `cardLockDeco` بعد بناء كل بطاقة (البوتات · المُراكِم) · «🔒 قفل البطاقات (لهذا الجهاز)» بـ«🛡️ الحماية والتشغيل» |
| 36631 · 36636 | `.lkbtn` · `.card.lk` · `.lkwrap` | الزر · أزرار البطاقة المقفلة باهتة · الحالة والقفل سوية لو التفّ الرأس |

| الاسم | سطر `p3367/vpath.py` | الدور |
|---|---|---|
| `_ctl_merge` · `_ctl_fresh` · `run_cycle` (أول سطر `_ctl_fresh(state)`) | 70 · 84 · 2458 · 2460 | 🔒 زر كتبته اللوحة بين قراءة الحالة من الملف وأول حفظ ما يضيع (الدمج يحتاج المفاتيح «مرئية» مرة — صارت تنقرا قبل أول حفظ) |
| `_cl` · `_place` · `_resolve_pending` | 330 · 338 · 374 | 🔒 رقم الأمر = البوت + النوع + **الثانية كاملة** + عدّاد (كانت «% 100000» تتكرر كل ~28 ساعة ⇒ الرد الضايع ينطابق على أمر قديم منفّذ وينحسب مرتين) |

## ♾️×💹 v3.36.6 — التعاوني: مسار القيمة تحت سعر التشغيل · الشبكة اللانهائية نفسها فوقه

| السطر | الاسم | الدور |
|---|---|---|
| 3573 · 3605 · 3615 · 3625 | `_VA_SET` (`hg_pct`/`hg_usd`/`hg_ri`/`hg_ri_pct`) · `_va_hg` · `_va_hg_nf` · `_va_hg_grid` | المفاتيح الحية · إعدادات التعاوني (الحماية + درجة + دولار — وإلا None = 🛡️ v3.36.5) · معامل الربح الصافي (`net_factor` نفسه) · أوامر الشبكة وذاكرتها من `grid/grid_state_<SYM>.json` (قراءة بس) |
| 3762 · 3962 | `va_plan` · `_va_plan_hg` | 📋 تحت سعر التشغيل جدول المسار نفسه بلا شبكة · فوقه سلّم الشبكة (سعر التشغيل × (1+الدرجة)ⁿ · كمية الدرجة · ربح الدورة الصافي) |
| 3997 · 4219 · 4383 · 4483 · 4649 | `_va_snapshot` · `_va_control` (`va_set`) · `_va_msg` · `deploy_va` · `va_plan_api` | الكرت (`hg`: on · ep · n · rel/ri · q · `c_live`/`cash` · `live` · `grid` · `last`/`hist`) · ⚙️ حقول الشبكة (`set_hg_*` · الدرجة/إعادة الاستثمار من الفترة الجاية) · ⏩ مرفوض أثناء الشبكة · الرسائل `hg_on`/`hg_sell`/`hg_off` · النشر + الرفض · جدول النشر |
| 3168 · 9348 · 48427 | `_rec_ledger_book` · `_gd_free_claims` · `delete_purge` | 📒 «♾️ مسار القيمة — ربح الشبكة #» · 🤝 العملة الحرة أثناء الفترة = الحيّة − المحجوزة ببيعات الشبكة · 🗑 ينتظر 75 دورة + يلغي أوامر الشبكة بمعرّفها من `grid/config_<SYM>.json` |
| 39754 · 39874 · 39928 · 40066 · 40092 · 40290 | `VA_HINT.grid` · `buildVaCard`/`updVaCard` (`.vatag.hgtag` · `.vahg`) · `vaSettings` (`#vs_hgp`/`#vs_hgu`/`#vs_hgr`/`#vs_hgrp`) · `vaDetails` · `vaFormBody` (`#vd_hgp`/`#vd_hgu`/`#vd_hgr`/`#vd_hgrp`) | 🖥️ العلامة «♾️×💹 تعاوني» · صندوق الشبكة · العملة والكلفة الحيّة · ⚙️ · ⚙ · 🚀 |

| الاسم | سطر `p3366/vpath.py` | الدور |
|---|---|---|
| `_HG_MAIN_B64` · `_HG_RI_B64` · `HG_FEE` · `HG_GRACE` · `_hg_cfg` · `_hg_nf` | 1078 · 1576 · 1074 · 1075 · 1872 · 1882 | `main.py`/`reinvest.py` من اللوحة بالبايت · عمولة الصانع 0.0008 · مهلة 60 ث · الإعدادات (درجة 0.1–20% · دولار · إعادة استثمار) · المعامل الصافي |
| `_HgCwd` · `_HgTrade` · `_hg_refresh` · `_hg_sum` · `_hg_own` · `_hg_credits` | 1893 · 1919 · 1949 · 1997 · 2016 · 2026 | `cwd = grid/` لكل نداء · كل أمر ينكتب بـ`clOrdId` قبل إرساله (`grid/hg_ledger.json`) · مصيره من المنصة · المجاميع (qb/qs/B/S) · عملة الشبكة = عملة المسار بس (`balance_direct`) · رصيد إعادة الاستثمار |
| `_hg_write_cfg` · `_hg_files` · `_hg_import` · `_hg_unload` · `_hg_ready` | 2035 · 2047 · 2062 · 2094 · 2104 | `grid/config_<SYM>.json` (`min_price` = `forced_base_price` = سعر التشغيل · `bot_id` `HG…`) · كتابة الملفين · التحميل بنفس العملية (`exec` بـ`__builtins__` المحرك · `install()` لإعادة الاستثمار) · التفريغ · الجاهزية + بداية الشبكة |
| `_hg_step` · `_hg_pause` · `_hg_book` | 2187 · 2225 · 2238 | دورة الشبكة = حلقة `start_bot` (الإعداد من ملفه · حقول التحكّم · السعر · المراقبة كل 5 ث) · ⏸ إيقافها نفسه · تسجيل ربحها (`rel` × `nf` · `ri`) بـ`cycles_log` |
| `_hg_want` · `_hg_enter` · `_hg_archive` · `_hg_drain` · `_hg_fold` · `_hg_tick` | 2278 · 2288 · 2307 · 2327 · 2376 · 2424 | يدخل؟ (فوق سعر التشغيل) · فترة جديدة (تنحفظ قبل أي أمر) · `grid/old/` · الانسحاب (المهلة · مراقبة أخيرة · إلغاء · كل أمر نهائي) · الدمج (`Q1 = q0+qb−qs` · `C1 = c0+(B−S)+الربح` · تسوية) · الدورة «2ج» |
| `_CTL_KEYS` (`set_hg_*`) · `run_cycle` | 48 · 2458 | المفاتيح الحية · الانسحاب قبل الحذف وبيع الكل · ⏩ مرفوض · دورة الشبكة قبل دورة إعادة شراء v3.36.5 |

## 🛡️ v3.36.5 — مسار القيمة: لا شراء فوق سعر البداية (اختياري · الوضعين)

| السطر | الاسم | الدور |
|---|---|---|
| 3573 · 3596 · 3634 · 3693 | `_VA_SET` (`guard_on`/`guard_pct`) · `_va_gd` · `_va_p0` · `_va_gd_txt` | المفاتيح الحية · الحماية تعمل؟ + البُعد (بالنسبة = `drop_pct` · بالوقت = `guard_pct` 0.5–50) · سعر البداية كما يقراه المحرك (`p0` · وإلا أول خطوة · وإلا السعر الآن) · سطر 🛡️ بالإعدادات |
| 3762 · 3820 | `va_plan` · `rebuys` | 📋 الجدول = المحرك: نفس الحالة (Q · C · المستوى · الهدف · n · التذاكر) ⇒ صفوف 🔁 إعادة الشراء بسعر كل تذكرة · صفوف 🛡️ المرفوضة · `rb_px` على البيع · `plan["guard"]` |
| 3997 · 4219 · 4383 · 4483 · 4649 | `_va_snapshot` · `_va_control` (`va_set`) · `_va_msg` · `deploy_va` · `va_plan_api` | الكرت (`guard_on` · `p0` · `above` · `rb`/`rb_n`/`rb_q` · `gd_skips` · `rb_why` · إرشاد `guard`) · ⚙️ المفتاح والبُعد · الرسائل (إعادة شراء · لا شراء فوق البداية · مؤجّلة + السبب · بيعة فوق البداية) · النشر · جدول النشر |
| 39754 · 39774 · 39821 · 39874 | `VA_HINT`/`VA_ACT` · `vaActTxt` · `vaRowAct` · `buildVaCard` | 🖥️ إرشاد 🛡️ · نص الحدث · صفوف «🔁 يعيد شراء»/🛡️ بالجدول · سطر 🛡️ بالكرت |
| 40066 · 40092 · 40276 · 40290 · 36454 | `vaSettings` · `vaDetails` · `vaGuardSync` · `vaFormBody` · `tr.rebuy`/`tr.guard`/`.vahint.guard` | ⚙️ `#vs_guard`/`#vs_gpct` · ⚙ التفاصيل · 🚀 `#vd_guard` + `#vd_gpct` (بالوقت بس) · الطلب · الأنماط |

| الاسم | سطر `p3365/vpath.py` | الدور |
|---|---|---|
| `_gd_on` · `_gd_dist` · `_p0` · `_above` | 579 · 583 · 590 · 599 | الحماية · البُعد · سعر البداية (+ البوتات القديمة: أول خطوة أو السعر الآن) · فوق البداية؟ (`px > p0·(1+1e-9)`) |
| `_rb_add` · `_rb_wait` · `_rb_tick` · `_rebuy` | 604 · 620 · 629 · 665 | تذكرة لكل بيعة فوق البداية (أوطى بمستوى · بس إذا فوق البداية) · التأجيل (60 ث · إشعار واحد لكل سبب) · فحص كل دورة بالوضعين (طافية/تحت البداية ⇒ تنمسح) · أمر الإعادة (أقصى أمر يقسّم · الميزانية · المكابح · الدولار · الغبار) |
| `_commit` · `do_step` · `settle` | 745 · 781 · 930 | `p0` بالخطوة الأولى · فرع الحماية قبل النطاق (يرفض الشراء فوق البداية — الهدف ما يتقدّم · بالنسبة المستوى ما ينحسب) · `rb` بالتسوية (بلا `_commit` · صف `rebuy`) · بيع الكل يمسح `p0` والتذاكر |

## 🧪 v3.36.0 — الاختبار على مسار تجريبي (محرك البوت نفسه بصندوق مغلق)

| السطر | الاسم | الدور |
|---|---|---|
| 4736 · 4786 · 4994 | `_bt_path` · `_BtEx` · `_BtClock` | المسار (يرجع لنفس البداية · تقلّب العملة) · المنصة التجريبية بقواعد OKX · الساعة الافتراضية (القفز لنقطة السعر الجاية · زمن الطلب) |
| 5096 · 5275 · 5290 | `_bt_fakes` · `_bt_seal` · `_bt_exec` | العالم المزيّف للمحرك (okx · requests · urllib · websocket · queue · socket · time · datetime · json) · العامل بلا شبكة · تشغيل المصدر كبرنامج رئيسي (وغلاف إعادة الاستثمار) |
| 5379 · 5582 · 5616 | `_bt_run` · `_bt_summary` · `_bt_detail` | مسار واحد بالمحرك المدمج (`engine_for`) · أرقامه (المحفظة · المحقق · العمولات · الهبوط · الرفض) · بيانات الإعادة |
| 5651 · 5687 · 5713 · 6110 | `_bt_spec` · `_bt_src` · `_bt_wallet_def` · `_bt_dry_cfg` | قواعد العملة (+ `spec.json`) · المصدر نموذج/بوت · المحفظة المقترحة · الإعدادات بالنشر الحقيقي على جذر مؤقت (داخل العامل) |
| 5768 · 5829 · 6016 · 6075 · 6090 · 6150 · 5944 | `bt_prep` · `bt_start` · `bt_status` · `bt_path` · `bt_stop` · `_bt_child` · `--holy-bt` | واجهات `/api/bt_*` · العمّال (أولوية منخفضة · اختبار وحد) · التقدّم والملخص · العامل نفسه · مدخله بنفس الملف |
| 40373 · 40379 · 40382 · 40423 · 40446 · 40479 · 44733 · 36485 | `btFromForm` · `btFromBot` · `btOpen` · `btGo` · `btResults` · `btPlayer` · `gridFormBody` · `.btov` | 🖥️ الأزرار · النافذة فوق النموذج · البدء · الملخص والأعمدة · الإعادة المتحرّكة · حقول نموذج الشبكة · الأنماط |

## 🗑 v3.35.2 — حذف بوت مسار القيمة يخيّرك (بيع العملات أو إبقاؤها)

| السطر | الاسم | الدور |
|---|---|---|
| 4144 · 4153 · 4166 | `_va_del_all` · `_va_del_set` · `_va_del_of` | ملف الحذف المعلّق `Holy_VaDelete.json` (المجلد + `bot_id`) · قراءة/كتابة ذرّية · `bot_id` غريب ينرمى |
| 4176 · 4188 · 4198 | `_va_del_abort` · `_va_del_do` · `_va_del_tick` | الإلغاء (يمسح `rq_exit` + تيليغرام) · الحذف `delete_purge` بخيط · المتابعة كل دورة: ينتظر البيع ⇐ يحذف / بقت عملات أو 15 دقيقة ⇐ يلغي |
| 4219 · 34315 | `_va_control` (`va_exit_delete`) · `notifier_loop` | يكتب `rq_exit` + المعلّق · يشغّل المتوقف للبيع بس · سطر واحد يستدعي `_va_del_tick` لبوتات مسار القيمة |
| 40005 · 40026 · 40027 · 44626 · 36466 | `vaDelete` · `vaDelSell` · `vaDelKeep` · `confirmPurge` · `.vadel` | 🖥️ النافذة بالأرقام والخيارين · 🗑 الدرج يحوّل بوت مسار القيمة لها · الأنماط |

## 👆 v3.35.1 — اضغط مستوى شراء ⇒ البيع من عنده · «لو بعت الكل هنا»

| السطر | الاسم | الدور |
|---|---|---|
| 3726 · 3762 · 4649 | `_va_sim_step` (`lot`) · `va_plan` (`at` ⇐ `up_at`/`at` · `res`/`want`) · `va_plan_api` (`dir` حي قراءة بس · `at`) | البيع بوحدة المنصة · جدول البيع من مستوى مختار · النتيجة لو بعت الكل |
| 39775 · 39821 · 39840 · 39845 | `vaPlanHTML` · `vaRowAct` · `vaPlanPut` · `vaPlanJump` | 🖥️ الجدولين + العمود + الملخص · تسميات «⏭️ يعبر»/«🔒» · يحفظ التمرير · ينزل لجدول البيع بعد الضغط |
| 39848 · 39854 · 39860 · 40338 · 36458 | `vaPlanPick` · `vaPlanLive` · `vaPlanLiveAt` · `vaPlanFetch` · `.vapltbl tr.pk` | الضغط/الرجوع · النافذة الحيّة (يعيد الحساب لما يتغيّر مركز البوت) · قبل التشغيل · الأنماط |

## 📉📈 v3.35.0 — مسار القيمة «بالنسبة» + 📋 الجدول

| السطر | الاسم | الدور |
|---|---|---|
| 3704 · 3709 | `_va_pm` · `_va_next_line` | البوت بالنسبة؟ · سطر «الخطوة القادمة» بالرسائل (موعد أو سعرا المستويين القادمين) |
| 3726 · 3762 | `_va_sim_step` · `va_plan` | 📋 خطوة المحرك حرفياً (العمولة · السنتات · أقصى أمر · الميزانية · أقل كمية · فوق الكلفة) · الجدول نزولاً لحد امتلاء الميزانية وصعوداً — قبل التشغيل أو من حالة البوت |
| 4649 · 35715 · 3997 | `va_plan_api` · `/api/va_plan` · `_va_snapshot` | جدول النشر (حساب بس) · الكرت: `plan` · `trigger` · `drop_pct`/`rise_pct` · `anchor`/`lvl` · إرشاد «wait» |
| 39750 · 40259 · 40338 | `VA_DEFP`/`VAP_HELP` · `vaTrig` · `vaPlanFetch` | 🖥️ الإعدادات المقاسة بالنسبة · اختيار «بالنسبة/بالوقت» · الجدول يتبع الحقول |
| 39775 · 39866 · 36444 | `vaPlanHTML` · `vaPlanModal` · `.vaplan` | رسم الجدول (ملخص + نزول + صعود) · نافذة «📋 جدول» الحيّة · الأنماط |

## 🛤️ v3.34.0 — بوت «مسار القيمة» (Value Averaging)

| السطر | الاسم | الدور |
|---|---|---|
| 2995 · 3082 | سطر `rec_va` بـ`_BOT_KINDS` · `_REC_USD` | 📐 النوع الجديد (عائلة `rec` · ربح دولار · `VA_SRC`) · الأنواع الدولارية بعائلة الدوري — الدفاتر والخسائر والرقابة تقرا منها |
| 3578 · 3582 · 3654 · 3665 | `_is_va` · `_va_p` · `_va_pos` · `_va_next_tgt` | التعرّف على البوت · الإعداد الحي (`set_*`) وإلا الإنشاء (= `P` بالمحرك) · الكمية/الكلفة من `lots[P]` · الهدف القادم |
| 3672 · 3997 | `_va_cfg_txt` · `_va_snapshot` | ⚙️ سطر الإعدادات بالفصحى (التقارير والكرت) · بيانات الكرت (الهدف · القيمة · الفرق · النطاق · ماذا سيفعل · المحقق/غير المحقق · الميزانية · الخطوات · العمولات) |
| 4219 · 4383 · 4483 | `_va_control` · `_va_msg` · `deploy_va` | ⏸/▶️ · ⚙️ (تحقق) · ⏩ · ✋ (البوت حي) · رسائل تيليغرام/🔔 بالفصحى · النشر (تحقق كامل · مجلد `va_<العملة>`) |
| 3249 · 3352 · 3457 · 25210 | `_rec_snapshot` · `_rec_control` · `_rec_msg` · `_gd_rec_scan` | توجيه أول سطر لدوال مسار القيمة · 🛡️ الرقابة (العنوان · الميزانية من `_va_p`) |
| 48624 · 47363 · 48622 · 35978 | `engine_for` · `_VA_B64`/`VA_SRC` · `VA_VERSION` · `/api/deploy_va` | المحرك المدمج `vpath.py` (بصمة `9149f232` — v3.36.11 💹: 👛 من المحفظة + ⚡) · نقطة النشر |
| 39748 · 39765 · 39874 · 39928 | `VA_DEF` · `vaChart` · `buildVaCard` · `updVaCard` | 🖥️ الإعدادات الافتراضية المقاسة · رسم الهدف مقابل القيمة + خط التصحيح · الكرت |
| 40028 · 40066 · 40122 · 40300 · 36425 | `vaExit` · `vaSettings` · `openDeployVa`/`vaMode` · `vaPreview` · `.card.va` | ✋ بيع الكل (النتيجة المتوقعة) · ⚙️ الإعدادات الحية · 🚀 النشر بالوضعين · المعاينة · الأنماط |

## 🏦🗞️📖 v3.33.0 — مؤشرات المحترفين · الاقتصاد والأخبار · 🌋 · الدليل بالفصحى

| السطر | الاسم | الدور |
|---|---|---|
| 18849 · 18893 · 18919 · 18946 | `PRO_FILE` · `_pro_ls` · `_pro_tk` · `_pro_pc` | 🏦 `Holy_Pro.json` · ⚖️ اللونغ/الشورت · 🐂 الشراء العدواني (عقود) · 🎲 بوت/كول — OKX العام كل 6 س |
| 18971 · 19007 | `_pro_dv` · `_pro_mv` | 🌡️ DVOL من Deribit (صفحات منذ 2021 · كل ساعة) · 🔗 MVRV من CoinMetrics (لكل عملة · «na» أسبوع) |
| 19067 · 19315 · 19345 | `_pro_*_sig` · `_pro_grade` · `_pro_volx` | الإشارات من التاريخ اللي قبل اليوم بس · 🎯 الصدق مقابل الصدفة (`_fc_grade`) · حجم الحركة بعد علامة (×) |
| 19383 · 19413 | `_pro_coin` · `_pro_rows` | 🪙 شارات العملة ⚖️🐂🔗 · صفوف كتلة «المحترفون» + 🧭 التمركز |
| 19674 · 19872 | `_pro_cal` · `_cal_row` · `_cal_name` | 📅 ForexFactory (أمريكي عالي التأثير · يتراكم) · يوم ساخن · أسماء عربية · تقلب أيام الأحداث |
| 19907 · 19960 · 20017 · 20064 · 20083 | `_dta_read` · `_pro_vix`/`_pro_us10`/`_pro_epu` · `_dxy_of`/`_pro_dxy` · `_pro_gpr` · `_pro_tone` | قارئ Stata 118/119 · CBOE/الخزانة/EPU (CSV) · DXY بمعادلة ICE من أسعار المركزي الأوروبي · GPR · GDELT |
| 20112 · 20157 · 20201 | `_mac_sig` · `_mac_rows` · `_pro_move` | 🗞️ إشارات الاقتصاد + 🧭 مزاج المخاطرة · 🌋 الحركة القادمة (العلامات المقيسة بس) |
| 20220 · 20293 · 20344 | `pro_tick` · `_pro_build`/`pro_view` · `_pro_rel` · `pro_loop` | كل مصدر بوقته · من المحفوظ · 🎯 بـ`fc_fetch` كل نص ساعة · حلقة مستقلة (ما تأخر 📊) |
| 20407 · 20651 · 20658 | `_GUIDE_SECS` · `_GUIDE` · `guide_audit` · `guide_view` | 📖 الأقسام والمداخل (38 · بالقياس) · التدقيق · `/api/guide` |
| 41292 · 41304 · 41318 · 41286 | `indPro`/`indBlk` · `indP`/`indPDet` · `openGuide`/`gdRender` · `numIso` | 🖥️ الكتلتان (تنطوي · تنحفظ) · شارات وتفاصيل العملة · نافذة الدليل · الأرقام معزولة بالنص العربي |

## 🌐🧲📐 v3.32.0 — مؤشرات السوق · التجميع والتصريف · القوة مقابل البيتكوين · قاعدة البوتات

| السطر | الاسم | الدور |
|---|---|---|
| 2966 · 2978 · 3002 | `_BOOKS` · `_BOT_KINDS` · `_kinds` | 📐 قاعدة البوتات: الدفاتر (محطات الطريق) · سطر لكل نوع (عملة الربح · العائلة · ملف الحالة · المحرك · الطريق) · القوائم منه |
| 3009 · 3030 · 3079 | `kind_route` · `kinds_audit` · `_REC_T`/`_NONGRID`/`_LOSS_T` | الطريق بكلام · الرقابة «📐 قاعدة البوتات» (أول قسم بـ`link_audit` 6577) · القوائم المنشتقة |
| 18477 · 18492 · 18513 · 18549 | `MKT_FILE` · `_mkt_stable` · `_mkt_cb` · `_mkt_cg` | 🌐 `Holy_Market.json` · 💵 DefiLlama (6 س) · 🇺🇸 كوينبيس ÷ OKX × USDT (5 د + إغلاقات يومية) · 🌐 CoinGecko (15 د + لقطة يومية) |
| 18580 · 18650 · 18674 | `_mkt_build` · `mkt_tick` · `_mkt_rel` | الصفوف + 🧭 الجو العام · ويّا حلقة المؤشرات · 🎯 صدق 💵/🇺🇸 على البيتكوين بعد 7 أيام (بـ`fc_fetch`) |
| 18721 · 18782 | `_xc_ad` · `_xc_ad_at` · `_xc_rs_at` · `xc_coin` | 🧲 A/D + OBV مقابل السعر (20 يوم) · 💪 العملة ÷ BTC (7/30 + متوسط 20) · صدق 14 يوم — بـ`fc_coin` (`out["x"]`) |
| 41278 · 41337 | `indMkt` · `indX` · `indXDet` | 🖥️ نافذة 📊: كتلة 🌐 تحت الخوف والطمع · شارات 🧲/💪 · «➕ مؤشرات إضافية» |

## 🔔💰 v3.31.1 — مركز الإشعارات الشراء/البيع بس · محفظتي بالموبايل مرتّبة

| السطر | الاسم | الدور |
|---|---|---|
| 7167 · 7202 | `_FEED_SKIP` · `feed_all` | 🔔 أسطر سجل البوت اللي ما تطلع إشعار: عبور/حجز الإيقاف · **`[انتظار مؤقت]`** (تبقى بسجل البوت 📜) |
| 45410 · 45415 · 45420 | `fxChip` · `fxRow` · `openWalletView` | 💰 صف العملة شبكة `.fxr` (الحاسوب سطر · الموبايل سطرين) · الصفر رمادي |
| 37827 | CSS `.fxr` | الأعمدة: `i n q p c v` · ≤ 600px `"i n p v" "i q q c"` · `.nofx` (USDT) · ≤ 380px |

## 🔔📊 v3.31.0 — إشعارات الأسعار لحالها · تنبيهات المؤشرات لحالها (قبل الحركة) · التطبيق 1.8

| السطر | الاسم | الدور |
|---|---|---|
| 25120 | `pxa_tick` | 🔔 حركة السعر بس (انشال منها «📊 صعود/نزول قوي») |
| — | `INA_FILE` · `INA_SENS` · `ina_cfg` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: `Holy_IndAlerts.json` · الحساسيات (هادئة · متوسطة · حساسة) · وين توصل · الحد اليومي |
| 25101 | `_ina_sq` | ⚡ الانضغاط على شموع الساعة (قراءة 📊) — `_ina_rel` و`_ina_levels` أُزيلتا v3.36.68 · ⚡ الانضغاط على شموع الساعة المسكّرة · 📏 الصدق مقابل الصدفة · 🧱 أقرب دعم/مقاومة |
| — | `ina_tick` · `_ina_send` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: 🔄 الانقلاب · ⚡ الانضغاط · 🧱 القرب ⇒ رسالة لحالها (نوع `ind` · `go=ind`) |
| — | `ina_set` · `ina_test` · `ina_view` · `ina_set`/`ina_test` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: الإعدادات والتجربة واللوحة |
| 17923 | `indic_loop` | يحدّث المؤشرات كل 5 دقائق بس إذا هي شغّالة (v3.36.68: بلا التنبيهات القديمة) |
| — | `inaPanel` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: القسم الثاني بـ⚙️ «📈 شريط الأسعار» |
| 48997 | `APP_APK_CODE` · `APP_APK_NAME` | التطبيق 1.8 (code 9) |
| 42821 | `pcKpi` | 📊 لوحة التقارير: `data-x` لخانة «🪙 تداول العملات الإجمالي» بالموبايل · الاسم المختصر ≥ 1280px (CSS `.pc-kpi.stats`) |

## 🖨️ v3.30.0 — التقرير المصوّر من جديد · 🪙 ربح تداول العملات · 💵 المُراكِمات يوم بيوم · 📆 الشهري × أيام الشهر

| السطر | الاسم | الدور |
|---|---|---|
| 14565 | `COINTR_FILE` · `ACCPL_FILE` · `_CT_T` | `Holy_CoinTrade.json` (تداول العملات) · `Holy_AccProfit.json` (ربح المُراكِمات) · DCA البيعي والدوري البيعي |
| 14575 · 14590 · 14625 | `_ct_events` · `_ct_backfill` · `coin_trade_tick` | كل دورة (المحرر + المعاد) بيومها · أول مرة الباقي من دفتر العملات · يشتغل ويّا `coin_ledger_tick` (نفس القفل) |
| 14702 · 14747 | `coin_trade_period` · `coin_trade_all` | لكل عملة · لكل بوت · لكل يوم — للشريط واللوحة والتقرير و`/api/ctrade` |
| 14752 · 14861 | `acc_pl_tick` · `acc_pl_period` | ربح بيع المُراكِمات بيومه (ويّا المنتهي) — يشتغل بحلقة الدفاتر وقبل «إنهاء» المُراكِم |
| 17006 · 17088 | `trade_book` · `trade_stats` | 📆 الشهري × أيام الشهر · `mtd` هذا الشهر · `months` كل شهر |
| 13234 | `profit_view(…, start_hint)` | التقرير يبدي من أول يوم بيه أي ربح · `tot.ctrade` للوحة 📊 |
| 13641 · 13663 · 13763 | `_rep_src_donut` · `_rep_map_svg` · `report_html` | 🍩 المصادر · 🗺️ لقطة الخريطة · التقرير كله |
| 35410 · 37991 · 39340 · 42821 | `/api/ctrade` · `#stCtD`/`#stCtA` · `ctModal` · `pcKpi` | الخانتين (12 خانة · 6 بالصف) · نافذة كل بوت · لوحة 📊 |

## 🔮 v3.29.0 — التوقعات من الصفر: نفس مؤشرات 📊 على شموع أطول + شارة صدقها · 🔮 بالشريط الأول فوق 📊

| السطر | الاسم | الدور |
|---|---|---|
| 20703 | `FC` · `FC_H` · `FC_TFS` · `FC_TRD` · `FC_BT` · `FC_WARM` · `FC_VER` · `_FC_X` | المدايات (يوم ← 4H · أسبوع ← 1D · شهر ← 3D · 3 أشهر ← 1W) · شموع الاتجاه · حدود فحص الماضي · نسخة الحساب · الإضافات |
| 20911 · 20968 | `_fc_cache` · `fc_candles` · `fc_candles4` · `_fc_group` | شموع اليوم (5.5 سنين) و4 ساعات (250 يوم) — التاريخ مرة وبعدها الجديد · 3 أيام وأسبوع (الاثنين) من اليومي |
| 20999 · 21028 · 21053 · 21062 | `_fc_lcf` · `_fc_lc` · `_fc_nw` · `_fc_sq` | 🧠 Lorentzian · 〰️ Nadaraya-Watson (ما يعيد الرسم) · ⚡ الانضغاط |
| 21074 · 21096 | `_fc_pack` · `_fc_read` | حزمة سلاسل لمدى واحد (📊 `_i2_series` + الاتجاه + الإضافات) · القراءة عند شمعة = 📊 `_i2_signals` + الإضافات (نفسها للحاضر والماضي) |
| 21137 · 21148 · 21166 | `_fc_vote` · `_fc_grade` · `_fc_bt` | 🗳️ «X من N» · 🎯 الشارة مقابل الصدفة (فترات مستقلة) · فحص الماضي المحفوظ (يكمّل من آخر شمعة) |
| 21220 · 21238 · 21265 | `_fc_rq` · `_fc_rcal` · `_fc_levels` | 📏 النطاق (تعيير نص · فحص نص) · 🧱 الدعم والمقاومة |
| 21279 · 21299 · 21330 | `_fc_fng` · `_fc_fund` · `_fc_track` | 😨 الخوف والطمع (12 ساعة) · 💸 التمويل (8 ساعات · 3 أشهر) · 📒 السجل الحي |
| 21362 · 21433 · 21486 · 21510 · 35301 | `fc_coin` · `fc_fetch` · `fc_api` · `fc_loop` · `/api/forecast` | عملة وحدة (4 مدايات) · كل العملات (النافذة تتعبّى وحدة وحدة) · كل نص ساعة (يبدي بعد 90 ث) |
| 38037 · 41505 · 41510 · 41543 | `#fcBtn` بالشريط الأول · `fcAlign` · `openFc` · `fcRender` | الزر فوق 📊 بنفس العرض · النافذة المختصرة (4 سطور) · التفاصيل مدى مدى |

## 🧮 v3.28.1 — خطأ الرقابة «💰 دفتر الربح» (تقريب نصيب المُراكِمات)

| السطر | الاسم | الدور |
|---|---|---|
| 2762 · 2809 | `accum_tick` | نصيب كل مُراكِم من ربح محفظته = `round(ربح × % ÷ 100, 6)` — كل واحد لحاله (ما تغيّر) |
| 15947 · 15992 | `profit_audit` · `_rt` | 🧮 «بوتات = صناديق» لكل محفظة ويوم: سماحية 1e-6 + نص مليون لكل نصيب مُراكِم · سطر التفصيل يبيّن الفرق |

## 🔮 v3.28.0 — التوقعات: يوم · أسبوع · شهر · 3 أشهر (TradingView · أحداث سابقة · الصدق · بلا إشعارات)

> ⚠️ هذا المحرك انشال كله بـv3.29.0 (TradingView · أشبه الأيام · `_fc_features` · `_fc_predict` · `_fc_eval` …) — شوف قسم 🔮 v3.29.0 فوق. الأسطر القديمة بـ`git show 2f447f8:MAP.md`.

## 🔐 v3.27.0 — الخريطة · ⛶ · البصمة تفتح اللوحة · التطبيق 1.7 · ويندوز 1.2

| السطر | الاسم | الدور |
|---|---|---|
| 43459 · 43557 | `openFlow` · `flHL` | الخريطة تنفتح من جديد والماوس على مربع قبل البيانات ⇒ بلا «reading 'lines'» |
| 37983 · 41821 · 41824 | زر `#bFs` · `fsOk` · `fsSync` · `fsToggle` | ⛶ شاشة كاملة بالحاسوب بس · 🗗/Esc يرجّع |
| 28593 · 28596 · 28620 · 28634 | `_BIO_TRY` · `app_bio_set` · `app_bio_reset_all` · `app_bio_check` | مفتاح البصمة لكل موبايل (sha256 بس) · يتمسح مع تغيير كلمة السر · الفحص |
| 35505 · 36057 | `/api/app/bio_unlock` (قبل كلمة السر · 6/10 دقائق) · `/api/app/bio` (enroll/off · بجلسة) | البصمة ⇒ نفس جلسة كلمة السر |
| 34841 · 41817 | صفحة كلمة السر `bio()` · `appBioSync` | التطبيق: زر البصمة يطلب وحده · الربط/الفك وحده حسب القفل |
| 43375 · 48994 · 48997 | `openWinPanel` · `WIN_EXE_*` · `APP_APK_*` | ويندوز 1.2 (code 3 · نافذة عادية) · التطبيق 1.7 (code 8) |

## 🔔 v3.26.9 — النزول البطيء · بعد إعادة التشغيل · رسم أخف · 🎮 · الكروت «C» · التطبيق 1.6

| السطر | الاسم | الدور |
|---|---|---|
| 25062 · 25069 · 25120 | `PXA_SENS` (h4/k4) · `PXA_COOL4` · `pxa_tick` | نافذة «خلال 4 ساعات» + تبريدها · أي إشعار بالاتجاه يسكّتها 4 ساعات |
| 25095 · 25898 | `pxa_seed` · `ticker_loop` | بعد إعادة التشغيل: سجل الدقائق من شموع OKX العامة (مرة لكل عملة) |
| 41767 · 41801 | `Tape` · `glide`/`halt`/`cover` | الحركة الثابتة على كرت الشاشة (Web Animations) · جافاسكربت بس للسحب/التوقف/60·30 |
| 41827 · 41832 · 41830 · 41833 | `coverSync` · `coverWatch` · `scrollWatch` · `pulseBeat` | نافذة/صفحة فوق اللوحة ⇒ الحركة توقف · التمرير يوقف الكرات · نقطة «مباشر» مع كل تحديث |
| 45329 · 45336 · 45338 | `gpuInfo` · `hzProbe` · `gpuFill` | ⚙️ «الفريمات»: 🎮 كرت الشاشة أو المعالج + سرعة الشاشة (ويندوز: وين ترفعها) |
| 36589 · 39250 · 39259 | CSS «C» · `rowsFit` · `icFor` | الأيقونة بدائرة · الأرقام 14px · 2 بالصف · المربع الوحيد ياخذ السطر |
| 48997 | `APP_APK_*` | التطبيق 1.6 (code 7 · نغمة «قطرة») |

## 📈 v3.26.8 — الأسعار بلا وميض · الكروت بنمط واحد · الفريمات · التطبيق 1.5

| السطر | الاسم | الدور |
|---|---|---|
| 38683 · 38707 | `updCard` · سعر الكرت | لون بس لما يتغيّر الاتجاه · السعر ينكتب مرة لكل تغيّر (بلا `priceFlash` ولا `offsetWidth` ولا `spring`) |
| 41837 · 41857 · 41862 · 41866 | `LIVE` · `livePx` · `liveFlush` · `tkWrite` | السعر اللحظي ينحفظ ⇒ دفعة ≤4/ث على إطار ⇒ كاتب واحد يغيّر بس اللي تغيّر · لمحة لون ≤ مرة/1.5 ث · عرض ثابت |
| 41767 · 41795 · 37396 | `Tape` · `measure` · CSS | العرض ينقاس بـ`ResizeObserver` (مو كل إطار) · `fpsSkip` · `contain` على الشريط · لمحة اللون بانتقال |
| 36576 · 39250 | CSS الكروت · `rowsFit` | نفس الخلفية/الحافة/الشارة (`.ctag`)/المربّعات/الحشوة لكل الأنواع · القيمة الطويلة تاخذ السطر |
| 43190 · 45314 · 45327 · 45347 | `appStat` · `uiFps` · `setFps` · `fpsSkip` | ⚙️ «الفريمات» 240/120/60/30 (افتراضي 120) · بالتطبيق `HolyApp.setFps` · 60/30 تخفف حركات اللوحة |
| 43289 · 48997 | سطر 🔐 بـ📱 · `APP_APK_*` | `HolyApp.setLock` · التطبيق 1.5 (code 6) |

## ✨ v3.26.7 — 🔔 الإشعارات بـ⚙️ · الضغط يفتح التطبيق · فحص تيليغرام انشال · لمعة الشعار · التطبيق 1.4

| السطر | الاسم | الدور |
|---|---|---|
| 48753 | `books_audit` | انشال منه «تقرير تيليغرام = لوحة التقارير» (إنذار كاذب: يوم مقابل أسبوع بعد 62 يوم) |
| 32989 · 25073 · 35675 | `app_feed_push(text, go, kind)` · `_pxa_send` · `pxa_get` | إشعار السعر للتطبيق `k=price` بلا `go` (الضغط يفتح التطبيق) · قراءة اللوحة |
| 41345 · 41350 · 41351 · 41669 | `pxaPanel` · `pxaRender` · `pxaLoad` · `openTicker` | لوحة 🔔 بـ⚙️ «📈 شريط الأسعار» (`#tk_pxa`) |
| 34596 · 34686 · 36277 | `brand_word_svg(glint)` · `brand_fill` · CSS | الكتابة + نسخة متوهّجة بقناع متحرك (`…Lg/Lm/Lf` · `data-glint`) · `--glint` حسب `html[data-mood]` |
| 41265 · 41262 · 41251 | `glintInit` · `glintRun` · `indBtnSync` | يسلّح الحركة ويشغلها كل 7 ث (توقف: مخفي/خفيف/تقليل الحركة) · مزاج السوق من ملخص المؤشرات |
| 48997 | `APP_APK_CODE/NAME/B64` | التطبيق 1.4 (code 5) |

## 🔔 v3.26.6 — «📊 المؤشرات» بالشريط الثاني · «الخوف والطمع» جوّا النافذة · إشعارات الأسعار

| السطر | الاسم | الدور |
|---|---|---|
| 25062 · 25072 | `PXA_SENS` · `pxa_cfg` | الحساسيات الثلاث (15 د · ساعة · × ATR · درجة 24 ساعة) · الإعداد من app_cfg (`pxa_on` · `pxa_sens` · `pxa_ch` · `pxa_ind` · `pxa_cap`) |
| 25084 · 25120 | `_pxa_ago` · `pxa_tick` | السعر قبل N ثانية من عيّنات الدقيقة · الجولة: ساعة/ربع (تبريد 90 د · الضعف 1.8×) · درجات 24 ساعة · المؤشرات (6 س) · الحد اليومي · السجل |
| 25073 | `_pxa_send` | رسالة وحدة للجولة ⇒ تيليغرام (plain) · التطبيق (`go=ind`) · 🔔 المركز · يحترم الكتم |
| 25066 · 25081 · 25082 | `pxa_set` · `pxa_test` · `pxa_view` | أفعال `/api/control` (تشغيل/إطفاء · الحساسية · القناة · المؤشرات) · 🧪 التجربة · العرض للنافذة |
| 25898 · 32989 · 17896 · 18437 | `ticker_loop` · `app_feed_push` · `indic_view` · `ind2_view` | الحلقة تشتغل لو الشريط أو الإشعارات شغّالة · `go` للتطبيق · `sum` للزر · `pxa` بالنافذة |
| 38038 · 41251 · 41270 · 41345 · 41350 · 41351 · 43215 | الزر · `indBtnSync` · `indFng` · `indAl` · `pxaSet` · `pxaTest` · `holyGoNow` | الزر أول عنصر بالشريط الثاني (⬆️/⬇️) · بطاقة «الخوف والطمع» فوق · لوحة 🔔 · ضغطة إشعار الموبايل ⇒ 📊 |

## 📊 v3.26.5 — «المؤشرات» (زر فوق «الخوف والطمع» · 10 مؤشرات · الدقة المقاسة)

| السطر | الاسم | الدور |
|---|---|---|
| 17946 | `_IND2_K` | العشرة: المفتاح · الاسم · الأيقونة · الوزن الأساسي · شنو يفحص بسطر |
| 17999 · 18050 · 18079 · 18093 | `_i2_series` · `_i2_vp` · `_i2_avwap` · `_i2_pivots` | السلاسل (ATR · RSI · MACD · ADX ±DI · Supertrend · CMF) · Volume Profile · Anchored VWAP · قمم/قيعان |
| 18104 · 18231 · 18243 | `_i2_signals` · `_i2_verdict` · `_i2_backtest` | إشارة كل مؤشر (−1..+1 + سطر) — نفس الدالة للحاضر والماضي · الحكم · دقّة كل مؤشر والأوزان (أول 60%) ودقّة المعدل (آخر 40%) |
| 18286 · 18299 · 18313 | `_i2_candles` · `_i2_taker` · `_i2_book` | OKX العام: شموع · حجم الشراء/البيع · دفتر الأوامر ±1% |
| 18327 · 18376 · 18416 · 17923 | `ind2_coin` · `_i2_track` · `ind2_fetch` · `indic_loop` | عملة وحدة · الدقّة الحيّة (`Holy_Indic.json`) · كل عملات الشريط · بالحلقة كل 5 دقائق |
| 18437 · 18459 · 35305 | `ind2_view` · `ind2_api` · `/api/indicators` | العرض (لو ما انحسب ⇒ يبدي بالخلفية) |
| 38037 · 41251 · 41354 · 41361 | الزر · `indBtnSync` · `openInd` · `indRender` | الزر فوق «الخوف والطمع» (عرضه = عرضه) · النافذة · البطاقات والتفاصيل والدعم/المقاومة |

## 🔗 v3.26.4 — كل الأنواع بـ«سجل أرباح اليوم» · 🔗 الترابط بالرقابة · قاعدة الترابط

| السطر | الاسم | الدور |
|---|---|---|
| 17361 · 17362 | `_BOT_KINDS` · `_key_type` | سجل الأنواع السبعة (اسم · أيقونة · دولار/عملة · مصدر الصفقات · وحدة العدّ) — **نوع جديد ينضاف هنا (قاعدة الترابط)** · نوع بوت من مفتاح الدفتر (حي/محذوف) |
| 17379 | `bot_day_events` | كل صفقة لبوت بيوم من نفس مصدر رقمه (الجرد: 🔴 × المعامل · 💠 · ⚡ — DCA والدوري: `cycles_log`) |
| 17475 · 17546 · 25931 | `trade_log` · `released_log` · `_today_parts` | السطور لكل الأنواع · `bots` (رقم كل بوت وسطوره · `gone` · `orphan` · `diff`) · `coin_bots`/`coin_rows` · المحرر: نوع كل سطر · المتوقّع للمُراكِم اللي يبدي بيوم جاي 0 · `day_full` من محرّك 🔄 |
| 12381 · 12612 · 12630 · 12314 · 35307 · 48880 | `link_audit` · `_gd_link_scan` · `link_now` | الأقسام السبعة (الأنواع · سجل اليوم · التداول · المحرر · الدفتر ⇄ البوتات · العملات · الدفاتر) · بجولة `guard_scan` · ❌ ⇒ `_gd_event(kind="link")` وينحلّ لحاله · `/api/link_audit` · `LINK_AUDIT.md` بالتقرير التشخيصي |
| 41611 · 41613 · 41625 | `dlFlt` · `dlRows` · `dlRender` | نافذة «🧾 سجل أرباح اليوم» — قوائم `.dl-*` (عمودين ≥700px) · فلتر لكل بوت · سطر «✅ مجموع صفقات كل بوت = رقمه» |
| 42086 · 42018 | قسم 🔗 بنافذة الرقابة · `linkNow` | «🔗 الترابط والحسابات» (`details.lk-sec` لكل قسم · الغلط مفتوح) · زر «🔄 افحص الترابط هسه» |

## 🗺️ v3.26.3 — «📥 الربح المحرر» = «محرر اليوم» · 💵 المبالغ جنب النسب · 📜 «السجل» بكل الكروت

| السطر | الاسم | الدور |
|---|---|---|
| 15658 · 15722 · 15802 · 15836 | `flow_view` | `ltd` = سطور الدفتر لليوم لكل محفظة · `wday = day_profit_w(...)` · `rel` = `today` · `wait` (من الدفتر) · `src` (منين إجا · 🗑️ `gone`) · `split[].usd` · `rest_usd` · بالرجوع: `today_all` · `today_untag` |
| 6868 · 35396 | `acc_log` · `/api/acc_log` | سجل المُراكِم (قراءة بس): `days`/`dpct` · `buys` (+`hid`) · `sells` · `moves` · `wlog` · `cout` · تنبيهات `journal_query(bot=…, lv="warn")` |
| 43503 · 43515 · 43616 | `flRel` · `flRender` · `flInfo` | 💵 `.fl-am` جنب كل نسبة · «🗑️ منه … من بوت انحذف اليوم» · الشريط من `today_all` · النافذة: «📋 منين إجا» + «📊 التوزيع» بعمود المبلغ |
| 39746 · 40647 · 44023 | `recHist` ⇒ `botHist` · `accLog` | نافذة السجل لكل الأنواع (`BT_LBL`) · نافذة سجل المُراكِم (لون لكل نوع) |
| 38664 · 40800 | الأزرار | الشبكة `.cbtns2` (`hist` · `.ri` ⇒ 3+3) · DCA `.dcaopts.x3` (`dhist`) · المُراكِم `alog` |

## 🔢 v3.26.2 — أرقام الأوامر مثل ما تقراها OKX (الدوري · DCA · المُراكِم) · كسر خروج الدوري

| السطر | الاسم | الدور |
|---|---|---|
| 2420 · 2429 | `_acc_fmt_qty` (+ هامش ضجيج) · `_okx_num` | كمية المُراكِم على خطوة العملة ⇒ نص خانات عادية (مو «3e-05») |
| 2493 · 2600 | `acc_sell_now` · `acc_buy_now` | `sz` = `_okx_num(…)` |
| 47184 · 46253 · 46444 | `_REC_B64` · `_DCA_B64` · `_DCAB_B64` | المحركات المدمجة الجديدة — مصادرها بالـDevKit: `recur/recur.py` · `p3262/patch_engines.py` |

**بالمحركات (أسطر ملفاتها):** `recur.py` — `_num` 215 · `_spec_retry` 235 · `_place` 337 (الرفض نفسه مرة كل 10 دقائق) · `close_step` 798 (`hold` دقيقة · `_close_dust` · رفض الكمية بعد بيع جزء ⇒ يكمل) · `_SIZE_REJ`/`DUST_USD` 889 · `_close_dust` 893 — `dca.py` · `dca_buy.py` — `_num` 216 · `_spec_retry` 236 (بأول حلقة `run_cycle`) · كل `place_order` بـ`_num`.

## 💻 v3.26.1 — ويندوز 1.1 (إشعارات) · أندرويد 1.3 · البطاقات (المُراكِمات · الترتيب المحفوظ)

| السطر | الاسم | الدور |
|---|---|---|
| 34737 · 34753 | `win_exe_for(url, tok)` · `win_pair(ip)` | الفتحة `عنوان \0 مفتاح \0` · كل تنزيل = حاسوب مربوط (`app_pair` · `win-…` · المهملة: 7 أيام · آخر 2) |
| 35186 | `/app/holy.exe` | جلسة ⇒ `win_pair` · البرنامج بمفتاحه ⇒ نفس المفتاح · السجل «🔔 انربط» (بلا المفتاح) |
| 33657 | `app_pair` · `app_dev_watch` | «💻 حاسوب انربط» · حاسوب ساكت ⇒ سطر هادئ |
| 39260 · 38815 · 38811 | `syncCards` (العدّاد «N بوت · M مُراكِم») · `applyFilter` (يحفظ) · استرجاع `dash_sort`/`dash_q` | 💾 الترتيب بالجهاز · البحث بالجلسة |
| 44030 | `renderAccum` · `ACC_N` | بلا الملاحظة السمائية · البحث/الترتيب على بطاقات المُراكِم (ورا البوتات) |
| 43255 | `appRender` (🙈 `HolyApp.watchSettings` · `watchHidden`) | نافذة أندرويد — الحواسيب تبين بقائمة الأجهزة بلا تحذير «ساكت» |
| 43375 · 43403 | `openWinPanel` · `winUnpair` · `IN_WIN` (`?go=`) | نافذة ويندوز: الحواسيب المربوطة · فصل · 🧪 |
| 43204 | `holyGoNow` (`app` · `win`) | روابط مباشرة لنافذتي التطبيقات |
| 48994 | `WIN_EXE_CODE` 2 · `WIN_EXE_NAME` 1.1 · `WIN_EXE_B64` · `APP_APK_*` (4 · 1.3) · `BRAND_ICO_B64` (كلاسيكي) | المدمج — المصادر بالـDevKit: `win/` · `android/` · `brand/` |

## 🎨 v3.26.0 — الهوية · انميشن البداية · حركة التحميل · برنامج ويندوز · الأوامر مرة وحدة

| السطر | الاسم | الدور |
|---|---|---|
| 32475 | `ex_open_counts` (+ `balances_once`: `oid_b`/`oid_s` · `overview`: `ex_b`/`ex_s`) | «الأوامر المنشورة»: اتحاد أرقام أوامر OKX للبوتات الموجودة — كل أمر مرة وحدة |
| 34596 · 34630 · 34641 | `BRAND_WORD` · `BRAND_MARK` · `_brand_shadow` · `brand_word_svg` · `brand_mark_svg` · `brand_tile_svg` | الكتابة الرفيعة (خطوط · خيال طويل بقناع) · الشعار (ساقين · جسمين · صاعد — كل خط باسمه للحركة) · اللوح المحفور |
| 34686 · 34885 | `brand_fill` · `_login_page` · `_page_cache` | يبدّل `__BRAND_*__` بالصفحة والدخول (مرة لكل نسخة) |
| 34658 · 34668 · 35241 | `brand_favicon_svg` · `brand_ico` (`BRAND_ICO_B64`) · `/favicon.svg` · `/favicon.ico` | أيقونة التبويب/النافذة (بلا دخول) |
| 34832 | `#splash` (+ CSS `spDraw` · `spWipe` · `spOut`) | انميشن البداية — مرة بالجلسة · ما يمنع الضغط |
| 38384 | `busySet` · `api(path, body, quiet)` · `LDR()` · `dlFile` | ⏳ الشعار يتحرك بأي تحميل > 0.18 ث (`html.busy`) · التحديث الدوري ساكت |
| 43083 | `brandWordCanvas` (`BRAND_WORD_JS`) | الكتابة على بطاقة الأرباح (كانفس) |
| 34704 · 34718 · 34737 · 35186 | `win_exe` · `win_url_ok` · `win_exe_for` · `/app/holy.exe?u=` · `/api/app/info` (`win`) | 💻 برنامج ويندوز: يكتب العنوان بالفتحة (`WIN_URL_TAG`) وينزّله (جلسة اللوحة) |
| 43375 | `openWinPanel` · `winDownload` · `IN_WIN` (`?holyapp=win`) | نافذة ⚙️ ⇐ 💻 برنامج ويندوز |
| 48993 | `BRAND_ICO_B64` · `WIN_EXE_CODE` · `WIN_EXE_NAME` · `WIN_EXE_B64` · `APP_APK_*` (1.2) | المدمج — مصادرها بالـDevKit: `brand/` · `win/` · `android/` |

## 🤝 v3.25.5 — الرصيد الحر · رفض الخروج · تنبيه الإنشاء · اليوم الخسران

| السطر | الاسم | الدور |
|---|---|---|
| 9348 | `_gd_free_claims` · `_FREE_T` | اللي يحتاجه كل بوت **حر** بالمحفظة {عملة: كمية} (الدوري · DCA · بيعات الشبكة الافتراضية) — الرقابة وتنبيه الإنشاء |
| 25345 | `_gd_cover_scan` (بعد `_gd_rec_scan` بـ`guard_scan`) | لكل محفظة × عملة: المطلوب حر ≤ `availBal` · قراءتين · `cov:<محفظة>:<عملة>` · يكتب فحص «💰» بكرت الدوري |
| 25310 | `_gd_rec_scan` (`xfail`) | سطر «❌ … بالمحفظة للخروج» بآخر 20 دقيقة ⇒ 🔴 تنبيه |
| 9412 · 35380 · 41900 | `coin_users` · `/api/coin_users` · `shareCheck` | تنبيه نماذج الإنشاء (الشبكة · DCA · الدوري · المُراكِم) |
| 15922 | `_loss_day` (داخل `profit_audit`) | دليل خسارة بيوم المحفظة ⇒ الفرق موضّح مو ❌ |

## 📉 v3.25.4 — تبويب الخسائر (يحسب بس) · 🔢 علامات «انسلّم»

| السطر | الاسم | الدور |
|---|---|---|
| 6280 | `LOSS_FILE` (`Holy_Losses.json`) · `LOSS_SRC` · `_loss_load` | السجل: `since` · `items` · `done` (كل خروج انقرا) · `lots` (لقطة أوامر الدوري) |
| 6293 | `_loss_split` | خروج يدوي لأكثر من أمر بالدوري ⇒ نتيجة كل أمر من نفس التنفيذ |
| 6333 | `loss_tick` | يقرا الخسائر الجديدة (DCA · الدوري · بيع المُراكِم) — قراءة بس · `ledger_loop` + `delete_bot` |
| 6485 · 35389 | `loss_view` · `/api/losses` | لكل محفظة ($ + عملات + ≈$ + منين) · القائمة بالفلاتر |
| 48785 | `_loss_audit` (داخل `books_audit`) | كل خروج بخسارة انقرا · ولا خسارة مكررة |
| 38028 · 41960 | زر `bLoss` · `openLosses` · `lossRender` · `lossSet` | الصفحة (بين الرقابة والإعدادات) |
| 6552 · 14478 · 15058 | `accum_coin_handoff` (`live_h`) · `coin_ledger_tick` (`live_g`) · `profit_tick` (`cseen`) | علامات «انسلّم»: اللي لسه بسجلات البوتات ما ينمسح |

## 🔧 v3.25.3 — إصلاحات DCA (اللوحة) · 🧹 كسور الدوري

| السطر | الاسم | الدور |
|---|---|---|
| 3663 · 3630 · 20487 | `_ENG_SCRIPTS` · `_is_eng_cmd` · `bot_pids` · `kill_external` · `kill_all_bot_procs` | كل محركات البوتات (+ `dca.py`) عمليات بوت — مقصورة على مجلدات البوتات |
| 8449 · 8476 | `DCA_TG_FILE` · `_dca_tg_get` · `_dca_tg_set` · `_dca_finish_scan` · `notifier_loop` | مؤشرات إشعار DCA محفوظة (`c|<مجلد>` آخر دورة · `f|<مجلد>` آخر دورة انتهت) |
| 1049 | `bot_snapshot.rate_daily` | DCA: `total_coin_profit` ÷ الأيام |
| 9225 · 9169 | `_gd_rungs(st, is_dca, buy)` · `_GD_RX_DCA_FILL` · `_gd_apply` (`t_prev`) | الرقابة: درجات DCA الشرائي شراء · تنفيذاته · إغلاق الدورة مو «✂️» |
| 48304 | `start_all_bots(user)` | الزر يمسح «آخر دورة» · الإقلاع يترك المنتهي واقف |
| 3332 | `_rec_snapshot.dust` + `recDetails` | 🧹 كسور تنتظر الخروج الجاي (المحرك: `close["D"]` · `cycles_log[].dust_in`) |

## 🛡️ v3.25.2 — الرقابة على البوت الدوري · 📱 التطبيق 1.1 (الإشعارات والتطبيق مسكّر)

| السطر | الاسم | الدور |
|---|---|---|
| 25210 | `_gd_rec_scan` · `GUARD_REC_GRACE` · `GUARD_REC_PEND` | فحص كل بوت دوري بكل جولة (قراءة فقط): الحسابات · الدفاتر · أمر معلّق · الموعد · حد الأمان · أمر قاعد بالمنصة · العمولة · رفض الخروج (`xfail`) · (تغطية المحفظة انتقلت لـ`_gd_cover_scan` على الرصيد الحر v3.25.5) — أحداث `rec:*` · سجلات (انحلّت · تغيّر حالة · ملخص يومي) · `g["rec"]` |
| 12268 | `guard_scan` (+) | ينادي `_gd_rec_scan` بعد `_gd_trade_scan` |
| 12650 · 12850 | `guard_view` · `guard_report_lines` (+ `rec`) | نافذة الرقابة · التقرير التشخيصي: قسم «🔁 البوتات الدورية — فحص كل جولة» |
| 42097 | `guardRender` (قسم `RC`) | الواجهة: كل بوت دوري وفحوصه ✅/❌ |
| 12896 · 12923 | `app_dev_watch` · `APP_SILENT_SEC` (من `guard_loop`) | 📱 موبايل مربوط سكت 30 دقيقة ⇒ سطر بالسجلات · رجع ⇒ سطر |
| 43273 | `appRender` (صف «🚀 والتطبيق مسكّر») | صحة المراقب (آخر سحب) · نوع الموبايل · زر `HolyApp.bgSettings()` · «⚠️ ساكت» بالأجهزة |
| 48992 | `APP_APK_CODE` = 2 · `APP_APK_NAME` = 1.1 | التطبيق المدمج — المصدر بالـDevKit ⇐ `android/` (`Feed` · `Keep` · `KeepJob` · `Oem`) |

## 🔁 v3.25.1 — الدوري: البيعي بالدولار · 📏 النطاق · 💸 العمولات · الخريطة/الإشعارات ⇐ الكرت · التقرير المطبوع

| السطر | الاسم | الدور |
|---|---|---|
| 3235 | `_rec_range` | 📏 النطاق (أدنى، أعلى): الحالة (من الكرت) وإلا الإنشاء · 0 = بلا حد — نفس قاعدة المحرك `_range` |
| 3249 | `_rec_snapshot` (+) | `lo` · `hi` · `in_range` · `fees` · `fee_usd` · `fee_other` · `fee_rate` (%) · `amt_usd` · `unsure` (🔒 أمر ينتظر التأكيد) · المستثمر بالدولار للبيعي الجديد |
| 3352 | `_rec_control` (+ `rec_range`) | يكتب `lo`/`hi` حقول تحكم (يتحقق: أرقام · أدنى < أعلى) — مسموح والبوت طافي |
| 3457 · 13089 | `_rec_msg` · `_pv_cfg_txt` | رسالة تخطّي النطاق · سطر «💸 العمولة» · وحدة المستثمر/الحد · الإعدادات بالدولار والنطاق |
| 26777 | `deploy_rec` (+) | `lo`/`hi` (أدنى ≥ أعلى ⇒ رفض) · `amt_usd: True` · حد OKX بالطرفين (المبلغ ÷ السعر) · رسالة الحد بالدولار |
| 7202 | `feed_all` | كل إشعار بوت يحمل `dir` ⇒ الجرس يفتح الكرت |
| 13763 | `report_html` | 🖨️ قسم «البوتات الدورية (الآن)» · تسميات «بوت بالدولار/ربحت البوتات/حصة كل بوت» |
| 47360 | `REC_SRC` (v3.25.1) | المحرك: `_place`/`_resolve_pending` (مرة وحدة بالضبط) · `_fee_net`/`_fee_book`/`_fee_rate` · `_amt_usd` · `_range` — المصدر بالـDevKit ⇐ `recur/recur.py` |
| 39521 | `recAmt` · `recEx` · `recRng` | مبلغ الأمر بوحدته ($ للبيعي الجديد) · المستثمر/الحد بوحدته · نص النطاق |
| 39607 · 39732 | `updRecCard` (+ صف النطاق والعمولات) · `recRange` | الكرت · نافذة تعديل النطاق |
| 40737 | `recPreview` · `recFormBody` · `openDeployRec` | حقلين النطاق · البيعي بالدولار · تحذير أدنى ≥ أعلى |
| 43603 · 43616 | `flRec` · `flInfo` | 🗺️ حالة البوت الدوري الكاملة بنافذة الخريطة + «🤖 افتح الكرت» (`holyGo('bot:'+key)`) لأي بوت |
| 38595 · 43201 | `renderNotif` · `holyGo` | 🔔 إشعار البوت (`.nitem.ngo`) ينضغط ⇒ كرت البوت يومض |

## 🔁 v3.25.0 — البوت الدوري (اللوحة) · مصدر المحرك بالـDevKit ⇐ `recur/recur.py`

| السطر | الاسم | الدور |
|---|---|---|
| 2961 | `_REC_T` · `_NONGRID` · `_is_rec` | الأنواع `rec_buy`/`rec_sell` · «بلا سلّم شبكة» (DCA + الدوري) — ولا تدقيق سلّم ولا غلاف إعادة استثمار الشبكة |
| 3106 · 3114 | `_rec_held` · `_rec_rs` · `_rec_ri_pct` | 💠 المعاد استثماره داخل البوت (الحصّالة + حصّته بالأوامر) · لقطة بشكل `_ri_state_of` للتقارير والخريطة |
| 3128 · 3155 | `_rec_handoffs_of` · `_rec_coin_events` | العملة المحرّرة ⇒ المُراكِم/المحفظة (موجب بس) · أحداث دفتر العملات (بند «rec» — الخسارة تنقص) |
| 3168 | `_rec_ledger_book` (من `ledger_tick`) | الدفتر اليومي: محرر كل صفقة شرائي + دولار السحب · `rec_tr` = تداول اليوم (n محرر · r معاد استثماره · c صفقات) · `rec_seen` |
| 13163 | `_pv_per_rows` (فرع `rec_tr`) | محرّك الأيام: الدوري ربح تداوله من دفتره (السحب بالمحرر بس) |
| 3249 | `_rec_snapshot` | بيانات الكرت (`b.rec`): كل أمر بهدفه و«لو طلع هسه» · المعدل · المستثمر/الحد · 💠 · الموعد الجاي · آخر الأحداث |
| 3352 | `_rec_control` (من `control` — أفعال `rec_*`) | `rec_sell` · `rec_withdraw` · `rec_now` (البوت شغّال بس) · `rec_pause/resume` · `rec_ri` — حقول تحكم بس (`save_state_keys`) |
| 3457 · 3523 | `_rec_msg` · `_rec_notify` (من `notifier_loop`) | تيليغرام لكل حدث (أمر · خروج · تخطّي · سحب) مرة وحدة — `Holy_RecNotify.json` |
| 6248 | `_rec_audit` (من `books_audit`) | هوية إعادة الاستثمار · الربح = المحرر + المعاد استثماره · الدفتر مقابل البوت |
| 26777 | `deploy_rec` · `/api/deploy_rec` | النشر والتحقق (هدف ≥ 0.2% · حد الأمان · الساعة · حد OKX) · `bot_id` = معادلة المحرك |
| 47360 · 48624 | `REC_SRC` · `REC_VERSION` · `engine_for` | المحرك المدمج ⇒ `recur.py` بمجلد البوت |
| 39528 · 39607 | `buildRecCard` · `updRecCard` · `recLotRow` | الكرت (قائمة الأوامر أو المعدل) |
| 39679 · 39695 | `recSell` · `recWithdraw` · `recRi` · `recNow` · `recPause` · `recPower` · `recHist` | أزرار الكرت ونوافذها (الخسارة تأكيد أحمر · ⏹ يطلب تأكيد) |
| 40683 · 40737 · 40654 | `openDeployRec` · `recPreview` · `recDetails` | نافذة النشر وملخصها · التفاصيل |

## 📱 v3.24.0 — تطبيق أندرويد (اللوحة) · المصدر نفسه بالـDevKit ⇐ `android/`

| السطر | الاسم | الدور |
|---|---|---|
| 32989 · 32964 · 32948 | `app_feed_push` · `_app_short` · `_app_go` | كل إشعار تيليغرام ⇒ مختصر للموبايل (بس لو في جهاز · بلا تكرار 3 ساعات) · النوع والربح ووين يفتح |
| 33645 | `app_feed_wait` | السحب الطويل (≤ 55 ثانية) — يرجع لحظة ما يجي إشعار |
| 28558 · 28577 | `app_pair` · `app_dev_auth` · `app_unpair` · `app_devices` | ربط الموبايل (مفتاح · sha256 بس) · المفتاح يفتح الإشعارات والتنزيل فقط |
| 35161 · 36053 | `Handler._app_get` · `/api/app/pair` · `/api/app/devices` | `/api/app/feed` · `/api/app/info` · `/app/holy.apk` (قبل حارس الدخول) · الربط والقائمة والتجريبي (بالدخول) |
| 33784 · 48994 | `app_apk` · `APP_APK_CODE/NAME/B64` | الـAPK الموقّع المدمج (يتحدّث بـ`android/tools/embed_apk.py`) |
| 43251 | `openAppPanel` · `appRender` | ⚙️ ⇐ 📱: بالمتصفح زر التنزيل والخطوات · داخل التطبيق حالته وأزراره · الأجهزة المربوطة |
| 43201 · 43222 | `holyGo` · `holyBack` | الإشعار انضغط ⇒ مكانه · زر الرجوع يسكّر اللي فوق |
| 43192 · 43236 | `holySave` · `holyCopy` · `appAuto` | الحفظ/النسخ عبر التطبيق لو موجود · الربط وحده أول دخول |

## 🖼️ v3.23.3 — بطاقة الأرباح (صورة بس لما تطلبها)

| السطر | الاسم | الدور |
|---|---|---|
| 32870 · 36084 | `tg_photo` · `/api/card_tg` | صورة لتيليغرام (sendPhoto multipart · حتى لو مكتوم) · يقبل PNG ≤ 8MB · ما تنكتب بالسجلات |
| 43020 · 43035 | `cardOpen` · `cardRender` | النافذة (الفترة · الاختيارات · المعاينة) · يجيب `/api/profit` (و`/api/flow` لو الصندوق مختار) |
| 43052 | `cardModel` | النصوص والأرقام (نفس المصادر) · 🔒 وضع المشاركة · عزل الأرقام بالنص العربي |
| 43093 | `cardDraw` | الرسم على canvas (1080 عرض) · الخلفية بالطول النهائي |
| 43172 | `cardTg` · `cardSave` · `cardShare` | تيليغرام · حفظ PNG · مشاركة الموبايل |

## 📱 v3.23.2 — خانات الأرباح بالموبايل: عمودين بلا سحب · شريط بسطر واحد (الواجهة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 37366 | CSS `@media (max-width:760px)` للـ`.stats` | عمودين · `order` (كل خانة يمّ إجماليها) · شريط 32 بكسل · `data-s` بـ`::before` · بلا `.spk` · ≤ 380: `data-x` |
| 37987 | `#stats` | الأسماء المختصرة `data-s` (وللعملات `data-x`) |
| 42821 | `pcKpi` | خانات التقارير بنفس الشكل · `c(…, sh)` الاسم المختصر |

## 📤 v3.23.1 — زر «للصندوق النهائي» بالكرت (دولار أو عملة) · 🗺️ كل محفظة بإطار معزول (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 6748 · 6713 | `acc_coin_out` · `acc_withdraw` | 🪙 جزء/كل المخزون ⇒ `cout` (الكلفة بنسبتها · `_ri_left_w`) · 💵 المتراكم ⇒ `wlog` (رسائل بلا «طرح») |
| 15058 · 15658 | `profit_tick` · `flow_view` | `cout` ⇒ عملات النهائي (`co|aid|عملة` · `coseen`) · خط `apc|aid` · `cout` بكل مُراكِم |
| 35882 | `/api/accum` coin_out | 📤 العملة من المخزون |
| 43514 | `flRender` | إطار لكل محفظة (`fl-lane`): بوتاتها ⇒ 📥 ⇒ مُراكِماتها ⇒ 💰 |
| 44030 · 44327 · 44342 · 44347 | `renderAccum` · `accToFinal` · `accFinAll` · `accFinGo` | زر الكرت `afin` · نافذة القسمين · «الكل» يعبّي · التأكيد والتنفيذ |

## 📥 v3.23.0 — صندوق الربح المحرر ⇒ المُراكِمات / 💰 الصندوق النهائي · بلا مُراكِم مباشر · البيع و🛑 الإنهاء للنهائي · العملات تتخصّص (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 15058 | `profit_tick` | لكل محفظة ويوم: مُراكِم يشمل اليوم ⇒ نهاية اليوم (أنصبة `days[d]` بالعجز — ما ينقص ولا يزيد · ينتظر لحاق `accum_tick`) والباقي `up|k` · ماكو ⇒ مباشر `ul|k` (حتى اليوم) · خسارة نفس اليوم تنقص · بيع المُراكِم `s|aid` (`sseen` · `s_from`) · `ghost` |
| 14910 · 15042 | `_pf_lo` · `_pf_ghost_add` | أقدم يوم بنافذة اللحاق · أنصبة مُراكِم انتهى/انتقل تبقى على محفظته |
| 15357 · 15419 | `profit_close_acc` · `profit_move_acc` | 🛑 الإنهاء: يقيّد أول · المخزون ⇒ عملات النهائي `xc|` · المتراكم + قيد الشراء ⇒ `x|` · `_ri_left_w` · `_closed` · `xseen` · النقل: `ghost` للقديمة |
| 14984 | `_pf_log` | `merge`: الربح المباشر سطر واحد لكل بوت ويوم (`x` = عدد الدفعات) |
| 15432 | `profit_op` | `assign` (📁 تخصيص/↩ رجوع عملة لصندوق) · صرف عملة صندوق (`ccy`) · حذف الصندوق يرجّع عملاته · التصفير يشمل عملات الصناديق |
| 15658 | `flow_view` | لكل محفظة `rel` (mode eod/live · today · wait · split · rest) · `mode` · `act_pct` · الخطوط `ur|k` · `ra|w|aid` · `rp|w` · `ap|aid` · مصادر النهائي `src` · `closed` · `coins_all` |
| 15947 · 48753 | `profit_audit` · `books_audit` | لكل محفظة ويوم بالسنت (حتى `ghost`) · عملات الصناديق · نصيب المُراكِم بربح محفظته |
| 35736 · 35818 · 35901 | `/api/accum` save · end/delete · preview | البداية: محفظة مباشرة ⇒ باچر · النقل ⇒ `profit_move_acc` · 🛑 ⇒ `profit_close_acc` · preview: `live` لكل محفظة |
| 43493 · 43503 · 43514 | `flProfit` · `flRel` · `flRender` | 💰 الصندوق النهائي (عملات كل صندوق) · 📥 الربح المحرر · طبقة المحرر بين البوتات والمُراكِمات |
| 43562 · 43616 | `flAnimate` · `flInfo` | فقاعة دخل بلا خط على النهائي · تفاصيل المحرر |
| 43654 · 43690 · 43698 | `pfOpen` · `pfSpend` · `pfAssign` | نافذة النهائي (مصادر · عملات غير مخصّصة/مخصّصة · منتهية) · صرف عملة صندوق · 📁 تخصيص/↩ رجوع |
| 44482 · 44199 | `accDel` · `accWalInfo` | 🛑 إنهاء بتأكيد يعدّد العملة والدولار · ملاحظة «يبدي باچر» |

## 👛 v3.22.9 — المُراكِم لكل محفظة (حساب مستقل) · اختيار المحفظة قبل النشر (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 2263 · 2289 · 2317 · 2327 | `acc_wallets` · `acc_wid` · `acc_wids` · `_acc_keys_for` · `_acc_migrate` | المحافظ المتاحة (محفوظة + حسابات البوتات · بصمة `_gd_wid`) · محفظة المُراكِم · مفاتيحها بس · القديم ⇒ محفظة الشراء القديمة |
| 2229 · 2241 · 2249 | `_live_wmap` · `_led_wid` · `day_profit_w` | بوت ⇒ محفظة · سطر الدفتر ⇒ محفظة (`w` المحفوظ أو البوت الحي) · ربح محفظة ليوم |
| 8649 | `ledger_tick` | يوسم كل سطر بمحفظة بوته (`w`) |
| 2762 | `accum_tick` | النسبة من `day_profit_w(يوم، محفظته)` · يرحّل القديم أول |
| 6529 · 6552 | `_ri_eligible` · `accum_coin_handoff` | العملة لمُراكِم نفس العملة ونفس المحفظة · الباقي `_ri_left_w[wid]` |
| 9249 · 9446 · 25467 | `_gd_wallets` · `_gd_gather` · `_gd_acc_scan` | كل محفظة عليها مُراكِم تنراقب ويّا مُراكِماتها · النسب لكل محفظة (`by_wallet`) |
| 6820 · 17546 | `acc_alloc_summary` · `released_log` | 📊 لكل محفظة (`wallets[]`) · المتوقّع من ربح محفظته |
| 35736 · 35901 | `/api/accum` save · preview · toggle | المحفظة إلزامية · ≤ 100% لكل محفظة (وللعملة) · نقل بيه رصيد ⇒ `need_move_ok` · preview: `wallets[]` (ربح أمس · النسب) · `acc_w` |
| 32119 | `wallet_op` upd | ✏️ مفتاح جديد ⇒ مُراكِماتها ودفتر ربحها ينتقلون ويّاه |
| 44199 · 44217 · 44459 · 44258 | `accWalInfo` · `accEdit` · `accSave` · `accAlloc` | خانة 👛 + أرقام المحفظة المختارة · الحفظ ويّا `wid` + تأكيد النقل · 📊 قسم لكل محفظة |

## 🗺️ v3.22.8 — خريطة الأرباح المباشرة · 💰 صناديق الربح لكل محفظة (اللوحة بس · مراقبة — التوزيعات ولا سطر)

| السطر | الاسم | الدور |
|---|---|---|
| 14904 | `PROFIT_FILE` · `_PF_LOCK` | `Holy_Profit.json`: `since` · `W[wid]` (free · env · coins · in/out/reset) · `edges` (مجاميع الخطوط) · `ub` (المقيّد لكل بوت/يوم) · `wmap` · علامات |
| 15058 | `profit_tick` | يقيّد: 💵 الباقي بعد المُراكِمات لكل يوم وزّعه المُراكِم · 🪙 `_ri_left_log` · 💸 `wlog` — مرة وحدة · لحاق 9 أيام · أول تشغيل من اليوم |
| 14948 · 14934 · 15010 | `_pf_hid_map` · `_pf_wallets` · `_pf_add_usd` | تسليم ⇐ بوت (الحالة + دفتر العملات) · بوت ⇐ محفظة (`_gd_wallets`) · التقسيم على الصناديق بالضبط |
| 15432 · 15640 | `profit_op` · `_pf_amt` | env_add · env_edit · env_del · spend · resplit · reset (دفتر للعرض) |
| 15658 | `flow_view` | لقطة الخريطة: محافظ ⇐ بوتات (اليوم · ينتظر · 💠 · 🪙) · مُراكِمات (🚦) · خطوط من الإعدادات (نسبة صفر = ماكو) بمجاميعها · ربح كل محفظة |
| 15947 · 48753 | `profit_audit` ⇐ `books_audit` | كل يوم = ربح البوتات − نصيب المُراكِمات · الرصيد = داخل − مصروف − مصفّر |
| 34492 · 6690 | `ledger_loop` · `accum_loop` | + `profit_tick` (كل 30 ثانية · وبعد جولة نص الليل) |
| 35398 · 36099 | `GET /api/flow` · `POST /api/pfbox` | الخريطة (تشغّل `profit_tick` كل ≥5 ثواني) · أوامر الصناديق |
| 38133 | `#page_flow` | الصفحة (زر «🗺️ الخريطة» يمّ «📜 السجلات») · `#flSvg` (الخطوط) · `#flSvgP` (النقاط · `#flLbl` النسب) · `#flFx` (الفقاعات) · `#flBody` |
| 43459 · 43463 · 43514 · 43540 | `openFlow` · `loadFlow` · `flRender` · `flDraw` | كل 4 ثواني · `flBot` · `flAcc` · `flProfit` · `flPort` (💵 32% · 🪙 68% · 💸 الوسط) · `flHL` |
| 43562 · 43585 | `flAnimate` · `flSpawn` · `flStep` · `flBub` · `flPulse` | فرق مجموع الخط بين لقطتين ⇒ نقطة تمشي بالمبلغ · ربح البوت/💠/🛒 فقاعة |
| 43654 | `pfOpen` · `pfEnv` · `pfSpend` · `pfDel` · `pfAct` · `flInfo` | نافذة الصناديق · تفاصيل المربع |

## 🔑 v3.22.7 — 50119 بالمُراكِم والرقابة · الطلبات الموقّعة عالمية بس · الكل/اطرح · 🔁 · 👛 فحص وتحديث المفاتيح · 🔒 api/sec (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 32242 · 32341 | `_OKX_SIGNED_HOSTS` · `_OKX_SIG_OK` · `_okx_hosts_ordered` | الموقّع على `www`/`aws` بس — `app.okx.com` (أمريكي) للعام بس عند الضرورة · مفضّل خاص بالموقّع |
| 32257 | `_http_json` | `once=True` (أوامر): محاولة وحدة — ما يعيد الإرسال بـurllib |
| 32321 · 32349 · 32368 | `_okx_post` · `_okx_get` · `_okx_get_on` | POST: 50119 صريح ⇒ المضيف الثاني مرة وحدة · GET: 50119 ⇒ يسأل الثاني · طلب على مضيف محدّد (للفحص) |
| 32377 | `key_test` | 🔑 فحص مفتاح (قراءة بس): المضيفين · uid · الصلاحيات · IP · USDT · تحذيرات (14 يوم · سحب · قراءة بس) |
| 32425 · 32446 · 32462 | `_OKX_AUTH_HINT` · `okx_code` · `okx_errmsg` · `_scope_err` | شرح 10 أكواد رفض بالعربي + الحل · أرصدة المحافظ/البوتات بالشرح |
| 2673 · 2687 · 2574 | `_okx_no_order` · `_acc_settle` · `acc_settle_sell` | البصمة تنمسح بس على 51603 (مو موجود صراحةً) — رفض مفتاح/عطل ⇒ ينتظر |
| 2600 · 2493 | `acc_buy_now` · `acc_sell_now` | رسالة الرفض باسم المحفظة (`okx_errmsg(r, who)`) |
| 2762 | `accum_tick` | `only=` (🔁 لمُراكِم واحد) · فشل ⇒ `buy_err` + تيليغرام مرة باليوم (`err_tg_day`) · نجاح/قيد فارغ ⇒ تنمسح |
| 6713 | `acc_withdraw` | `"all"` = المتراكم بالضبط · فرق ≤ نص سنت = الكل · سجل |
| 6938 | `acc_snapshot` | + `buy_err` · `inflight` للكرت |
| 9307 · 12268 | `_gd_errtxt` · `guard_scan` · `_GD_KEY_TG` | الرقابة: رفض المفتاح بالشرح · سجل + تيليغرام كل 6 ساعات لكل محفظة |
| 32091 · 32119 | `settings_payload` · `wallet_op` | شارة محفظة المُراكِم (`acc`) · `acc_bot` · `upd` بمكانه + فحص قبل الحفظ (والإضافة كمان) |
| 35846 · 35888 | `/api/accum` `buy_now` · `retry` | الشراء اليدوي تحت `_ACC_IO` ويسوّي الأمر السابق أول · 🔁 = `accum_tick(allow_buy=True, only=id)` |
| 35934 · 36101 | `/api/okx_check` · `/api/wallet_test` | فحص OKX + المحافظ · فحص محفظة وحدة + نفس حساب أي بوت (uid) |
| 304 · 356 | `_JR_SECRET_EXACT` · `journal_scrub_once` | 🔒 `api`/`sec` تنحجب بالسجلات والتقرير التشخيصي · تنظيف السجلات القديمة مرة وحدة (`Holy_Journal/_scrubbed_v3227`) |
| 44067 | كرت المُراكِم `aretry` | زر 🔁 (فشل الشراء الآلي والمبلغ قيد الشراء) |
| 44327 · 44336 · 44450 | `accWithdraw` · `accWithdrawAll` · `accRetry` | «الكل» يعبّي `#ac_w` (`data-all`) · «اطرح للمحفظة» يأكد وينقل (all ⇒ `amount:"all"`) · 🔁 يأكد ويشتري |
| 43714 · 43723 · 43743 · 44491 | `openWallets` · `testWallet` · `updWallet` · `okxCheck` | 👛 🪙 · 🔑 فحص · ✏️ تحديث · 🔍 بالمحافظ |

## 📒 v3.22.6 — حسابات منتج · 📜 السجلات المفصّلة · 📦 التقرير التشخيصي (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 98 | `BOOKS_SINCE` | `Holy_BooksSince.json` — أول يوم بالدفاتر بعد «بداية جديدة» |
| 412 · 452 · 511 | `journal` · `journal_ingest_bots` · `journal_query` | 📜 السجلات: كتابة سطر (ملف لكل يوم · 7 أيام · بلا أسرار `_jr_clean`) · سطور سجلات البوتات مرة وحدة (`_cursor.json`) · الفلترة (الفئات · المستوى · البوت · النص · الفترة · `before/after`) |
| 8609 · 8635 · 8649 | `_hist_window` · `_book_split` · `ledger_tick` | ربح الفترة اللي ما انشافت (عبرت منتصف الليل) ⇒ على أيامه من سجل الصفقات · دورة DCA الشرائي بيومها · قيد بالسجلات لكل ربح |
| 2762 | `accum_tick` | ياخذ فرق ربح يوم زاد بعدين — بنفس النسبة (`dpct`) |
| 13137 · 13154 | `_ri_keyset` · `_pv_per_rows` | بوت بلا إعادة استثمار ⇒ التداول = الدفتر بالضبط (العدد من الأرشيف) |
| 16021 | `alltime_view` | العملات الإجمالي من دفتر العملات بس |
| 31495 · 31526 | `_books_since` · `books_fresh_start` | «📒 بداية جديدة للحسابات» من اليوم (الزرّين) · `_BOOKS_LOCK` يقفل الدفاتر الثلاثة |
| 34492 | `ledger_loop` | + `journal_ingest_bots` كل 30 ثانية + أخطاء الحلقة بالسجلات |
| 35400 | `/api/journal` | GET للسجلات |
| 48753 · 48852 | `books_audit` · `diag_bundle` | 🧮 تدقيق الحسابات · الحزمة: `README_DIAG.md` · `ACCOUNTING_AUDIT.md` · الدفاتر · `numbers/` · `journal/` |
| 38113 · 42748 · 42753 | `#page_logs` · `openLogs` · `loadLogs` | صفحة السجلات (`lgRender` · `lgToggle` · `lgCsv`) · زر «📜 السجلات» يمّ «📊 التقارير» |

**الأوامر (POST):** `_do_POST_inner` يعلّم الطلب (`self._jpost`) و`_json` يكتبه بالسجلات ويّا نتيجته — كل زر بالواجهة ينسجّل لحاله.

## 🕺 v3.22.5 — رجل العصا (الواجهة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 41159 | `openSettings` | قسم «🕺 التسلية» · زر `bStk` ⇒ `STK.toggle()` (`localStorage: dash_stick`) |
| 45397 | `tick` | ربح جديد ⇒ `STK.cheer()` (ويّا نغمة الربح) |
| 45453 | `STK` | الوحدة كلها: المنصّات (`SEL` · `plats` · `seen` · `cross`) · المخ (`next` · `hopT` · `climbT` · `hitT`) · الحالات (`step`) · الوضعيات (`target` · `local` · `place`) · الرسم (`draw` · مسح المنطقة المتغيّرة) · الكرة (`ballStep`) · الضرب والشقوق (`hit` — رسم + `el.animate` بس) · المسك (`hitFig` · `pDown/pMove/pUp` · `eat` · `noSel` · `tStart`) · `start/stop` |
| 45882 | الإقلاع | `STK.boot()` بعد `tick();schedPoll();applyTheme()` |

**قواعد:** لوحة الرسم `pointer-events:none` z-index 70 (تحت الصفحات 80 والنوافذ 120) · ينمسك من خطوطه بس · ولا class/style يتغيّر على عناصر اللوحة. المصدر المقروء `stick.js` بالأدوات ويرجع للوحة بـ`reembed.py`.

## 🖥️ v3.22.4 — الكروت تبين بالحاسوب: خانات أقصر · بلا صف «وُزّع» · الشريط العلوي يمشي (الواجهة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 37348 | `.stats` · `.st` (CSS) | الخانة 48 بكسل (حشو 5/12 · الاسم 11 · الرقم 18 · المسافة 6) |
| 37695 | `header` · `#mbar` (CSS) | الشريط العلوي `position:relative` بكل الشاشات (كان `sticky`) · الشريط الرفيع بالحاسوب هم بعد ما يطلع الشريط (`body.pastTop`) |
| 38039 | `#mbar` (HTML) | النبض · 🔄 `mTrade` (جديد) · 💵 `mTotal` · 📅 `mToday` · 🛡️ `mGuard` |
| 39362 | `updTop` | انشال بناء `#hbar` (وُزّع · الرصيد · الرفض · الخلل) · زر 🛡️ الرقابة يعدّ `health_bad` + `audit_bad` ويّا تنبيهات الرقابة · `mTrade` |
| 44217 · 44258 | `accEdit` · `accAlloc` | رابط «📊 التوزيع» بنافذة المُراكِم ⇒ نافذة المحاسبة (كان بابها شارة «وُزّع») |

## 📚 v3.22.3 — رياضيات الأرباح: محرّك أيام واحد · الشهري طويل المدى · أفضل يوم واحد · الإجماليات من الدفتر · الموبايل بالعرض (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 13134 · 13137 | `_RI_LEGACY_K` · `_pv_per_rows` | **المحرّك الوحيد للأيام** — لكل بوت ولكل يوم (n · r · c · lv · المصدر): يوم بيه بيعات ⇒ n+r بيوم البيعة · قبل أرشيف البوت ⇒ الدفتر · DCA شرائي ⇒ الدفتر · `legacy` ⇒ صف 💠 «غير موزّع» (قبل v3.11) |
| 13214 | `_arc_live` | الأرشيف + سجل الصفقات الحي (دمج بالأكبر بلا كتابة) ⇒ بيعة اليوم تبين فوراً |
| 13234 | `profit_view` | لوحة التقارير — على المحرّك · `tick=` · صف «غير موزّع» · المحذوف السالب ينعرض (مجموع الصفوف = الإجمالي) |
| 14388 | `trade_period` | تقارير تيليغرام والشريط اليوم — **على المحرّك نفسه** (كان قاعدة ثانية للبوت بلا إعادة استثمار) · نفس المفاتيح |
| 16021 | `alltime_view` | المحرر والتداول الإجمالي من `trade_book` · 💠 داخل الأوامر/للمُراكِم والعملات مثل قبل · `cards` |
| 17003 · 17006 | `_TB_CACHE` · `trade_book` | الإجماليات (مجموع كل الأيام · مجموع الدفتر) · متوسط اليوم (آخر 30) · الشهري (كل التاريخ ÷ أيامه × 30) · أفضل يوم (كل التاريخ) — كاش 60 ثانية |
| 17088 | `trade_stats` | من `trade_book` (`avg` · `month` · `span` · `span_all` · `best`) |
| 17112 | `trade_now` | + `cards` |
| 37365 | CSS الموبايل | `.stats` صفّين × خمسة بعرض 136 بكسل · تنسحب داخل الشريط · حافة تتلاشى · الاسم سطرين |
| 39362 | `updTop` | الإجمالي من `trade.trade_all` · تلميحات الإجماليات والشهري والمتوسط وأفضل يوم |
| 42821 | `pcKpi` | الشهري وأفضل يوم من `DATA.stats` (نفس الشريط) · الإجمالي من `trade.trade_all` |

**القاعدة:** أي رقم ربح جديد ⇒ من `_pv_per_rows` (أو `trade_book`/`profit_view`/`trade_period` اللي فوقه) — ولا حساب أيام ثاني. الفحص: `d16_math.py` (30 فحص مقابل حساب مستقل).

## 📊 v3.22.2 — الأرباح: عشر خانات · الإجماليات ما تنقص بالحذف · الربح المحرّر بالعملات · بوتين بنفس العملة يتميّزون (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 97 · 98 | `GONE` · `COIN_LEDGER` | `Holy_Gone.json` (أرقام المحذوف) · `Holy_CoinLedger.json` (العملات المحرّرة) |
| 7058 · 7096 | `overview` | `total_profit` من `alltime_view` (ويّا المحذوف) · `today_profit` من الدفتر (`day_profit`) · `coins_today` · `coins_all` · `stats` |
| 13234 | `profit_view` | DCA الشرائي بوت حي (كان «محذوف») · الأسماء: العملة · النوع (· المجلد لو نفس النوع) · عدد الدورات من الدفتر · `tot.coins` للفترة |
| 14474 | `_PV_TYPE_ALL` | لانهائية · مدى · بلس · DCA شرائي · DCA بيعي |
| 14478 · 14543 | `coin_ledger_tick` · `coins_period` | 🪙 ربح DCA البيعي (`cycles_log`) + عملة إعادة الاستثمار (طابور التسليم) — كل حدث مرة بمعرّفه · بيومه · يبقى بعد الحذف |
| 16021 · 16998 | `alltime_view` · `_tp_alltime` | الإجماليات = الحي + المحذوف (المحرر · 💠 داخل الأوامر · 💠 للمُراكِم · العملات) |
| 17088 | `trade_stats` | (v3.22.3: صار من `trade_book` — شوف فوق) |
| 17096 | `_bot_label` | اسم البوت بالتقرير (النوع · محذوف؟) |
| 17112 | `trade_now` | + `rel_all` · `trade_all` · `coins_all` |
| 17135 | `build_report` | كل بوت بسطره لو العملة بيها أكثر من بوت (بيعات/دورات) · قسم «🪙 الربح المحرّر بالعملات» · إجمالي العملات |
| 27916 · 31426 | `_gone_archive` · `delete_bot` | لحظة الحذف: يلحّق الدفترين والأرشيف ثم يحفظ أرقام البوت الكلية |
| 34492 | `ledger_loop` | + `coin_ledger_tick` كل 30 ثانية |
| 37348 | `.stats` · `.st` (CSS) | خمسة × اثنين متساوية (الموبايل: v3.22.3 صفّين بالعرض — شوف فوق) |
| 37987 | `#stats` (HTML) | العشر خانات (بدل البطاقات الخمس + أوامر المنصة) |
| 39318 · 39321 · 39329 | `fmtCoin` · `rotSet`/`rotDraw` · `coinsModal` | تقليب خانات العملات كل ~3 ثواني · نافذة العملات |
| 39362 | `updTop` | يعبّي الخانات · شيلت رقاقة 🪙 DCA (صارت بخانتي العملات) |
| 42821 | `pcKpi` | نفس العشر خانات بالتقارير (الفترة فوق · الإجمالي تحت) |

## 🏁 v3.22.1 — DCA: آخر دورة · الجدولين الصافيين · رسم الكرت · طريق الربح (ح٤ ح٥ ح٦ ح٧)

**اللوحة:**

| السطر | الاسم | الدور |
|---|---|---|
| 44 | `APP_VERSION` | 3.22.1 |
| 1109 | `DCA_FEE_MAKER` · `DCA_FEE_TAKER` | 0.08% · 0.1% — للجدولين |
| 1231 · 1239 | `_dca_tp` · `_dca_live` | ح٥/ح٦: كل مستوى بالدورة: الحالة (done/part/live/mem/trail) · البعد عن السعر · المتوسط/الخروج/الربح الصافي لو وصله |
| 1445 | `_dca_snapshot` | + `rows` · `stop_after` · `tgt_prof` (ربح صافي لو خرج بالهدف الآن) · `dust` |
| 2938 · 6552 | `_dca_handoffs_of` · `accum_coin_handoff` | ح٧: ربح البيعي (عملة) من `cycles_log` ⇒ نفس تسليم عملة الجرد (نسبة العملة · نفس المحفظة · الباقي للمحفظة) · رسالة «ربح DCA محرَّر» |
| 7058 | `overview` | دولار الشرائي داخل «الربح المحرر» و«اليوم» · رقاقة 🪙 DCA للبيعي بس |
| 8476 | `_dca_finish_scan` | ح٤: `finished` ⇒ `stop_bot` (يطفّي الحارس) + تيليگرام/🔔 مرة وحدة (من حلقة الحارس) |
| 8649 | `ledger_tick` | ح٧: الشرائي من `cycles_log` ⇒ الدفتر اليومي (كل دورة مرة · `dca_seen`) |
| 26183 | `compute_dca_table` | ح٥: صافي بعد العمولة · المسافتين · القيمة · المجموع · رأس المال · التغطية وتحذيرها · الدرع يغيّر العمولة |
| 31675 | `control` (`start`) | يمسح `stop_after_cycle` قبل الإطلاق |
| 31843 | `control` (`last_on`/`last_off`) | ح٤: حقل `stop_after_cycle` بـ`save_state_keys` |
| 36832 · 36836 | `.dcaopts` · `.dcalast` · `.dcaviz` (CSS) | صف الدرع + آخر دورة · صندوق الرسم |
| 40793 · 40800 | كرت DCA (`viz` · `dlast`) | الرسم بدل الشريط · زر «🏁 آخر دورة ويخرج» |
| 40907 | `updDcaCard` | `dcaViz` · نص زر آخر دورة · «🏁» بسطر الحالة · `finished` |
| 40925 | `dcaViz` (JS) | ح٦: سلم عمودي SVG — المستويات بحالتها · المتوسط · الخروج ومنطقته · الآن · قمة/قاع الدرع · أسماء بلا تراكب |
| 40960 | `dcaLast` (JS) | نافذة تأكيد/إلغاء آخر دورة |
| 41001 | `dcaTable` (JS) | ح٥: جدول الدورة الحي (كان فارغ) |
| 44753 | `dcaPreview` (JS) | ح٥: جدول الخطة الصافي + الخلاصة + التحذيرات |

**المحركان** (أسطر v3.22.1):

| الاسم | بيعي | شرائي | الدور |
|---|---|---|---|
| `_close_finish` (`stop_after_cycle`) | 672 | 696 | ح٤: بعد الإغلاق ⇒ `_finish` بدل الانتظار |
| `_log_cycle` · `_finish` | 695 · 705 | 719 · 729 | ح٧: `cycles_log` (آخر 300) · ح٤: `finished` + سطر 🏁 |
| ↳ `finished` · `init` + آخر دورة | 819 · 829 | 843 · 853 | ينتظر/يرجع لدورة لو انمسح العلم · ما يحط أساس |
| ↳ `waiting` + آخر دورة | 902 | 926 | ينتهي فوراً |
| ↳ الإغلاق: أول محاولة بأفضل سعر | 1064 | 1088 | `tries` — الهامش 0.03% من المحاولة الثانية |

## 🛡️ v3.22.0 — DCA: الصافي بعد العمولة · إغلاق بلا خسارة · درع الحركة القوية (ح١ ح٢ ح٣)

**اللوحة:**

| السطر | الاسم | الدور |
|---|---|---|
| 44 | `APP_VERSION` | 3.22.0 |
| 1445 | `_dca_snapshot` | أمان المجمّع بعدد مستوياته (`ns`) · `total_net` (القديم ينقدّر بالآخذ) · ربح «لو أغلقت الآن» صافي بعد العمولتين · `trail_on`/`trail_pct`/`trail_peak`/`trail_tp` |
| 26711 | `deploy_dca` | `trail_on` · `trail_pct` (0.05–5 · افتراضي 0.3) بالإعدادات |
| 31833 | `control` (`buy_now`) | مسموح بمرحلة الإغلاق كمان (`buying`) |
| 31953 | `control` (`trail_on`/`trail_off`) | الدرع من الكرت — `save_state_keys` بحقل `trail_on` بس |
| 34347 | `notifier_loop` (DCA) | رسالة الدورة: الشرائي بالدولار (اشترى/كلّف/باعها) · الإشارة الحقيقية · «صافي بعد العمولة» · «إغلاق يدوي» |
| 36842 | `.dcashield` (CSS) | زر الدرع (مطفي · `.on` أخضر) |
| 40800 · 40818 | كرت DCA (`dtrail`) | زر الدرع تحت زر الإغلاق ⇒ `dcaShield` |
| 40914 | `updDcaCard` (`trk`) | سطر الحالة: «🛡️ يتتبّع القمة/القاع X» · «🎯 يتتبّع … للشراء/للبيع» · نص الزر وحالته |
| 40966 | `dcaShield` (JS) | نافذة تأكيد التشغيل/الإطفاء بالشرح ⇒ `ctl(dir,'trail_on'/'trail_off')` |
| 40963 | `dcaBuyNow` (JS) | الوصف بالصافي (`total_net`) |
| 40842 · 40993 | `dcaLadderInline` · `dcaLadder` | المخزون بالدرع: «🛡️ بالذاكرة — الدرع يتتبّعها» |
| 44673 · 44750 | `openDeployDca` · `dcaFormBody` | مربّع «🛡️ درع الحركة القوية» + خانة النسبة (تظهر لما ينختار) |

**المحركان** (`dca.py` · `dca_buy.py` — أسطر v3.22.1):

| الاسم | بيعي | شرائي | الدور |
|---|---|---|---|
| `_CTL_KEYS` · `_ctl_merge` · `_ctl_fresh` | 42 · 63 · 78 | 42 · 63 · 78 | د٥: حقول اللوحة تندمج قبل كل حفظ (ما تضيع ضغطة) |
| `_dir_sync` · `save_json` | 89 · 104 | 89 · 104 | د١٢: fsync للمجلد بعد استبدال الحالة |
| `log_history` | 131 | 131 | د١٣: نفس سطر ❌/«⚠️ تعذّر» مرة كل 5 دقايق |
| `check_order` | 385 | 408 | يرجّع `fee`/`feeCcy` |
| `FEE_FALLBACK` · `CLOSE_TOL` · `CLOSE_SLIP` | 400 | 423 | 0.1% · 0.05% · 0.03% |
| `_fee_net` · `_f_net` · `_recalc` · `_rec_fill` | 425 · 444 · 452 | 448 · 467 · 475 | د١: الصافي من عمولة الأمر · `total_net` |
| `_trail_on` · `_trail_pct` | 463 | 486 | الدرع: الحالة (الكرت) تغلب الإعدادات |
| `get_book` · `place_ioc` · `confirm_order` | 476 · 488 · 509 | 499 · 511 · 532 | أفضل سعر بالدفتر · أمر حد فوري · انتظار النهاية |
| `cancel_ladder` | 532 | 555 | يلغي الأمان ويسجّل أي تنفيذ قبل الإلغاء · الباقي للمخزون |
| `topup_ladder` | 568 | 591 | يكمّل أوامر المنصة من أقرب مخزون ما تجاوزه السعر (بلا درع) |
| `exec_group` · `grp_settle` | 591 · 606 | 614 · 629 | د٢: المجمّع فوري بأرضية/سقف المستويات · `pending_grp` قبل التأكيد |
| `_close_apply` · `_close_finish` · `_back_to_selling` | 640 · 654 · 683 | 663 · 677 · 707 | ح٢: قيد الإغلاق · الإنهاء (`last_cycle` · غبار) · الرجوع للمراقبة |
| `run_cycle` | 713 | 737 | الحلقة |
| ↳ «اشترِ/بِع الآن» | 803 | 827 | يدوي سوقي · ضغطة قديمة بلا دورة تنلغي |
| ↳ `selling` | 913 | 937 | مزامنة · الدرع ينشغل ⇒ الأوامر للذاكرة · التجميع/التتبّع · الهدف وتتبّعه |
| ↳ `buying` | 1002 | 1026 | تعافٍ · حد الهدف (±0.05%) · إلغاء الأمان · IOC سقفه التعادل · جزئي · رجوع |

## 🔒 v3.21.10 — الإيقاف والاستئناف: حد مضبوط · تأكيد · كتابة آمنة · سلم بالضبط · إشعار مرة وحدة

**اللوحة:**

| السطر | الاسم | الدور |
|---|---|---|
| 44 | `APP_VERSION` | 3.21.10 |
| 165 | `save_state_keys` | 🔐 ب٢٨: حقول التحكم بس على أحدث نسخة من ملف الحالة — بصمة الملف قبل القراءة = بعد الكتابة المؤقتة ⇒ استبدال · تغيّرت ⇒ إعادة (20) · الأخيرة بأقصر نافذة (قراءة ⇒ استبدال ⇒ fsync) |
| 8334 | `stop_bot` | `status` بـ`save_state_keys` (الملف ما موجود ⇒ مثل قبل) |
| 31839 · 31969 | `control` (DCA: `buy_now` · `pause`/`resume`) | الحقل بس (`manual_buy_now` · `paused`) — المحرك DCA نفسه ما انلمس |
| 32000 | `control` (`_cpx`) | سعر السوق: `PX` ⇐ `current_price` بملف الحالة |
| 32009 | `control` (`pause_buy`/`pause_sell`) | ب٢٧: الحد = سعر السوق لحظة الضغط (نفس زر الكرت) · بلا سعر ⇒ العلم القديم (المحرك يثبّته) |
| 32043 | `control` (`accum_*` بسعر) | ب٢٥: الأرضية ≤ max(السوق، الأرضية الحالية) · السقف ≥ min(السوق، السقف الحالي) · بالجهة الغلط ⇒ تتثبّت + «⚠️» برسالة الرد · بلا سعر ⇒ رفض |
| 32084 | `control` (الحفظ) | ب٢٨: `save_state_keys` بحقلي الحد والعلم بس (كان `save_json_atomic` للملف كله) |
| 7165 · 7216 | `_FEED_SKIP` · `feed_all` | ب٣٠: سطرا المحرك «انحسبت بالخفاء» و«] حُجز مستوى» ما يطلعون بمركز 🔔 (يبقون بسجل البوت) — إشعار العبور يطلع مرة وحدة من اللوحة |
| 34173 · 34180 | `_accx_snap` (`cb` · `cs`) | مجموع العملة المقطوعة (شراء · بيع) لنافذة التأكيد |
| 39439 | `accumPrompt` (JS) | حد فعّال ⇒ `resumeConfirm` · إيقاف بانتظار البوت ⇒ إلغاؤه · غير فعّال ⇒ نافذة الحد معبّاة بسعر السوق كامل · الحد بالجهة الغلط ⇒ الخادم يثبّته ويرجّع التحذير |
| 39479 | `resumeConfirm` (JS) | ب٢٦: كم درجة · كم عملة · تدفع/تستلم بالسوق · بأسعار الدرجات · التوفير/الزيادة · عمولة آخذ · دولارك الحر يغطي كم · المحفوظ يرجع بمكانه |
| 42636 | `gridDetails` (`gd_pb`/`gd_ps`) | ب٢٧: نفس زرّي الكرت (`accumPrompt`) |
| 42695 | `fillDrawer` (`d_ab`/`d_as`) | نفس الشي (كود ميت — احتياط) |

**المحركات** (ب٢٩ · سطر بالرأس + 10 أسطر بكل محرك جرد · DCA وإعادة الاستثمار ولا بايت):

| الاسم | لانهائي | مدى | بلس | الدور |
|---|---|---|---|---|
| `_cu_apply` (بيع جزئي · شراء جزئي) | 1936 · 1976 | 2039 · 2079 | 2032 · 2072 | سعر الأمر المقابل على السلم (`snap_rung`) |
| `_cu_apply` (بيع · شراء) | 2003 · 2028 | 2106 · 2131 | 2099 · 2124 | نفسه — ومفتاح الذاكرة بنفس سعر البوت العادي |
| `_sa` (المولّد · شراء) | 2313 | 2416 | 2409 | سعر بيع الدرجة المحسوبة على السلم ⇒ نفس كميتها بالبوت العادي |
| `_anc` (المولّد · بيع) | 2367 | 2470 | 2463 | سعر شراء درجة المخزون على السلم |
| `anc` (اللحاق تحت الأرضية) | 2459 | 2562 | 2557 | الدرجة اللي تنحجز بالمخزن على السلم |

**بصمات:** اللوحة `39107f27…` · المحركات (sha256 أول 10): جرد `e5c88bc86f` · نطاق `41446463b9` · بلس `3e71b09b97` · DCA `3a062709a7` · DCAB `44adcb1d1b` · إعادة الاستثمار `75c9e45c73` (الثلاثة الأخيرة ما تغيّرت) ·
بصمات اللوحة (`_eng_fp`): جرد `0eda1e70` · نطاق `d5b7bb91` · بلس `6f49f75b`.

---

## 🎨 v3.21.9 — الهوية مثل قبل · تلميح سحب (اللوحة بس · المحركات = v3.21.8)

| السطر | الاسم | الدور |
|---|---|---|
| 44 | `APP_VERSION` | 3.21.9 |
| 37985 | الهوية (HTML) | «⚡ The Holy Dashboard» + الإصدار + `#pulse` — مثل قبل v3.21.8 (بلا شعار · بلا Sora) |
| 37340 | `.hrow` (CSS grid) | 🔔 يمين · الهوية بالوسط · ▶️ ⏹️ يسار · بطاقات الأرباح سطر تحت |
| 38032 | `.navhint.l` · `.navhint.r` (HTML) | سهمين SVG · `aria-hidden` |
| 37326 | `.navhint` (CSS) | شفاف · `pointer-events:none` · يبين بـ`.navwrap.hint.ml/.mr` · `show` = 0.45 + حركة 3 مرات (`navHL`/`navHR`) |
| 45440 | `navSync` (JS) | الباقي بكل جهة (RTL) ⇒ `ml`/`mr` |
| 45447 | المؤقّت (JS) | بعد ثانيتين: `hint` ثم `show` (يتأخر) |

---

## 💵 v3.21.8 — ب٢٤ + الشريط العلوي

**المحركات:**

| الاسم | لانهائي | مدى | بلس | الدور |
|---|---|---|---|---|
| `_cu_afford` | 1645 | 1748 | 1741 | أطول بادئة (من الحافة) يغطيها الدولار الحر · ولا درجة ⇒ [] + تهدئة (`catchup_wait.buy.nf`) · سطر 💵 (`cu_afford_log`) |
| `execute_catchup_batch` | 1695 | 1798 | 1791 | الشراء ⇒ `_cu_afford` قبل المحاولات (4 أسطر) |
| `balance_direct(ccy, zero_ok)` | 1064 | 1167 | 1117 | zero_ok: رد سليم بلا العملة = صفر (الافتراضي القديم) |

**اللوحة:**

| السطر | الاسم | الدور |
|---|---|---|
| 34146 | `_accx_afford` | نفس حساب المحرك: K من N · `q_av` = الدولار الحر بعملة التسعير |
| 34164 · 34184 · 32066 | `_accx_snap` (`ab`/`qa`/`qn`) · `_accx_msg` · `control` (الاستئناف) | الكرت · الإشعار · رسالة الزر |
| 32551 | `balances_once` | + عملة التسعير (`q_av`) |
| 39421 | `accChipsOf` (JS) | شارة «💵 يغطي K/N» |
| 37985 · 37326 | الهوية + `.hrow` (CSS grid) | 🔔 يمين · الهوية بالوسط · ▶️ ⏹️ يسار — (v3.21.9: الهوية رجعت مثل قبل · Sora انشال ⇐ فوق) |
| 45440 | `navSync` · `.navwrap` (CSS) | (v3.21.9: الأسهم والخط انشالوا ⇐ تلميح `.navhint` فوق) |

---

## 🎨 v3.21.7 — واجهة (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 32624 | `STABLE_CCY` · `_WREF` · `WFX` · `BFX` | العملات المستقرة (بلا أثر) · مرجع اليوم بالذاكرة · أثر كل محفظة · حسابات البوتات |
| 32631 | `_px_ref` · `_px_ref_save` | سعر أول اليوم لكل عملة ⇒ `Holy_PxRefW.json` |
| 32668 | `_fx_coin` | أثر عملة = الكلي × (السعر − المرجع) |
| 32683 | `_bot_fx` | حسابات بوتات مو مضافة كمحفظة — عملة كل حساب مرة وحدة |
| 32551 | `balances_once` | رصيد البوت يتصفّر قبل القراءة + `base_eq` · المحافظ: `tot`/`lock`/`fx`/`pct` + `WFX` |
| 32091 | `settings_payload` | + `fx` لكل محفظة · `bot_fx` · `fx_day` |
| 45410 | `fxChip` · `fxRow` · `openWalletView` (JS) | محفظتي: شارة أثر السعر · صف العملة (الكلي · 🔒 المحجوز · النسبة · الأثر) · قسم حسابات البوتات |
| 41170 | `openSettings` (JS) | قسم «🔔 التنبيهات والصوت»: `sMute` · `sSound` |
| 45440 | `navSync` · `navNudge` (JS) | صف الأزرار: `#navwrap.ml/.mr` (حافة باهتة + سهم) · تلميحة أول مرة (`nav_peek`) |
| 38585 | `toggleNotif` (JS) | درج الإشعارات + `#npScrim` + سحب لليمين يسكّر · Esc |

---

## 🧾 ب١٩ — بيع المخزون ما ياكل عملة محجوزة (v3.21.6 · المحركات بس)

| الاسم | لانهائي | مدى | بلس | الدور |
|---|---|---|---|---|
| `_PB_SEEN` · `_partial_buy_coins` | 1085 | 1188 | 1138 | عملات الشراء النص منفّذ + يحفظ معرّفات الأوامر المفتوحة بنفس اللحظة (فشل ⇒ تنمسح) |
| `UNPROC_GRACE` · `_unproc_buys` | 1113 | 1216 | 1166 | شراء «حي» بالدفتر ومو مفتوح بالمنصة = نفّذ ولسه ما انعالج ⇒ True (ما نعرف ⇒ True · قائمة مقطوعة ⇒ False · عالق >120ث ⇒ False + سطر مرة وحدة) |
| `_real_rec` | 1140 | 1243 | 1193 | سجل **مشترى** = بكلفة أو بكمية شراء (نفس `process_sell_fill`) — غيره مخزون |
| `_inv_split` | 1148 | 1251 | 1201 | (عملات المشتراة · عملات المخزون) بالذاكرة + المخزن — سجل تالف ما يوقف الحساب |
| `_inv_hold` | 1164 | 1267 | 1217 | المحجوز صلب قدّام المخزون: المشتراة بالذاكرة/المخزن + الكسر + شراء نص منفّذ (None = ما نعرف) |
| `_inv_free` | 1174 | 1277 | 1227 | الحرة للمخزون = المتاح − المحجوز صلب |
| `_inv_gated` · `_inv_wait_set` · `_inv_lock_log` | 1183 | 1286 | 1236 | تهدئة بيع المخزون بسعره (`inv_wait`: 5 دق تتضاعف لحد ساعة — مو `sell_wait`) · سطر 🔒 كل نص ساعة كحد أعلى |
| `_free_coins` | 544 | 556 | 559 | + الشراء اللي ما انعالج ⇒ None |
| `_resume_cover_sells` | 577 | 589 | 592 | «مشترى» = `_real_rec` · شراء ما انعالج ⇒ المخزون ينتظر بالمخزن (المشترى يكمل عادي) |
| `_cu_match` | 561 | 573 | 576 | تعادل بالكمية ⇒ السجل المشترى أول |
| `place_limit_sell` (`_inv_x`) | 920 | 1023 | 973 | بيع مخزون بكميته (مو مشترى · مو بعد شراء · مو أمر ينتبنّى) ⇒ لازم الحرة تغطيه · ما تغطي ⇒ `inv_wait` + 🔒 · السجل يبقى · الوراثة من سجل بنفس النوع |
| 🩹 (`place_limit_sell`) | 987 | 1090 | 1040 | المنصة رفضت لنقص ⇒ النشر الجزئي لبيع المخزون بكميته من غير المحجوز بس · وإلا تهدئة المخزون |
| اللحاق (`monitor_and_recover`) | 2532 | 2637 | 2630 | المشترى بالدرجة أول ودائماً · سجل المخزون بالحرة الصلبة (ما تغطي ⇒ تهدئة) · المحسوب بالحرة بعد كل المطالبات (الأوطى أول) |
| سلّم البيع (`monitor_and_recover`) | 2641 | 2746 | 2741 | المشترى بالدرجة أول · درجة بيها بس مخزون بتهدئة ⇒ تنعبر (السلّم ما يوقف) |

**الحالة:** حقول جديدة: `inv_wait[سعر]` (تهدئة بيع المخزون) · `last_invlock_log` (آخر سطر 🔒) · `sell_wait[سعر]` نفسه القديم وما يلمسه المخزون.
**نقاط الكتابة على OKX:** ولا وحدة جديدة — الفحوص قراءة (قائمة الأوامر المفتوحة + الرصيد).

---

## 🧮 تدقيق الكميات الدوري (v3.21.5 · اللوحة بس — قراءة فقط)

| السطر | الاسم | الدور |
|---|---|---|
| 10606 | `GUARD_QA_GAP` · `GUARD_QA_CENT` · `_QA_LIM_AR` | فجوة يوم ⇒ خط أساس · أصغر فرق يبلّغ (سنت) · أسباب التأجيل بالعربي |
| 10614 | `_gd_qa_f` | رقم آمن (فاضي ⇒ 0 · مو رقم ⇒ nan حتى ينكشف تالف) |
| 10624 | `_gd_qa_bot` | لقطة كميات بوت من ملف حالته: الحيّة بنوعها · ذاكرة مشتراة/مخزون · بصمة المخزون · الكسر · حقن · رأس مال · تسليمات · مخزون المجمّع · مشاكل السجلات |
| 11142 | `_gd_qa_event` | حدث مرة لكل حالة · «علمت» يسكّته لحد تغيّر >25% |
| 11161 | `_gd_qa_keep` | فحص مؤجّل ⇒ الحدث المفتوح يبقى |
| 11167 | `_gd_qty_audit` | الفحوص الأربعة لكل محفظة × عملة شبكة (منطق خالص على لقطات الجولة) |
| 11528 | `GUARD_QA_SAMPLE` · `_QA_SEEN` · `_QA_SEEN_LOCK` | المراقب: كل 20 ثانية · أوامر البيع بنوعها (بالذاكرة) |
| 11533 | `_gd_qa_sample` | يلمح `limit_sells` لكل بوت شبكة (ملف الحالة بس) |
| 11564 | `qa_sample_loop` | حلقته (تبدي بعد 15 ثانية) |
| 11575 | `guard_qa_lines` | قسم التقرير التشخيصي |
| 9593 | `_gd_gather` ⇒ `qa_bots` · `qa_seen` | الجمع: ختم الملف قبل القراءة + اللقطة + نسخة المراقب |
| 9793 | `_gd_gather` (٧) | ختم الملفات بعد الرصيد والأوامر (تغيّر ⇒ تأجيل) |
| 9849 · 9928 | `_gd_apply` | تعليق باللقطة بس: `bot_fills` (رقم · جهة · كمية · عمولة بالعملة) · `ev_q` (مجموع الأدلة لكل عملة) — ولا سلوك تغيّر |
| 12268 | `guard_scan` | يستدعي التدقيق بعد مراقبة التداول (خطأ ⇒ سطر بالسجل، الجولة تكمل) |
| 12704 | `guard_view` ⇒ `qa` | للنافذة |
| 12825 | `guard_selfcheck` | ثوابته: خط الأساس رقم · ولا عدّاد سالب |
| 12850 | `guard_report_lines` | يضيف قسم التدقيق |
| 48852 | `diag_bundle` | `qty_audit.json` |
| 48551 | `main` | يشغّل `qa_sample_loop` ويّا الرقابة |
| 42135 | `guardRender` (JS) | قسم «🧮 تدقيق الكميات»: صف لكل عملة · فروق الحجم · مشاكل السجلات |

**الحالة بـ`Holy_Guard.json` ⇒ `qa`:** `c[محفظة:عملة]` (`S0` خط الأساس · `isig` بصمة المخزون · `bsig` البوتات · `inj`/`invs` العدّادات · `tb` تنفيذات الشراء النص منفّذ ·
`linv`/`invf`/`igl` أوامر المخزون · `usf` بيع برقم ما شفناه · `q2` · `n`/`first`/`d` التأكيد · `drift`) · `sz` فروق الحجم · `b` مشاكل السجلات · `view` للعرض.
**نقاط الكتابة على OKX:** ولا وحدة جديدة (قراءة فقط) — الطلبات نفسها اللي كانت الرقابة تسويها.

---

## 🧮 ولا ذرة ضياع (v3.21.4 · المحركات بس)

| الاسم | لانهائي | مدى | بلس | الدور |
|---|---|---|---|---|
| `_mem_merge` | 1259 | 1362 | 1312 | التزام بالذاكرة: نفس الدرجة ونفس النوع ⇒ ينجمع (ولا ينرمى) |
| `_mem_px` | 1284 | 1387 | 1337 | أسعار سجلات الذاكرة/المخزن الحقيقية (`placeable` = اللي ينحط هسه بس) |
| `_rung_has_buy` | 1304 | 1407 | 1357 | الدرجة بيها التزام شراء حقيقي |
| `_qty_carry` · `_dust_units` | 1317 · 1327 | 1420 · 1430 | 1370 · 1380 | فرق التدوير والكسور (أصغر من حد المنصة) ⇒ `dust_bq` ⇒ ينضم لأول شراء بعد بيع |
| `_cancel_rest` | 1338 | 1441 | 1391 | أمر انلغى من برّا ⇒ الباقي (أو كله) للذاكرة بسجلّه · البيع لتحت |
| `_mark_handled` | 1044 | 1147 | 1097 | تنفيذ ينحسب مرة وحدة (حدث WS المتأخر ما يتبنّى نسخة ذاكرة) |
| `_accum_store(…, merge)` | 458 | 470 | 473 | التزام شراء ثاني بنفس الدرجة بالمخزن ⇒ ينجمع |
| فحص التكرار بالشراء الحي | 816 | 879 | 869 | التزام بكمية ما يرجّع «تم» ⇒ ينحفظ بالذاكرة |
| فرق التدوير (`_rcarry`) | 773 | 798 | 826 | الكمية بخانتين: الفرق ينحفظ (ما يضيع ولا يزيد) |
| بيع مخزون ودرجته محجوزة | 1548 | 1651 | 1644 | ما ينضاف التزام ثاني (الدولار يبقى حر) · وأصغر من الحد ⇒ للكسور |
| حد اللحاق (شراء · بيع) | 2446 · 2497 | 2549 · 2601 | 2542 · 2595 | يشوف بيوع/شراءات الذاكرة والمخزن ⇒ ما يشتري درجة عملتها ببيع ذاكرة |
| بداية الإرجاع (شراء · بيع) | 2574 · 2622 | 2679 · 2727 | 2672 · 2720 | أقرب أمر ذاكرة للسعر يرجع أول (أمر بعيد نص منفّذ ما يصير مرساة) |
| حافة الاستئناف (مخزن ⇒ أمر حد) | 626 · 2421 | 638 · 2524 | 641 · 2517 | درجة أقل من ربع درجة عن السعر ⇒ أمر حد بسعرها (مو مجمّع) |
| إلغاء من برّا (استطلاع · WS) | 2193 · 2750 | 2296 · 2900 | 2289 · 2851 | قبل المعالجة ⇒ حفظة وحدة |
| `_plus_gap_migrate` (بلس) | — | — | 1419 | مرة وحدة: بيوع مخزون قديمة جوّا فجوة n+1 أو زوجها محجوز ⇒ تنشال (العملة حرّة) |

---

## 🧲 الدرجات ثابتة كالحديد (v3.21.3 · أسطر v3.21.10)

| الاسم | لانهائي | مدى | بلس | الدور |
|---|---|---|---|---|
| الأرضية بعد حارس الفجوة | 800 | 863 | 853 | الشراء اللي نزل تحت الأرضية بالحارس ⇒ قاعدة الأرضية (ما ينحط حي) |
| السقف بعد حارس الفجوة | 901 | 1004 | 954 | بالعكس للبيع |
| حارس الفجوة يشوف المحجوز والذاكرة | 793 · 894 | 837 · 977 | 846 · 947 | أمر جديد يبعد عن كل أوامر الجهة الثانية (حيّة · محجوزة · ذاكرة) |
| حزام الأمان (شراء · بيع) | 813 · 914 | 876 · 1017 | 866 · 967 | أمر جديد ما ينحط على درجة بيها أمر ذاكرة/محجوز من نفس الجهة |
| سقف الأمر المجمّع (بيع · شراء) | 1720 · 1722 | 1823 · 1825 | 1816 · 1818 | ولا درجة تنشرى أغلى/تنباع أرخص من سعرها |
| ولا شي انفّذ ⇒ الأعمق لحاله | 1790 | 1893 | 1886 | درجة على الحافة ما تعطّل الباقي |
| تهدئة 20ث | 1798 | 1901 | 1894 | ولا محاولة انفّذت ⇒ 20 ثانية (`catchup_wait`) |
| باقي البيع الجزئي | 1965 | 2068 | 2061 | يفقد علامة «محسوب» (مثل الشراء الجزئي) |
| الترحيل مرة وحدة | 2266 | 2369 | 2362 | يشيل الدرجات المحسوبة غلط بمكان بيع/فجوة من حالة قديمة (`gap_fix_v`) |
| حد المولّد (شراء · بيع) | 2304 · 2347 | 2407 · 2450 | 2400 · 2443 | درجة الشراء تحت أدنى بيع بالفجوة · البيع فوق أعلى شراء |
| إطلاق المحجوز داخل الحد (بيع · شراء) | 2395 · 2412 | 2498 · 2515 | 2491 · 2508 | الحد تغيّر وإنت موقف ⇒ اللي داخله مثل الاستئناف |
| `_resume_spread(…, lim)` | 620 | 632 | 635 | `lim` = الحد الفعّال: يرجّع بس اللي داخله |
| ذاكرة عالقة (شراء · بيع) | 2433 · 2489 | 2536 · 2593 | 2529 · 2587 | ماكو أمر حي بالجهة الثانية ⇒ أوامر الذاكرة اللي قطعها السعر تنلحق بكميتها |
| بداية التمديد (شراء · بيع) | 2580 · 2628 | 2685 · 2733 | 2678 · 2726 | أول درجة قانونية (مو الفجوة) · المحجوز بعيد ⇒ أول درجة تحت/فوق السعر |

---

## 🔁 الأزرار · عدّاد المقطوع · 🔌 الانقطاع والكهرباء (v3.21.2 · أسطر v3.21.10)
**اللوحة:**

| السطر | الاسم | الدور |
|---|---|---|
| 138 | `_dir_sync` | 🔌 fsync للمجلد بعد `os.replace` (ويندوز: يتجاوز) |
| 152 | `save_json_atomic` | مؤقت + fsync + استبدال + تثبيت المجلد |
| 1064 | `bot_snapshot` ⇒ `accx` | لقطة الكرت: عدّاد الإيقاف |
| 34164 | `_accx_snap` | `nb`/`ub` شراء مقطوع + مبلغه · `ns`/`us` بيع · `kb`/`ks` كل المحفوظ (يرجع بأماكنه) |
| 32060 | `control` (الاستئناف) | «N بأمر واحد (≈ X$) · M ترجع أوامر بأماكنها» |
| 39401 | `accLbls` (JS) | اسما زري الكرت (نفس الحساب بالتحديث وبعد الضغط) |
| 39404 | `accBtnSync` (JS) | يبدّل الاسم فوراً بعد الضغط |
| 39421 | `accChipsOf` (JS) | الشارة: وقت الإيقاف المقطوع بس · بلا إيقاف (حجوزات المدى) مثل قبل |
| 39439 | `accumPrompt` (JS) | إيقاف (نافذة الحد) / استئناف فوري · تحديث محلي فوري |
| 36418 | أزرار كرت الجرد | `accumPrompt(botOf(b.dir)||b, …)` — الحالة الحالية |
| 37742 · 37746 | أزرار كرت DCA | الشراء الفوري/الجدول/السلم بالأرقام الحالية · ⏸/▶️ بالحالة الحالية ويتبدّل فوراً |
| 42561 | `gridDetails` (JS) | «▶️ استئناف (N)» · «▶️ إلغاء الإيقاف» للإيقاف المعلّق |

**المحركات:**

| الاسم | لانهائي | مدى | بلس | الدور |
|---|---|---|---|---|
| `_SAVE_HOLD` | 88 | 98 | 102 | 🧾 تأجيل الحفظ لمجموعة تغييرات لازم تنحفظ سوا |
| `_dir_sync` | 91 | 101 | 105 | 🔌 fsync للمجلد بعد حفظ الحالة |
| `save_json` | 106 | 116 | 120 | يحترم `_SAVE_HOLD` · يدمج حقول التحكم · يثبّت المجلد |
| `log_trade_history` | 134 | 144 | 148 | 🔌 سجل ذرّي (مؤقت ثم استبدال) + `.bad` للتالف |
| `_cu_check_cl` | 355 | 367 | 370 | سؤال المنصة بمعرّفنا (clOrdId) · 51603 = ما موجود |
| `_cu_rejected` | 376 | 388 | 391 | رفض أكيد (1/2 · 51xxx · مفتاح/توقيع/حد) مقابل رد مبهم (50001 · 50004 · 50013 · 50026 · غيره) |
| `_NEXT_CL` · `_ADOPT_ORD` | 1021 | 1124 | 1074 | معرّف ثابت للأمر الجاي · أمر موجود بالمنصة ينسجل بدل ما ينرسل (مرة وحدة، مثل `_SELL_EXTRA`) |
| `_cu_ccl` | 1025 | 1128 | 1078 | معرّف أمر الدرجة: البوت + K + وقت القيد (ملي ثانية) + رقم الدرجة |
| `_cu_keep_cl` | 1036 | 1139 | 1089 | أمر الدرجة اللي بنص معالجتها: ما ينلغى كيتيم ولا ينتبنّى |
| منظّف الأيتام | 2155 | 2258 | 2251 | يتجاوز أمر الدرجة اللي بنص معالجتها |
| `execute_catchup_batch` | 1695 | 1798 | 1791 | القيد قبل الإرسال · يحسم القيد السابق أول |
| `_cu_journal` | 1818 | 1921 | 1914 | حسم أمر مجمّع مصيره ما انعرف (انقطاع) |
| `_cu_apply` | 1869 | 1972 | 1965 | معالجة المنفّذ درجة درجة (كل درجة بحفظة وحدة مع علامتها) |
| `_mv_restart` | 1420 | 1523 | 1516 | انقطاع بنص نقل أمر ⇒ يكمل النقل |
| `_cancel_to` · `_mv_finish` | 1431 · 1455 | 1534 · 1558 | 1527 · 1551 | علامة `_mv` قبل الإلغاء · إكمال النقل |
| كتلة القيد بالمراقبة | 2235 | 2338 | 2331 | قبل أي أمر جديد: القيد ينحسم أو ولا أمر هالدورة |

---

## 📦 إشعار عبور درجات الإيقاف · 🧱 أدنى سعر (v3.21.1 · أسطر v3.21.10)
**اللوحة:**

| السطر | الاسم | الدور |
|---|---|---|
| 34056 | `_ACCX` · `_ACCX_FILE_KEY` · `DASH_EVENTS` | الدرجات المبلّغة لكل بوت/جهة (بملف `Holy_Notify.json` مفتاح `__accx__`) · أحداث اللوحة لمركز 🔔 |
| 34061 | `_px_s` | سعر للعرض بأرقامه المعنوية (الرخيصة ما تصير 0.0000) |
| 34075 | `_accx_ok` | نفس قيود المحرك وقت الاستئناف: الشراء فوق أدنى سعر · النطاق داخل حدّيه |
| 34132 | `_accx_levels` | المقطوع بس من المخزن (شراء ≥ السعر · بيع ≤ السعر) |
| 34184 | `_accx_msg` | (رسالة تيليگرام، سطر 🔔): العدد · المعدل الموزون · الكمية والمبلغ · لو تستأنف هسه · العمولة |
| 31840 · 31970 | `_accx_state` · `_accx_save` | تحميل كسول من الملف · حفظ بس لو تغيّر (والبوتات المحذوفة تنشال) |
| 34254 | `_accx_tick` | مرة وحدة لكل درجة بكل إيقاف · تنتسى الدرجة اللي طلعت من المخزن · الإيقاف يخلص/الحد يتغيّر ⇒ يبدي من جديد |
| 34308 | `_dash_event` | يضيف لـ`DASH_EVENTS` (آخر 40) |
| 34315 | `notifier_loop` | ينادي `_accx_tick` لكل بوت جرد (بدل «📦 مخزن الشراء — المخزون») · `_accx_save` بآخر كل دورة |
| 7202 | `feed_all` | يضم `DASH_EVENTS` لمركز الإشعارات الداخلي |

**المحركات:** `_min_guard` — لانهائي س694 · نطاق س706 · بلس س709 ·
يُنادى بأول كتلة التوليد (المحسوبة تحت أدنى سعر تنشال) وبأول استئناف الشراء (الحقيقية تحته ترجع للذاكرة) · والمولّد يوقف عند أدنى سعر.

---

## ⏸📦 الإيقاف/الاستئناف بالتجميع (v3.21.0 · أسطر v3.21.10)
**المحركات** (أسطر ملفات المحرك نفسها — مضمّنة باللوحة `_ENGINE_B64` · `_GRIDR_B64` · `_GRIDP_B64`):

| الدالة | لانهائي `main.py` | مدى | بلس | الدور |
|---|---|---|---|---|
| `_ctl_merge` | 72 | 82 | 86 | 🔐 حقول التحكم اللي غيّرتها اللوحة تنأخذ قبل الحفظ (مقارنة ثلاثية ببصمة الملف) |
| `save_json` | 106 | 116 | 120 | يدمج قبل الكتابة · يسجّل بصمة اللي كتبه |
| `_accum_store` | 458 | 470 | 473 | 📦 المخزن: المشترى يندمج · المخزون بحسابه · الحقيقي يحل محل المولّد · bulk |
| `_free_coins` | 544 | 556 | 559 | 🪙 العملة الحرّة = المتاح − الذاكرة − المخزن − الكسر − شراء نص منفّذ |
| `_cu_match` | 561 | 573 | 576 | 🎯 سجل الدرجة بالضبط (سعر + أقرب كمية) — يشطب المطابق بس |
| `_resume_cover_sells` | 577 | 589 | 592 | 🪙 استئناف البيع بقدر العملة (المشتراة أولاً · المخزون اللي ما يتغطى ينشطب) |
| `_resume_spread` | 620 | 632 | 635 | 📦 غير المقطوع: الأقرب 4 ينتشر والباقي للذاكرة |
| `_min_guard` | 701 | 713 | 716 | 🧱 أدنى سعر: المحسوبة تحته تنشال · الحقيقية للذاكرة بالاستئناف (v3.21.1) |
| `_cu_live_set` | 742 | 754 | 757 | 🧠 بعد الأمر المجمّع: الأقرب 4 حيّة والباقي للذاكرة مباشرة |
| `execute_catchup_batch` | 1695 | 1798 | 1791 | ⚡ الأمر المجمّع (تهدئة · _HANDLED · مطابقة · جزئي) |
| `التوليد` | 2254 | 2357 | 2350 | كل درجة يقطعها السعر خلف الحد تنحسب بالخفاء (بـmonitor_and_recover) |
| `الاستئناف` | 2395 | 2498 | 2491 | ▶️ المقطوع بأمر واحد (بـmonitor_and_recover) |
| `start_bot` | 2682 | 2787 | 2782 | أساس الدمج + قراءة اللوحة كل حلقة |
| تمديد البيع (بلس بس) | — | — | 2735 | ➕ ما يحط بيع تحت سعر السوق |

**اللوحة:** `control` (س26864) — `pause_buy`/`pause_sell` = إيقاف بس · `accum_buy`/`accum_sell` بلا سعر = استئناف بس، بسعر = تفعيل/تحديث الحد ·
الواجهة: `accumPrompt` (س38452) · أزرار الكرت (س37480) · `gridDetails` (س41728).
**قاعدة:** أي حقل تحكّم جديد تكتبه اللوحة بملف الحالة ⇒ ينضاف لـ`_CTL_KEYS` بالمحركات، وإلا حفظ المحرك يمسحه.

---


## 🎨 الثيمات · ⚡ الخفة · 🩹 إصلاحات الواجهة (v3.20.0)
| السطر | الدالة | الوصف |
|---|---|---|
| 8643 | `_page_cache` | 🗜️ صفحة اللوحة: تنبني وتنضغط مرة وحدة لكل نسخة — والبصمة (ETag) تخلي المتصفح يعيد استعمال  |
| 8652 | `_overview_cached` | ⚡ لو أكثر من جهاز/تبويب يطلب الملخص بنفس الثانية ⇒ حساب واحد يخدم الكل (والأفعال تصفّره). |
| 8700 | `_gz_ok` |  |
| 8703 | `_json` |  |
| 8718 | `do_GET` |  |
| 8841 | `do_POST` |  |
| 283 | `_pv_sig` | 🔎 سعر للعرض: فوق الواحد 6 خانات (مثل قبل) · تحته 10 أرقام معنوية (العملات الرخيصة ما تصير  |
| 288 | `pack_levels` |  |
| 623 | `_dca_snapshot` | بيانات كرت DCA: المتوسط، الهدف، تقدّم الدورة، الربح اللحظي لو اشترى الآن |
| 532 | `bot_snapshot` |  |

**الواجهة (`HTML_PAGE` س35089):** `:root` متغيّرات الألوان (`--X-rgb` + المشتقة) · `html[data-theme="…"]` (س36036) · `html.lite` (س36087) ·
سكربت الثيم قبل الرسم بأول `<head>` · دوال: `uiTheme` · `applyTheme` · `setTheme` · `tvTheme`/`tvBg` · `uiLite`/`uiLiteToggle` · `pollMs`/`setPoll` · `schedPoll` · `wsCoins` (س43563) · `pcPal` (س41661) ·
الإعدادات: «🎨 المظهر» + «⚡ الخفة والأداء» داخل `openSettings` (س38676).
**قاعدة:** أي لون جديد = متغيّر (`var(--x)` أو `rgb(var(--x-rgb)/ش)`) — ما يُكتب سداسي ثابت.

---


## 📊 ربح التداول يوم بيوم · الدائري · التقرير المصوّر (v3.19.3)
| السطر | الدالة | الوصف |
|---|---|---|
| 2683 | `_RI_RE_CU` | نمط سطر اللحاق `[ربح تعويضي] … +X$ … (N)` — يقراه `_hist_day_parts` (مباشر×المعامل · بيعات N) |
| 5020 | `profit_view` | 📊 ربح التداول **بيوم ما انكسب** (مو يوم ما انحرر) — لكل بوت جرد ولكل يوم. |
| 5013 | `_pv_num` |  |
| 4997 | `_pv_cfg_txt` | ⚙️ إعدادات بوت الجرد بسطر واحد (للتقرير). |
| 5232 | `_rep_bars_svg` | 📊 أعمدة ربح التداول (مباشر تحت · معاد استثماره فوق) — SVG ثابت بلا جافاسكربت (يطبع مضبوط). |
| 5300 | `_rep_donut_svg` |  |
| 5289 | `_rep_segs` | شرائح الدائري: أكبر 5 بوتات (كل واحد بلونه الثابت) + «غيرها» رمادي — ≤ 6 شرائح. |
| 5217 | `_rep_step` |  |
| 5225 | `_rep_rtop` | مستطيل رأسه مدوّر 4px وقاعدته مربعة (نهاية البيانات بس). |
| 5279 | `_rep_arc` |  |
| 5386 | `report_html` | 🖨️ التقرير المصوّر — ملف HTML واحد مستقل: الچارتات مرسومة بداخله (بلا إنترنت) · جاهز للطبا |
| 5649 | `_hist_day_parts` | 📜 من سجل صفقات بوت واحد، لكل يوم: {n: الحصة العادية × المعامل · r: المعاد استثماره · c: ال |
| 5560 | `reinvest_tick` | 💠 أرشيف يومي **لكل بوت**: الحصة العادية · المعاد استثماره · عدد البيعات — ويعيش للأبد. |
| 16668 | `diag_bundle` | 📦 حزمة تشخيص: تقرير md + json + بيانات كل بوت — **قراءة فقط**. |
| 8718 | `do_GET` |  |

**المسارات:** `GET /api/profit?days=N` (1-365) ⇒ `profit_view` · `GET /api/report.html?days=N` ⇒ `report_html` (مرفق) — بـ`do_GET` ورا الجلسة والـPIN.
**الواجهة (`HTML_PAGE` س35089):** لوحة `#pcPanel` بصفحة التقارير · `loadProfit` (س41671) · `pcKpi` · `pcBars` · `pcTipShow/Hide` · `pcDonut` · `pcTable` · `pcTblToggle` ·
`dlFile` (س41744: تنزيل بالـfetch ويّا الجلسة والـPIN — md · zip · التقرير المصوّر) · `drawSpark` (يقبل `{d,v}`). **كل أصناف الچارت `pc-*`** (صنف `.seg` عام قديم يخرّب SVG).
**المصادر:** `Holy_Reinvest.json` → `bots[k].daily{n,r,c}` (ربح التداول بيومه) · `Holy_Ledger.json` → `[k].daily` (المحرر؛ قبل الأرشيف فقط).

---



## 📨 طلبات البوت
| السطر | الدالة | الوصف |
|---|---|---|
| 7314 | `_ri_request_write` | 📨 طلب للبوت بملف — **ما يكتب فوق طلب سابق ما انطبق بعد** (كان الأول يضيع بصمت لو ضغطت مرتي |
| 7330 | `control` |  |

## 🧪 الأدوات: `camp_restart.py` (إعادة تشغيل) · `sim_run.py --partial` (تنفيذ جزئي · حدث الإلغاء · مراقب اليتيم)

---


## ⚖️ `reinvest.py`
| السطر | الدالة | الوصف |
|---|---|---|
| 385 | `_okx_post_direct` | ✍️ طلب موقّع بنفس طريقة المحرك حرفياً (cancel_order_direct) — لتعديل حجم أمر منشور. |
| 402 | `_okx_get_direct` | ✍️ استعلام موقّع بنفس طريقة المحرك (check_order_direct) — لقراءة الرصيد الحر. |
| 417 | `_free_after_claims` | 💰 الرصيد الحر بالمنصة **ناقص اللي أوامر الذاكرة حاجزته** (هي مو مقفولة بالمنصة بس ممسوكة ب |
| 450 | `_resize_order` | ✏️ يغيّر حجم أمر الدرجة **الآن**: أمر ذاكرة ⇒ بالحالة · أمر منشور ⇒ amend-order بالمنصة. |
| 490 | `apply_injections` | 💉 حقن رأس مالك بالدرجة — **حسب جهتها**، ويدخل الأمر نفسه **الآن**: |
| 666 | `apply_withdrawals` | ➖ سحب من درجة **حسب جهتها** — والأمر يصغر **الآن** (منشور: تعديل حجمه · ذاكرة: بالحالة): |

## 🧪 الأدوات: `tools/camp.py` (أربع أسواق) · `sim_run.py` (amend · مخزون انباع · مراقب الأوامر اليتيمة)

---


## ⚖️ `reinvest.py` — ماكنة الجهتين
| السطر | الدالة | الوصف |
|---|---|---|
| 385 | `_okx_post_direct` | ✍️ طلب موقّع بنفس طريقة المحرك حرفياً (cancel_order_direct) — لتعديل حجم أمر منشور. |
| 402 | `_qs` | كمية كنص بعدد خانات وحدة المنصة بالضبط. |
| 412 | `_resize_order` | ✏️ يغيّر حجم أمر الدرجة **الآن**: أمر ذاكرة ⇒ بالحالة · أمر منشور ⇒ amend-order بالمنصة. |
| 434 | `_req_k` |  |
| 442 | `apply_injections` | 💉 حقن رأس مالك بالدرجة — **حسب جهتها**، ويدخل الأمر نفسه **الآن**: |
| 618 | `apply_withdrawals` | ➖ سحب من درجة **حسب جهتها** — والأمر يصغر **الآن** (منشور: تعديل حجمه · ذاكرة: بالحالة): |
| 1143 | `_handoff_push` | 🪙 يضيف تسليم عملة لطابور المُراكِم — اللوحة تستلمه خلال ثوانٍ بسعر شرائه الحقيقي. |
| 1338 | `release` | 💥 الزر: الدولار ربح · العملة للمُراكِم · **ولا أمر ينلغى بالمنصة**. |

## 🖥️ اللوحة: `control` (ri_withdraw يقبل cap_q/gain_q) · `riInject` · `riWithdraw(…, coinSide)`

---


## 🔓 إشعارات مصير الأوامر
| السطر | الدالة | الوصف |
|---|---|---|
| 2194 | `feed_all` | يدمج آخر الأحداث عبر كل البوتات، مرتّبة بالأحدث — لمركز الإشعارات الداخلي |
| 6658 | `ticker_loop` | ⏱️ يحدّث الأسعار كل 30 ثانية — ويوقف كلياً لو الشريط مطفي. |
| 8018 | `_fate_text` | سطر سجل ⇒ (رسالة مصير أمر معلّق، دولارها) أو (None، 0). العملة تطلع برسالة التسليم (وين را |
| 8163 | `_tg_fate_events` | 📨 بعد إيقاف إعادة الاستثمار: كل أمر معلّق يجي مصيره (للذاكرة أو تنفيذ) ⇒ رسالة تگول شنو صا |
| 8402 | `notifier_loop` |  |

## 🖐️ الواجهة: `class Tape` · `liveWS` · `livePx` · `tapeSync` · `indicSync`

---


## 🔔 الإشعارات الموحّدة
| السطر | الدالة | الوصف |
|---|---|---|
| 1869 | `accum_coin_handoff` | 🪙 يستلم العملة المحرَّرة من إعادة الاستثمار ويوزّعها مباشرة على المُراكِم — خلال ثوانٍ. |
| 2194 | `feed_all` | يدمج آخر الأحداث عبر كل البوتات، مرتّبة بالأحدث — لمركز الإشعارات الداخلي |
| 6658 | `ticker_loop` | ⏱️ يحدّث الأسعار كل 30 ثانية — ويوقف كلياً لو الشريط مطفي. |
| ✗ | `_ev_q` | رقم مختصر: بلا أصفار زايدة بالنهاية. |
| ✗ | `_ev_short` | 🔔 سطر السجل ⇒ إشعار مختصر موحّد (نفسه باللوحة وتيليغرام). None = حدث ما يستاهل إشعار. |
| ✗ | `_tg_trade_events` | 📨 تيليغرام: كل شراء · بيع · تحرير — سطر مختصر لكل حدث، ومجمّعة برسالة وحدة لكل بوت بكل دور |
| ✗ | `_ri_log_push` | 🧾 حدث تسليم (للمُراكِم أو المحفظة) — يطلع بلوحة 🔔 بنفس نص تيليغرام. |
| 8402 | `notifier_loop` |  |

## 🖐️ الواجهة: `class Tape` · `liveWS` · `livePx` · `tapeSync` · `indicSync`

---


## 🔓 `reinvest.py` (v3.15.3)
| السطر | الدالة | الوصف |
|---|---|---|
| 45 | `guard` |  |
| 76 | `book` |  |
| 86 | `is_on` |  |
| 90 | `fee_rate` |  |
| 99 | `panel_net_factor` | 📉 نسخة طبق الأصل من `net_factor` باللوحة — عمداً، حتى يلغي أحدهما الآخر. |
| 119 | `gross_up` | 🔑 يحوّل مبلغاً **صافياً** لرقم تعرضه اللوحة صحيحاً بعد ضربها بالمعامل. |
| 139 | `key_of` | مفتاح الدرجة = رقم الدرجة بالسلّم (عدد صحيح · ثابت مدى عمر البوت). |
| 148 | `level` | سعر الدرجة يُخزَّن مع الدفتر — ما يُعاد حسابه. |
| 173 | `_fetch_spec` | يجلب lotSz/minSz من نقطة OKX العامة عبر requests — بلا مفاتيح API. |
| 194 | `spec` | مواصفة العملة: الدفتر ← المحرك ← OKX. وتعبّي قاموس المحرك لو كان فارغاً. |
| 240 | `_shadow_round` | بديل round داخل نطاق المحرك — يمرّ كل شي إلا كميتنا المسلّحة (مرة وحدة). |
| 253 | `_dec_of` |  |
| 259 | `_lots` | كم وحدة كاملة داخل v — بإبسلون **نسبي**. |
| 271 | `_q` | يشيل غبار الفاصلة العائمة — بلا إعادة تقريب لأسفل (v أصلاً مضاعف تام). |
| 278 | `qstep` | 🔑 وحدة النمو. |
| 293 | `real_profit` | 💵 الربح النقدي الحقيقي — العمولة من قيمة الصفقة بالجهتين. |
| 300 | `convert` | 🐖 الحصّالة: الدولارات تتحول كمية بس لمن تتجمع وحدة كاملة — ولا سنت يضيع. |
| 345 | `_warn_step` | تحذير متكرر كل ساعة — مو مرة وحدة بالعمر. |
| 358 | `sweep` | 🧹 يمرّ على كل الدرجات ويحوّل الجاهز — بلا ما ينتظر بيعة. |
| 385 | `apply_injections` | 💉 يقرا طلب الحقن من اللوحة ويطبّقه — ثم يمسح الملف. |
| 480 | `split_pct` | ⚖️ نسبة الربح اللي ترجع لنفس أمر الشراء (0..1) — والباقي ربح عادي. |
| 496 | `split_of` | يفصل محتوى الدرجة لجيبين: رأس مالك المحقون · والربح المعاد استثماره. |
| 511 | `_take` | يشيل `amount` دولاراً من الدرجة — الحصّالة أولاً ثم النمو. |
| 549 | `apply_withdrawals` | ➖ سحب جزئي من درجة: رأس مالك للمحفظة · والربح لقانونه القديم. |
| 640 | `pot_of` | 💠 المتراكم الحالي: دولار (شراء معلّق) وعملة (ماسك عملة). |
| 671 | `grown_of` |  |
| 681 | `wrapped_sell_fill` |  |
| 698 | `_log_filter` |  |
| 797 | `wrapped_place_buy` |  |
| 849 | `_precise_call` | ينفّذ دالة وضع أمر مع تعطيل round(qty, 2) لهذا الأمر وحده — بلا تعديل المحرك. |
| 874 | `_precise_buy` |  |
| 886 | `wrapped_place_sell` | 🔓 قبل أي بيع بعد الإطفاء: لو هذا بيع درجة كان شراؤها المنشور مكبّراً ونفّذ ⇒ |
| 908 | `_place_sell_core` | يحمي دقة كمية البيع — **حتى أثناء التفكيك وبعد الإطفاء**. |
| 933 | `_selftest_precise` | يفحص الدرع فعلياً قبل الاعتماد عليه: نمرّر قيمة ونتأكد إنها وصلت كما هي. |
| 938 | `_fake` |  |
| 960 | `_reset_entry` | يرجّع أمراً واحداً لحجمه الأساسي. الحي: إلغاء ثم وضع فوراً. |
| 1001 | `_book_unwind_usd` | 💵 كل دولار تفكيك ينسجّل من هنا بس — حتى لو صار بنص بيعة وغلافها صفّر total_profit ما يضيع. |
| 1014 | `_reverse_prebooked` | ↩️ قيمة انسجّلت **دولار** مقدماً (مسح قديم) ووصلت **عملة** للمُراكِم ⇒ نرجّعها من الربح ال |
| 1028 | `_handoff_push` | 🪙 يضيف تسليم عملة لطابور المُراكِم — اللوحة تستلمه خلال ثوانٍ بسعر شرائه الحقيقي. |
| 1049 | `_level_where` | 🔎 وين الدرجة k هسه — نبدي بنفس جهتها حتى ما نخلط شراء درجة ببيع درجة ثانية. |
| 1062 | `_unwind_dollars` | 💵 النمو دولار (الشراء ما صار، أو البيع رجّع الأصل) ⇒ ربح محرر، ناقص رأس المال المحقون. |
| 1081 | `_unwind_coin` | 🪙 النمو عملة موجودة فعلاً ⇒ للمُراكِم بسعر شرائها. رأس المال المحقون منها يبقى بالمحفظة. |
| 1116 | `_unwind_step` | 🔓 كل دورة مراقبة بعد الإطفاء: يلحق الدرجات المكبّرة اللي انزاحت للذاكرة ويحرّرها. |
| 1165 | `_apply_repair` | 🧹 تصحيح «النمو اليتيم» بطلب المالك من الرقابة (ملف `reinvest_repair.json` تكتبه اللوحة). |
| 1223 | `release` | 💥 الزر: الدولار ربح · العملة للمُراكِم · **ولا أمر ينلغى بالمنصة**. |
| 1371 | `wrapped_monitor` |  |
| 1449 | `install` |  |

---


## 🧹 النمو اليتيم
| السطر | الدالة | الوصف |
|---|---|---|
| 1845 | `_ri_eligible` | (مُراكِمات مؤهلة، سبب الانتظار) — نفس العملة · مفعّل · نسبة عملة > 0 · **نفس المحفظة**. |
| 1869 | `accum_coin_handoff` | 🪙 يستلم العملة المحرَّرة من إعادة الاستثمار ويوزّعها مباشرة على المُراكِم — خلال ثوانٍ. |
| 6363 | `_ri_orphans` | 🧹 أوامر مكبّرة **يتيمة** (بلا بند تفكيك) وإعادة الاستثمار مطفية — من نسخة قديمة مسحت البنو |
| 6494 | `_gd_ri_scan` | 🔄 يتابع كل عملة ودولار بعد إطفاء إعادة الاستثمار لحد ما يوصل مكانه: |

## كل دوال اللوحة (831)
| السطر | الدالة | الوصف |
|---|---|---|
| 21 | `_pick_python` | يختار مفسّر بايثون عنده مكتبة okx فعلاً — يحل مشكلة تعدد نسخ بايثون |
| 50 | `tz_posix` | فارق بالدقائق شرق التوقيت العالمي ⇒ نص TZ (لينكس وويندوز): +180 ⇒ «HTZ-3» · +330 ⇒ «HTZ-5:30» · −570 |
| 58 | `_tz_set` |  |
| 71 | `_tz_boot` |  |
| 110 | `load_json` | ⚡ قراءة مُخزَّنة مؤقتاً: تُعاد من الذاكرة ما دام الملف لم يتغيّر (نفس mtime والحجم). |
| 138 | `_dir_sync` | 🔌 v3.21.2: يثبّت الاستبدال (os.replace) بالقرص — بدونه يبقى بذاكرة النظام لثواني، وانقطاع كهرباء خلا |
| 152 | `save_json_atomic` |  |
| 165 | `save_state_keys` | 🔐 v3.21.10 (ب٢٨): اللوحة تكتب **حقول التحكم بس** على أحدث نسخة من ملف حالة البوت. |
| 171 | `_read` |  |
| 175 | `_done` |  |
| 232 | `read_retry` |  |
| 240 | `app_cfg` |  |
| 243 | `save_app_cfg` |  |
| 253 | `dash_cfg` |  |
| 262 | `log_event` | 📝 سطر حدث للوحة — يطبع على stdout ويكتب بملف دوّار. |
| 341 | `_jr_clean` | 🔒 ولا مفتاح/كلمة سر/توكن يدخل السجل. |
| 356 | `journal_scrub_once` | 🔒 v3.22.7: مرة وحدة — يحجب مفاتيح محافظ انكتبت بسجلات v3.22.6 (إضافة محفظة كانت تسجّل api/sec كما هي |
| 393 | `_jr_prune` |  |
| 412 | `journal` | 📜 سطر بالسجلات المفصّلة: {t · c (الفئة) · lv (info/ok/warn/err) · bot · sym · m (الرسالة) · d (التفا |
| 439 | `_jr_kind` | سطر سجل بوت ⇒ (الفئة، المستوى). |
| 452 | `journal_ingest_bots` | 🤖 سطور سجلات البوتات الجديدة ⇒ السجلات (كل سطر مرة وحدة — المؤشر بملف حتى بعد إعادة التشغيل). |
| 511 | `journal_query` | 🔎 فلترة السجلات (الأحدث أولاً): الفئات · تنبيهات وأخطاء بس · بوت · نص · من/إلى يوم · أقدم من لحظة (ل |
| 574 | `bot_dirs` |  |
| 585 | `paths_of` |  |
| 594 | `is_alive` |  |
| 617 | `_eng_old` |  |
| 627 | `_pv_sig` | 🔎 سعر للعرض: فوق الواحد 6 خانات (مثل قبل) · تحته 10 أرقام معنوية (العملات الرخيصة ما تصير 0.0). |
| 632 | `pack_levels` |  |
| 645 | `_rung_key` | رقم الدرجة بالسلّم — نفس حساب المحرك (rung_n). |
| 656 | `_inj_pending` | هل بيه طلب حقن لسه ما التقطه البوت؟ |
| 664 | `_step_ri_snapshot` | 🪜💠 لقطة إعادة الاستثمار للشبكي المتدرج — نفس شكل reinvest_snapshot (البطاقة · السلّم · الأزرار) لكن  |
| 739 | `reinvest_snapshot` | 🔄 المتراكم داخل الأوامر: دولار (شراء معلّق) وعملة (ماسك عملة). |
| 874 | `okx_fee_rate` | 🧾 معدّل العمولة الفعلي لهذا الحساب وهذا الزوج — من OKX مباشرة. |
| 912 | `eng_script_of` |  |
| 918 | `_cycle_step` | 📐 v3.36.3: ربح الدورة الواحدة كنسبة من سعر الشراء — الشبكة: خطوتها · البلس: بُعد الشراء (buy_offset) |
| 932 | `net_factor` | 📉 معامل تحويل ربح المحرك لربح صافي. |
| 960 | `wallet_id` | 🔑 رقم المحفظة: البوتات اللي تستعمل نفس مفاتيح OKX تتقاسم نفس الرصيد. |
| 970 | `bot_snapshot` |  |
| 1117 | `_plus_rows_ok` | ⚡ DCA+: صفوف السلّم الحر سليمة؟ ⇒ (صفوف نظيفة، "") أو (None، السبب) — نفس قواعد المحرك (plus_rows_ok |
| 1140 | `_plus_tp_n` | ⚡ DCA+: هدف الصف n (كسر عشري) — لا ينزل تحت 0.20% مثل المحرك |
| 1148 | `_plus_locked` | أوامر هذه الدورة اللي نفّذت (لا تتحرك) |
| 1162 | `_plus_table` | ⚡ DCA+: جدول المعاينة من صفوف المالك — لكل صف: لو وصل السعر لهالأمر ورجع لخروجه (صافي بعد العمولة كا |
| 1209 | `candles_view` | 📈 v3.36.57: شموع السعر لرسم DCA+ (بيانات OKX العامة · بلا مفاتيح · ذاكرة 60 ثانية) |
| 1231 | `_dca_tp` | هدف الربح الفعلي بالمحرك: ما ينزل تحت 0.20% (حماية العمولات) |
| 1239 | `_dca_live` | 📋 v3.22.1 (ح٥/ح٦): كل مستوى بالدورة الحالية — حالته (✅ نفّذ · 🟢 بالمنصة · 📦 مخزون/🛡️ درع · ◐ جزئي)، |
| 1338 | `_pair_usd_book` | 💵 v3.36.93 («الربح يذهب إلى: الدولار»): ربح كل بيعة USDT حرّ ⇒ الدفتر الدولاري مرة واحدة بمعرّفها، ف |
| 1396 | `_pair_op` | 🔀 v3.36.92: التبديل الجاري — منذ متى · ماذا باع · كم مرة رُفض شراؤه · هل ينتظر سعراً لا يخسر (للبطاق |
| 1445 | `_dca_snapshot` | بيانات كرت DCA: المتوسط، الهدف، تقدّم الدورة، الربح اللحظي لو اشترى الآن |
| 1526 | `_safe` | 🛡️ درع: أي خلل بدوال الإضافات لا يكسر اللوحة — ترجع قيمة افتراضية |
| 1538 | `bot_meta` |  |
| 1544 | `first_seen_of` | ⏱️ أقدم ظهور حقيقي للبوت — يُثبَّت مرة ويبقى رغم تقليم ملف السجل |
| 1572 | `started_of` | ⏱️ v3.36.18 (طلب المالك): تاريخ تشغيل الكرت — ينحفظ مرة وحدة أول ما تشوفه اللوحة (لحظة النشر للجديد) |
| 1595 | `_parse_ts` |  |
| 1601 | `health_of` | 🩺 صحة الأوامر: كم رُفض مؤخراً · آخر نجاح · آخر خطأ (مُخزَّن مؤقتاً للخفة) |
| 1638 | `error_digest` | 📋 تصنيف الأخطاء: نوع الخطأ + عدده + آخر ظهور |
| 1646 | `_error_digest_inner` |  |
| 1663 | `ladder_audit` | 🪜 تدقيق السلّم: انتظام الدرجات · فجوات · تكرار · تداخل |
| 1708 | `coverage_of` | 💰 تغطية رأس المال: كم USDT وكم عملة يحتاج السلّم كاملاً |
| 1742 | `_redact` | 🔒 يحجب كل المفاتيح الحساسة قبل التصدير |
| 1757 | `export_md` | 📄 تقرير تشخيصي كامل بصيغة Markdown — بلا أي مفاتيح |
| 2206 | `acc_cfgs` | قائمة المراكمات من الإعدادات |
| 2210 | `acc_state` |  |
| 2213 | `_acc_save` |  |
| 2217 | `_acc_keys` | مفاتيح API: من أول محفظة، وإلا من أول بوت حقيقي |
| 2229 | `_live_wmap` | {مفتاح الدفتر (مجلد البوت): wid} للبوتات الحقيقية الحية (wid = بصمة المفتاح — ولا حرف منه) |
| 2241 | `_led_wid` | 👛 محفظة سطر بالدفتر: الوسم المحفوظ `w` (يبقى بعد حذف البوت) وإلا محفظة البوت الحي |
| 2249 | `day_profit_w` | 💰 ربح بوتات محفظة وحدة ليوم — نفس `day_profit` بس مقصور على المحفظة (المُراكِم ياخذ نسبته من هذا) |
| 2263 | `acc_wallets` | 👛 المحافظ اللي ينفتح عليها مُراكِم: كل مفتاح OKX حقيقي (المحافظ المحفوظة + مفاتيح البوتات) — |
| 2289 | `acc_wid` | 👛 محفظة المُراكِم (`wid` بإعداداته) — مُراكِم قديم بلا محفظة ⇒ محفظة الشراء القديمة (أول محفظة/أول ب |
| 2301 | `_acc_ex` | 🔌 v3.36.83: منصة المُراكِم = منصة محفظته |
| 2313 | `acc_wids` |  |
| 2317 | `_acc_keys_for` | 🔑 مفاتيح محفظة المُراكِم نفسها — ولا مرة مفاتيح محفظة ثانية (لو محفظته انحذفت ⇒ بلا مفاتيح، ما يشتري |
| 2327 | `_acc_migrate` | 👛 مُراكِم قديم (قبل v3.22.9) بلا محفظة ⇒ نثبّته على المحفظة اللي كان يشتري بيها فعلاً — مرة وحدة، بل |
| 2353 | `_acc_price` | السعر: ذاكرة اللوحة ← OKX (عدة مضيفات) ← حالة بوت يتداول نفس العملة |
| 2390 | `day_profit` | 💰 مجموع ربح كل بوتات الجرد ليوم محدد (بالدولار) — من السجل |
| 2401 | `_acc_spec` | 📏 مواصفة العملة (حد أدنى · وحدة الكمية) — لازمة حتى لا يُرفض البيع · 🔌 v3.36.83: منصة غير OKX ⇒ مواص |
| 2420 | `_acc_fmt_qty` | يقرّب الكمية لأسفل لوحدة العملة (على منصتها) |
| 2429 | `_okx_num` | 🔢 v3.26.2: الرقم مثل ما تقراه OKX — خانات عادية على خطوة العملة (مو «3e-05» ولا 2.2415850000000002 — |
| 2444 | `_acc_fill` | 📐 يستخرج التنفيذ الحقيقي من رد OKX — بعد خصم الرسوم. |
| 2471 | `acc_sell_preview` | 💰 كم الربح لو بعت الآن؟ (قبل التنفيذ) |
| 2493 | `acc_sell_now` | 💰 بيع سوقي للعملة المجمّعة — مع تأكيد التنفيذ من المنصة |
| 2541 | `_acc_apply_sell` | يسجّل بيعاً مؤكّداً: يخصم الكمية والتكلفة، ويصفّر المعدل لو بيع الكل |
| 2574 | `acc_settle_sell` | 🛡️ تسوية أمر بيع ضاع رده |
| 2600 | `acc_buy_now` | 🛒 ينفّذ شراءً سوقياً بمبلغ USDT — يرجع (نجح، رسالة) |
| 2673 | `_okx_no_order` | 🔑 v3.22.7: رد استعلام الأمر — True لو صالح للحكم: الأمر موجود (code 0 + بيانات) أو OKX يقول صراحةً « |
| 2687 | `_acc_settle` | 🛡️ يسوّي أمراً سابقاً ضاع رده — يرجع True لو ما زال معلّقاً (فامنع شراءً جديداً) |
| 2735 | `acc_in_window` | هل نحن داخل نافذة الشراء التلقائي؟ |
| 2743 | `_acc_move_to_reserve` | 📦 ينقل «قيد الشراء» كاملاً للمتراكم فوراً — مهما كان المبلغ |
| 2762 | `accum_tick` | ⏰ يوزّع ربح الأيام المنتهية، ويشتري فقط إذا سُمح (داخل النافذة). |
| 2918 | `_ri_handoffs_of` | 🪙 كل تسليمات بوت: الطابور الجديد + الخانة القديمة — بلا تكرار بالمعرّف. |
| 2929 | `_ri_pending_handoffs` | 🪙 تسليمات عملة **فعلاً ما وصلت**: مو مسجّلة بدفتر المُراكِم (`_ri_seen`) — ومضى عليها ≥ grace ثانية. |
| 2938 | `_dca_handoffs_of` | 🪙 v3.22.1 (ح٧): ربح DCA البيعي (عملة صافية بعد العمولة) لكل دورة = «ربح محرَّر عملة» ⇒ نفس طريق عملة |
| 3002 | `_kinds` | 📐 أنواع البوتات من الجدول: حسب عملة الربح · العائلة (وحدة أو أكثر) · دفتر بطريقها |
| 3009 | `kind_route` | 📐 طريق ربح النوع بكلام — من الجدول نفسه (نفس اللي تمشي عليه الدفاتر) |
| 3030 | `kinds_audit` | 📐 الرقابة: الجدول كامل؟ طريق كل نوع يوافق عملته؟ الكود يقرا نفس الجدول؟ ⇒ [(العنوان, صح؟, التفاصيل)] |
| 3106 | `_rec_held` | 💠 الربح المعاد استثماره اللي لسه داخل البوت: الحصّالة + حصته بالأوامر المفتوحة (الشرائي دولار · البي |
| 3114 | `_rec_rs` | 💠 لقطة إعادة استثمار الدوري (نفس شكل `_ri_state_of`): usd=True ⇒ الشرائي بس (الرقم دولار) |
| 3128 | `_rec_handoffs_of` | 🪙 العملة المحرَّرة من الدوري ⇒ نفس طريق عملة DCA البيعي (للمُراكِم بنسبة العملة إذا مفتوح على نفس ال |
| 3155 | `_rec_coin_events` | 🪙 أحداث دفتر العملات (مراقبة): كل صفقة بيعي بجزئها المحرر (الخسارة تنقص — مثل DCA البيعي) + عملة كل  |
| 3168 | `_rec_ledger_book` | 💵 الدفتر اليومي للدوري — كل حدث مرة وحدة بمعرّفه وبيومه الحقيقي (حتى لو اللوحة كانت طافية وقته): |
| 3235 | `_rec_range` | 📏 نطاق الأوامر الدورية (أدنى، أعلى): من الكرت (الحالة) وإلا من الإنشاء · صفر = بلا حد — نفس المحرك |
| 3249 | `_rec_snapshot` | 🔁 بيانات كرت الدوري: كل أمر مفتوح بحسبته (الهدف · لو طلع هسه) أو المعدل · المستثمر وحد الأمان · 💠 دا |
| 3352 | `_rec_control` | 🔁 أزرار الدوري — اللوحة تكتب **حقل طلب بس** بملف الحالة والمحرك ينفّذ (ولا أمر يطلع من اللوحة نفسها) |
| 3361 | `put` |  |
| 3457 | `_rec_msg` | 📨 نص تيليغرام لحدث واحد — قصير وواضح (والتطبيق ياخذ منه «ربح الصفقة») |
| 3523 | `_rec_notify` | 📨 إشعار الدوري من أحداث حالته: كل حدث مرة وحدة (المؤشر محفوظ بملف) · أول مرة يشوف البوت ⇒ آخر 10 دقا |
| 3578 | `_is_va` |  |
| 3582 | `_va_p` | إعداد البوت كما يقرؤه المحرك: من الكرت («set_*» بالحالة) وإلا من الإنشاء |
| 3596 | `_va_gd` | 🛡️ v3.36.5: (الحماية تعمل؟ مسافة إعادة الشراء ككسر) — نفس المحرك: بالنسبة = نسبة النزول · بالوقت = ن |
| 3605 | `_va_hg` | ♾️×💹 v3.36.6: إعدادات التعاوني (الحماية + الشبكة فوق سعر التشغيل) — (درجة %، دولار الأمر، إعادة الاس |
| 3615 | `_va_hg_nf` | 📉 معامل ربح الشبكة الصافي (نفس `net_factor` لبوت الإنفنتي) — g ككسر |
| 3625 | `_va_hg_grid` | أوامر الشبكة الحية وذاكرتها من ملف حالتها بمجلدها (قراءة فقط) — للكرت |
| 3634 | `_va_p0` | سعر البداية كما يقرؤه المحرك: المحفوظ · وإلا سعر أول خطوة بسجلها · وإلا السعر الآن (بوت جديد أو قديم |
| 3654 | `_va_pos` | (العملة التي يحملها البوت، كلفتها بالدولار) |
| 3665 | `_va_next_tgt` | هدف الخطوة القادمة — نفس معادلة المحرك |
| 3672 | `_va_cfg_txt` | ⚙️ إعدادات بوت مسار القيمة بسطر واحد (للتقرير والكرت) |
| 3693 | `_va_gd_txt` |  |
| 3704 | `_va_pm` | 📉📈 v3.35.0: البوت يخطو بالنسبة (نزول X% / صعود Y% عن آخر خطوة) بدل الوقت |
| 3709 | `_va_next_line` | سطر «الخطوة القادمة» للرسائل: موعد (بالوقت) أو سعرا المستويين القادمين (بالنسبة) |
| 3726 | `_va_sim_step` | خطوة واحدة بنفس قواعد المحرك بالضبط ⇒ (الفعل، دولار الأمر، عملة الأمر، الكمية بعده، الكلفة بعده، ربح |
| 3762 | `va_plan` | 📋 v3.35.0: جدول مسار القيمة — نفس خطوات المحرك بالضبط على مسار أسعار محدد: |
| 3962 | `_va_plan_hg` | 📋 ♾️×💹 التعاوني: تحت سعر التشغيل جدول المسار نفسه بالحرف (المحرك هناك مسار عادي) · فوقه سلّم الشبكة  |
| 3997 | `_va_snapshot` | 💹 بيانات كرت مسار القيمة: الهدف القادم مقابل قيمة العملة الآن · ماذا سيفعل · الكلفة والميزانية · الم |
| 4144 | `_va_del_all` | 🗑 v3.35.2: «بع العملات ثم احذف» المعلّقة {مجلد البوت: {ts, bot_id, sym}} — بملف اللوحة (المحرك لا يك |
| 4153 | `_va_del_set` |  |
| 4166 | `_va_del_of` | الطلب المعلّق لهذا البوت بالذات (نفس المجلد **ونفس المعرّف** — بوت جديد بنفس اسم المجلد لا يُحذف بال |
| 4176 | `_va_del_abort` | البيع لم يكتمل ⇒ لا حذف: الطلب يُلغى (ولا يبقى «بيع الكل» معلّقاً يتنفّذ لاحقاً بالغلط) · إشعار واضح |
| 4188 | `_va_del_do` |  |
| 4198 | `_va_del_tick` | 🗑 من حلقة الإشعارات (كل بضع ثوانٍ): بعد ما يحسم المحرك «بيع الكل» يُحذف البوت — أو يُلغى الحذف لو بق |
| 4219 | `_va_control` | 💹 أزرار مسار القيمة — اللوحة تكتب حقل طلب فقط بملف الحالة والمحرك ينفّذ |
| 4383 | `_va_msg` | 📨 نص تيليغرام لحدث واحد من مسار القيمة — بالفصحى (والتطبيق يأخذ منه «ربح الصفقة») |
| 4483 | `deploy_va` | 💹 v3.34.0: ينشئ بوت «مسار القيمة». الإعدادات كلها تتغيّر لاحقاً من الكرت (⚙️) — إلا العملة والمحفظة  |
| 4593 | `va_w0_api` | 👛 v3.36.11 — قبل التشغيل بـ«أول طلب من المحفظة»: كم عملة حرة بمحفظتك (رصيد OKX الحر − ما تحتاجه بوتا |
| 4649 | `va_plan_api` | 📋 v3.35.0: جدول ما قبل التشغيل — نفس قراءة إعدادات النشر (بلا مفاتيح ولا كتابة) ⇒ va_plan عند السعر  |
| 4736 | `_bt_path` | مسار عشوائي واقعي من N+1 نقطة ينتهي عند سعر بدايته بالضبط: مشي عشوائي للوغاريتم السعر بتقلّب يتنقّل  |
| 5096 | `_bt_fakes` | الوحدات التي يأخذها المحرك بدل الحقيقية — داخل المحرك فقط |
| 5290 | `_bt_exec` | يشغّل مصدر المحرك كبرنامج رئيسي في مجلده — مثل التشغيل الحقيقي تماماً — مع العالم المزيّف · |
| 5379 | `_bt_run` | محرك واحد على مسار واحد ⇒ الصفقات · المحفظة على طول المسار · ربح دفتر المحرك نفسه · النتيجة (بداية = |
| 5473 | `_bt_trade` | 💰 ربح البيع والشراء للصفقات المكتملة — صافي العمولة المدفوعة فعلاً — و📦 المفتوح عند النهاية بسعر الب |
| 5582 | `_bt_summary` | أرقام المسار الواحد — كلها من المنصة التجريبية (المحفظة) ودفتر المحرك نفسه |
| 5768 | `bt_prep` | 🧪 ما تحتاجه النافذة قبل البدء: السعر الحالي · قواعد العملة · محفظة مقترحة · تقلّب العملة |
| 5829 | `bt_start` | ▶️ يبدأ الاختبار: عمليات منفصلة بأولوية منخفضة · اختبار واحد في المرة · لا مفاتيح في ملف المهمة |
| 5894 | `_bt_hist` | 📈 شموع OKX الحقيقية المسكّرة بين t0 و t1 (الأقدم أول) — من التخزين المحلي أولاً، والناقص صفحة صفحة ل |
| 5931 | `_bt_ohlc` | 🕯️ كل شمعة ⇒ 4 نقاط: الفتح ← الأدنى ← الأعلى ← الإغلاق (الصاعدة) أو الفتح ← الأعلى ← الأدنى ← الإغلا |
| 5939 | `_bt_spawn` |  |
| 5949 | `_bt_real_prep` | 📈 بالخلفية: لكل مسار فترته من الماضي (1 = الأخيرة · 2 = التي قبلها …) ⇒ px_n.json ⇒ ثم العمّال |
| 6016 | `bt_status` |  |
| 6075 | `bt_path` |  |
| 6090 | `bt_stop` |  |
| 6110 | `_bt_dry_cfg` | الإعدادات كما يكتبها النشر الحقيقي بالحرف: دالة النشر نفسها على جذر مؤقت — بلا مفاتيح ولا تشغيل ولا  |
| 6150 | `_bt_child` | عامل الاختبار: بلا شبكة · أولوية منخفضة · يكتب كل مسار حين ينتهي (s_n ملخص · p_n تفاصيل) |
| 6248 | `_rec_audit` | 🧮 تدقيق الدوري (قراءة فقط): هوية إعادة الاستثمار (كل اللي انعاد استثماره = بالحصّالة + بالأوامر + ان |
| 6288 | `_loss_load` |  |
| 6293 | `_loss_split` | 🔁 خروج «كل أمر على حدا» شمل أكثر من أمر (بيع يدوي للكل/لأوامر مختارة): نتيجة كل أمر لحاله من نفس الت |
| 6327 | `_loss_fmt` |  |
| 6333 | `loss_tick` | 📉 v3.25.4: يقرا الخسائر الجديدة من سجلات البوتات والمُراكِمات (قراءة بس — ولا شي يتحرك ولا يتغيّر بب |
| 6485 | `loss_view` | 📉 صفحة الخسائر: لكل محفظة مجموعها (دولار + كل عملة + ما يقابلها بالدولار وقتها) ومنين جت · والقائمة  |
| 6529 | `_ri_eligible` | (مُراكِمات مؤهلة، سبب الانتظار) — نفس العملة · مفعّل · نسبة عملة > 0 · **نفس المحفظة**. |
| 6552 | `accum_coin_handoff` | 🪙 يستلم العملة المحرَّرة من إعادة الاستثمار ويوزّعها مباشرة على المُراكِم — خلال ثوانٍ. |
| 6654 | `handoff_loop` | 🪙 يلحق تسليمات العملة خلال ثوانٍ من الإطفاء أو التفكيك — بدل انتظار جولة نص الليل. |
| 6669 | `_acc_last_run` |  |
| 6672 | `_acc_mark_run` |  |
| 6678 | `_acc_has_pending` | هل في رصيد متراكم ينتظر شراءً؟ |
| 6690 | `accum_loop` | ⏰ الجولة الرئيسية: مرة واحدة بعد منتصف الليل (نهاية اليوم). |
| 6713 | `acc_withdraw` | 📤 يحوّل مبلغاً من الرصيد المتراكم للصندوق النهائي — يصير دولار حر بحسابك، لا يُشترى به. |
| 6748 | `acc_coin_out` | 📤 v3.23.1: جزء من مخزون المُراكِم (أو كله) ⇒ 🪙 الصندوق النهائي كعملة — ما تنباع ولا تتحرك بالمنصة. |
| 6799 | `_acc_locked` |  |
| 6800 | `_w` |  |
| 6820 | `acc_alloc_summary` | 📊 محاسبة أرباح أمس — 👛 لكل محفظة لحالها (v3.22.9): ربح بوتاتها · وُزّع لمُراكِماتها · غير مخصّص (يمن |
| 6868 | `acc_log` | 📜 v3.26.3: سجل المُراكِم — من سجلاته المحفوظة بحالته (نصيب كل يوم · شراء · عملة استلمها · بيع · نقل  |
| 6938 | `acc_snapshot` | 📇 بيانات بطاقات المُراكِم للوحة |
| 6995 | `global_daily` |  |
| 7009 | `_bot_trade_all` | 📈 v3.36.33: ربح التداول لكل بوت بكل أيامه (عادي + 💠 — نفس `trade_period` للويدجت والتقارير والأرشيف) |
| 7033 | `_rate_fix` | 📈 v3.36.33 (المالك 13-11): معدل الربح لكل بطاقة من تداولها هي ÷ أيام تشغيلها — بدل عدّاد الربح (يبقى |
| 7058 | `overview` |  |
| 7141 | `eng_msa` | 🗣️ سطر محرك ⇒ فصحى للعرض فقط (لا يغيّر الملف ولا ما يقرؤه) |
| 7151 | `history_view` | 📜 سجل البوت للعرض: نفس `history_of` بأسطر فصحى |
| 7156 | `history_of` |  |
| 7173 | `_feed_number` | 🔔 v3.36.85: رقم أول ظهور لكل سطر بين **كل** المرشّحين (قبل قصّ الستين وقبل الإخفاء) — حذف بوت يُخرج  |
| 7202 | `feed_all` | يدمج آخر الأحداث عبر كل البوتات، مرتّبة بالأحدث — لمركز الإشعارات الداخلي · |
| 7229 | `_add` |  |
| 7258 | `series_of` |  |
| 7272 | `write_cfg_keys` |  |
| 7280 | `_tail_reason` | يستخرج سبب موت البوت من ذيل سجله (آخر سطر خطأ مفهوم) |
| 7305 | `_pip` | 🧰 تشغيل pip — أوبنتو 24.04 يرفض التنصيب بلا --break-system-packages (PEP 668). |
| 7322 | `libs_status` | 📋 حالة كل مكتبة: منصّبة؟ بأي نسخة؟ تستورد فعلاً؟ |
| 7347 | `libs_action` | 🔧 install = الناقص فقط · repair = إعادة تنصيب بنفس النسخة · upgrade = الأحدث. |
| 7383 | `PKGS_NAMES` |  |
| 7386 | `_drop_reinvest` | 📄 ينزّل reinvest.py بمجلد البوت جاهزاً — **مطفي** حتى يشغّله الزبون. |
| 7885 | `demo_runner_src` | 🧪 مصدر holy_demo.py: منصة الصندوق المغلق نفسها (_BtEx · _bt_route · _bt_fakes — نفس المصدر، مو نسخة) |
| 7981 | `tz_label` |  |
| 7992 | `_tz_old_runners` | البوتات التي تعمل الآن بمشغّل أقدم من v3.36.85 (لا يتبع تغيير التوقيت وهو يعمل) — تتبعه بعد إعادة تش |
| 8008 | `tz_view` |  |
| 8018 | `tz_do` | 🕐 حفظ توقيت البرنامج — «min» فارق بالدقائق من القائمة · null = توقيت الجهاز |
| 8051 | `_one_write` | 🔒 v3.36.62: مشغّل «نسخة وحدة» بمجلد البوت (يُكتب من جديد بكل إقلاع) |
| 8065 | `_one_held` | 🔒 v3.36.62: نسخة من المحرك تمسك قفل المجلد الآن؟ (نطلّ على القفل بلحظة ونتركه — يشتغل على ويندوز ولي |
| 8099 | `_one_pid` |  |
| 8130 | `deploy_demo` | 🧪 v3.36.46: بوت ديمو بالمحرك الحقيقي نفسه — الإعداد = إعداد النشر الحقيقي بالحرف (دالة النشر نفسها ب |
| 8191 | `_demo_bal` | 🧪 أرصدة بطاقة الديمو وأوامرها المفتوحة — من محفظته الوهمية (نفس حقول BAL) |
| 8214 | `_demo_cfg_child` | عملية منفصلة بلا شبكة: إعداد النشر الحقيقي بالحرف (دالة النشر نفسها على جذر مؤقت) |
| 8226 | `launch` | 🔒 v3.36.62: إطلاق واحد بنفس اللحظة لكل مجلد · بوت تشغّله هذي اللوحة ما ينطلق مرة ثانية · كل بوت عبر  |
| 8237 | `_launch_do` |  |
| 8334 | `stop_bot` |  |
| 8358 | `bot_pids` | 🔎 عمليات المحرك لهذا المجلد — المطابقة بـ/proc/<pid>/cwd مو بسطر الأمر. |
| 8395 | `_is_eng_cmd` | سطر أمر عملية = محرك بوت؟ (المطابقة دائماً مقصورة على مجلدات البوتات — cwd أو مسار الجذر) |
| 8401 | `kill_bot_pids` | 🛑 إنهاء لطيف ثم قسري — ويرجّع عدد اللي ماتوا. |
| 8428 | `kill_external` |  |
| 8454 | `_dca_tg_get` |  |
| 8462 | `_dca_tg_set` |  |
| 8476 | `_dca_finish_scan` | 🏁 v3.22.1 (ح٤): بوت DCA خلّص «آخر دورة» (phase=finished) ⇒ توقفه اللوحة وتطفّي الحارس (ما يرجّعه) وت |
| 8509 | `_wd_boot_pass` | 🤖 عند الإقلاع: شغّل كل بوت معلَّم auto_restart (إقلاع مع ويندوز = اللوحة تقلع والبوتات وراها) · |
| 8539 | `watchdog_loop` |  |
| 8575 | `startup_bat` |  |
| 8582 | `boot_enabled` |  |
| 8586 | `boot_toggle` |  |
| 8609 | `_hist_window` | 📒 v3.22.6: أوزان الربح لكل يوم من سجل صفقات البوت بين لحظتين (t0, t1] — بيع عادي · لحاق · تحرير إعاد |
| 8635 | `_book_split` | يقيّد المبلغ بالدفتر اليومي: على أيامه حسب الأوزان (المجموع بالضبط = المبلغ) — أو كله اليوم لو ماكو  |
| 8649 | `ledger_tick` |  |
| 8763 | `_ri_stat` | لقطة رقمية لإعادة الاستثمار ببوت واحد — كلها بالدولار عند سعر الدرجة. |
| 8793 | `daily_earn_map` | 📅 ربح كل يوم من **سجل صفقات المحرك** — المصدر الحي. |
| 8837 | `position_of` | 💼 المركز الكامل لبوت واحد — **كل سنت محسوب من الحالة**. |
| 8938 | `_gd_empty` |  |
| 8943 | `_gd_migrate` | 🔧 ترحيل ملف v3.9 (مفتاحه رمز الزوج) إلى v2 (مفتاحه المحفظة + العملة). |
| 8990 | `_gd_load` | 📂 يقرا ملف الرقابة. ملف تالف ⇒ نسخة احتياطية قبل أي كتابة (ولا تسوية تنمحي). |
| 9012 | `_gd_save` |  |
| 9024 | `_gd_wid` | 🔑 معرّف محفظة ثابت عبر الإقلاعات — بصمة من المفتاح، ولا حرف منه يُخزَّن. |
| 9030 | `_gd_wallet` |  |
| 9041 | `_gd_coin` |  |
| 9050 | `_gd_hist` | 📜 سطر بسجل التسويات — منو ومتى وليش وبكم. |
| 9078 | `_gd_book_hist` | 🧾 قيد تلقائي **واحد لكل يوم** (مو لكل فحص): مطابقة الدفتر بتنفيذات المنصة. |
| 9101 | `_gd_event` | 🗒️ حدث بخط الزمن — نفس المفتاح وهو مفتوح ⇒ يتحدّث بدل ما يتكرر. |
| 9127 | `_gd_resolve` | ✅ حدث مفتوح زالت أسبابه ⇒ «انحلّ» (يبقى بالسجل). |
| 9140 | `_gd_md` | نص آمن لـMarkdown تيليغرام — الرموز الخاصة تكسر الرسالة فتضيع. |
| 9145 | `_gd_bot_ids` | 🆔 بادئات clOrdId المحتملة للبوت — نفس معادلة المحرك بالضبط (بلا لمسه). |
| 9176 | `_gd_hist_scan` | 📜 من سجل صفقات البوت: آخر تنفيذ (وقته وسعره) · آخر دورة · رفض حديث. |
| 9225 | `_gd_rungs` | 🪜 كل أسعار الدرجات الموجودة بحالة البوت (حي + ذاكرة + مخزن) لكل جهة. DCA الشرائي: درجاته أوامر شراء  |
| 9249 | `_gd_wallets` | 👛 المحافظ المراقَبة: كل محفظة عليها بوت حقيقي، ومحفظة المُراكِم (أول محفظة بالإعدادات). |
| 9280 | `_gd_wlabel` | 🏷️ اسم المحفظة للعرض — رقمها بالواجهة + اسمها + عملات بوتاتها (بلا أي مفتاح). |
| 9307 | `_gd_errtxt` |  |
| 9319 | `_gd_pages` | 📄 صفحات OKX (100 لكل صفحة). يرجع (البنود، مكتملة؟) — و(None, False) لو فشلت الأولى. |
| 9348 | `_gd_free_claims` | 🤝 v3.25.5: اللي يحتاجه البوت **حر** بالمحفظة (مو داخل أمر بالمنصة) — {عملة: كمية}: |
| 9412 | `coin_users` | ⚠️ v3.25.5: قبل الإنشاء — مين يستعمل نفس العملة بنفس المحفظة (بوتات + مُراكِمات) وشكد ماسك حر. قراءة |
| 9446 | `_gd_gather` | 📡 لقطة محفظة: حالات البوتات ثم أدلة المنصة ثم الرصيد ثم الأوامر المفتوحة. |
| 9804 | `_gd_side_ar` |  |
| 9808 | `_gd_apply` | 🧮 يدمج لقطة محفظة بملف الرقابة — منطق خالص بلا شبكة (يُختبر لوحده). |
| 10186 | `_gd_is_open` |  |
| 10191 | `_gd_alerts` | 🚨 التنبيهات المفتوحة (شارة القائمة): فروق عملات مؤكدة + أحداث حمراء/برتقالية. |
| 10211 | `_gd_outbox` | 📨 الرسائل المستحقة — كل حالة مرة وحدة (محفوظة بالملف، ما تنعاد بإعادة التشغيل). |
| 10277 | `_gd_qa_f` | رقم آمن: فاضي ⇒ 0 · مو رقم ⇒ nan (حتى ينكشف كسجل تالف بدل ما ينبلع). |
| 10287 | `_gd_qa_bot` | 🧮 لقطة كميات بوت شبكة من ملف حالته — منطق خالص (يُختبر لوحده · بلا شبكة). |
| 10389 | `_gd_qa_event` | 🗒️ حدث تدقيق: مرة لكل حالة — «علمت» عليه يسكّته لحد ما يتغيّر الرقم جوهرياً (>25%). |
| 10408 | `_gd_qa_keep` | أثناء التأجيل (فحص ما يقارن) الحدث المفتوح يبقى مثل ما هو — ما ينحل بلا دليل. |
| 10414 | `_gd_qty_audit` | 🧮 تدقيق الكميات الدوري — منطق خالص على لقطات جولة الرقابة (بلا شبكة · بلا كتابة بملفات البوتات). |
| 10776 | `_gd_qa_sample` | 👀 يلمح أوامر البيع الحيّة لكل بوت شبكة (مشترى/مخزون) — قراءة ملف الحالة فقط، بلا شبكة ولا كتابة. |
| 10807 | `qa_sample_loop` | 👀 حلقة اللمح — خفيفة (ملفات محلية)، وأي خطأ ما يوقفها. |
| 10818 | `guard_qa_lines` | 📄 قسم «تدقيق الكميات» بالتقرير التشخيصي. |
| 10914 | `_cw_low` | ① رسالة واحدة للمحفظة حين لا يكفي الدولار الحر **غير المحجوز** أمر الشراء — ⏳ v3.36.58: دولار DCA ال |
| 10980 | `_tp_rej_line` | سطر شراء رفضته المنصة لنفاد الدولار؟ (🪜 «⚠️ [رفض أمر شراء] …: Order failed. Insufficient USDT» · ♾️  |
| 10990 | `_tp_rej_usd` |  |
| 10999 | `_tp_rej` | ⏳ v3.36.61: المنصة نفسها رفضت أمر شراء لهذا البوت لأن الدولار لا يكفي — بعد `since` (غلقه أو فتحه ال |
| 11025 | `_tp_kind` |  |
| 11029 | `_tp_stored` | ⏳ المحفوظ خلف الأرضية [(سعر، كمية)] من الأعلى — ♾️ ➕ 🎚️ مخزن الإيقاف · 🪜 الخانات اللي قطعها السعر +  |
| 11043 | `_tp_split` | ⏳ v3.36.74 (المالك: «العدد يلحق السعر»): المحفوظ قسمان — الفايتة فوق السعر الآن (تُشترى بأمر واحد بس |
| 11050 | `_tp_cover` | كم مستوى من البداية يغطيه الدولار (سعر الشراء ≤ السعر × 1.005 ولا فوق المستوى · هامش 0.2%) — المستوي |
| 11068 | `_tp_gap_top` | ⏳ مكان الغلق = بداية الفجوة (كأنه مغلق من قبل): فوق أعلى مستوى شراء يريده البوت ولا أمر حي له — المح |
| 11145 | `_tp_live_under` | دولار أوامر الشراء الحية تحت الحد (تنسحب للمخزن ⇒ دولارها يتحرر — ملك مخزن هذا البوت) |
| 11169 | `_tp_close` | ⏳ يغلق المؤقت من بداية الفجوة — الأرضية بالمحرك = الأعلى من (أرضيتك · المؤقت) · حقول التحكم فقط |
| 11196 | `_tp_sync` | 🚰 الأرضية بالمحرك = الأعلى من الحنفيتين — تغيّرت من مكان ثاني ⇒ فوق المؤقت = حنفيتك · تحته = المؤقت  |
| 11212 | `_tp_rec` |  |
| 11220 | `_tp_own_floor` | 🚰 أرضيتك أنت (حنفيتك) — للكرت وأزراره · بلا مؤقت = أرضية المحرك |
| 11226 | `_tp_temp_floor` |  |
| 11231 | `_tp_silent` | 📦 أسطر عبور الدرجات تسكت للبوت اللي يحبسه المؤقت وحده (ما ينادي) |
| 11237 | `_tp_budget` | الدولار الحر غير المحجوز لهذا البوت = المتاح − المحجوز لـ DCA البيعي − ما حرّرته أوامر البوتات المغل |
| 11252 | `_tp_owner` | 🚰 حنفيتان على أنبوب واحد: إيقافك (⏸) والمؤقت (⏳) — الشراء يمشي بس لما الثنتان مفتوحتان · ولا وحدة تف |
| 11294 | `_tp_open` | 🔓 يفتح المؤقت لبوت واحد بقرار المالك: يشتري من البداية ما يغطيه الدولار غير المحجوز (+ دولار مخزنه ه |
| 11347 | `_cash_watch` | ⏳ v3.36.58 — وقف الشراء المؤقت لبوتات الشبكة (♾️ ➕ 🎚️ 🪜): الدولار الحر غير المحجوز لا يكفي أمر البوت |
| 11471 | `_cw_release_all` | ⏳ v3.36.58: وقف الشراء المؤقت يُفتح بقرار المالك فقط — إيقاف الرقابة أو إطفاء المفتاح لا يفتح شيئاً  |
| 11476 | `_cw_card` | ③ شارة الكرت: ⏳ بالمؤقت {tp, temp, own, n (المحفوظ), k (يغطيه الدولار)} · أو ينتظر دولاراً بلا غلق { |
| 11493 | `guard_scan` | 🛡️ فحص كامل لكل المحافظ. الشبكة خارج قفل الملف، والدمج تحت القفل. |
| 11606 | `link_audit` | 🔗 v3.26.4: يكشف أي رقم ما انربط — لكل بوت حي ومحذوف · لكل نوع · اليوم + الدفاتر كلها (قراءة بس · ولا |
| 11844 | `_gd_link_scan` | 🛡️🔗 كل جولة رقابة: الترابط ⇒ g["link"] (للنافذة) · كل ❌ ⇒ حدث مفتوح (تيليغرام مرة) · ينحلّ لحاله لما |
| 11862 | `link_now` | 🔄 «افحص الترابط هسه» من نافذة الرقابة |
| 11873 | `guard_alerts` | 🚨 للشارة بالقائمة — نفس المفتاح القديم `guard` باللقطة المجمّعة. |
| 11880 | `guard_view` | 🖥️ كل ما تحتاجه نافذة الرقابة — بلا أي مفتاح أو سر. |
| 11939 | `guard_ack` | ✅ قرار المستخدم على تنبيه — كله يُسجَّل بمنو ومتى وليش. |
| 12021 | `guard_cfg` | ⚙️ مفاتيح الرقابة: التصحيح التلقائي · الإيقاف المؤقت · 💵 إيقاف الشراء تلقائياً حين ينفد الدولار (v3. |
| 12051 | `guard_selfcheck` | 🩺 ثوابت الرقابة: التسوية = مجموع سجلها · ولا خانة مستحيلة. |
| 12076 | `guard_report_lines` | 📄 قسم الرقابة بالتقرير التشخيصي. |
| 12122 | `app_dev_watch` | 📱 v3.25.2: موبايل مربوط سكت أكثر من 30 دقيقة ⇒ سطر بالسجلات (مرة) · رجع ⇒ سطر «رجع اتصل». الإشعارات  |
| 12149 | `guard_loop` | 🛡️ يفحص كل 10 دقائق. أول فحص بعد دقيقة (حتى تحمّل الأسعار والأرصدة). |
| 12164 | `selfcheck` | 🩺 فحص ذاتي — يمسك أي تناقض بالأرقام قبل ما يكلّفك فلوس. |
| 12223 | `reconcile` | 🧾 مطابقة شاملة — كل دولار وكل عملة، بكل الحالات. |
| 12315 | `_pv_cfg_txt` | ⚙️ إعدادات بوت الجرد بسطر واحد (للتقرير). |
| 12353 | `_pv_num` |  |
| 12363 | `_ri_keyset` | 📒 v3.22.6: البوتات اللي بيها إعادة استثمار (أرشيفها بيه 💠 · أو حالتها مستعملة · أو المحذوف كان عنده  |
| 12380 | `_pv_per_rows` | 📚 v3.22.3: محرّك الأيام الوحيد — لكل بوت ولكل يوم (مباشر n · معاد r · بيعات c · الدفتر lv · المصدر). |
| 12440 | `_arc_live` | 💠 الأرشيف لكل بوت + آخر البيعات من سجل صفقات البوتات الحية (دمج بالأكبر — نفس قاعدة `reinvest_tick`  |
| 12460 | `profit_view` | 📊 ربح التداول **بيوم ما انكسب** (مو يوم ما انحرر) — لكل بوت جرد ولكل يوم. |
| 12524 | `_sym` |  |
| 12597 | `_bkey` |  |
| 12668 | `_rep_step` |  |
| 12676 | `_rep_rtop` | مستطيل رأسه مدوّر 4px وقاعدته مربعة (نهاية البيانات بس). |
| 12683 | `_rep_bars_svg` | 📊 أعمدة ربح التداول (مباشر تحت · معاد استثماره فوق) — SVG ثابت بلا جافاسكربت (يطبع مضبوط). |
| 12730 | `_rep_arc` |  |
| 12740 | `_rep_segs` | شرائح الدائري: أكبر 5 بوتات (كل واحد بلونه الثابت) + «غيرها» رمادي — ≤ 6 شرائح. |
| 12751 | `_rep_donut_svg` |  |
| 12863 | `_rep_src_of` |  |
| 12867 | `_rep_src_donut` | 🍩 منين جا ربح الدولار: شريحة لكل مصدر (الجرد · DCA الشرائي · الدوري الشرائي · المُراكِمات) — الخسارة |
| 12889 | `_rep_map_svg` | 🗺️ لقطة الخريطة (ثابتة — تنطبع): لكل محفظة البوتات ⇒ 📥 الربح المحرر ⇒ المُراكِمات و💰 الصندوق النهائي |
| 12989 | `_prev_month` | 📅 v3.36.12: الشهر السابق — (آخر يوم بيه كتاريخ · عدد أيامه) |
| 12995 | `report_html` | 🖨️ التقرير المصوّر (v3.30.0 — من جديد) — ملف HTML واحد مستقل: الچارتات والخريطة مرسومة بداخله (بلا إ |
| 13345 | `reinvest_tick` | 💠 أرشيف يومي **لكل بوت**: الحصة العادية · المعاد استثماره · عدد البيعات — ويعيش للأبد. |
| 13409 | `_tp_cnt` | عدد بالعربي الصحيح: بيعة وحدة · بيعتين · 5 بيعات · 12 بيعة. |
| 13419 | `_tp_wd` |  |
| 13426 | `_tp_md` | نص متغيّر داخل رسالة Markdown — نهرّب علاماتها حتى ما ترفضها تيليغرام. |
| 13434 | `_hist_day_parts` | 📜 من سجل صفقات بوت واحد، لكل يوم: {n: الحصة العادية × المعامل · r: المعاد استثماره · c: البيعات}. |
| 13482 | `_ri_state_of` | 💠 لقطة إعادة الاستثمار من ملف حالة: الربح اللي لسه داخل الأوامر · المسلَّم للمُراكِم · النسبة. |
| 13512 | `_tp_bots` | بوتات الدولار (جرد بأنواعه) — نفس اللي يدخل السجل اليومي: بلا ديمو وبلا DCA وبلا الدوري (دفاترهم من  |
| 13523 | `trade_period` | 🧮 ربح التداول لفترة (تواريخ شاملة) — لكل عملة ولكل يوم: بدون · 💠 · المحرر · البيعات. |
| 13613 | `coin_ledger_tick` | 🪙 v3.22.2: «الربح المحرّر بالعملات» — مراقبة بس (ما يدخل أي حساب ثاني): |
| 13678 | `coins_period` | 🪙 الربح المحرّر بالعملات لفترة (تواريخ شاملة): {العملة: {"dca", "ri", "rec", "t"}} — من دفتر العملات |
| 13707 | `_ct_day` |  |
| 13711 | `_ct_events` | (المعرّف، المحرر q، المعاد استثماره qr، الوقت) لكل دورة — نفس اللي يقراه سجل ربح اليوم (`bot_day_eve |
| 13726 | `_ct_backfill` | أول مرة بس: اللي بدفتر العملات وما لگيناه بسجلات البوتات الحية (بوت محذوف · دورات أقدم من سجل البوت) |
| 13761 | `coin_trade_tick` | 🪙 v3.30.0: دفتر «ربح تداول العملات» — كل دورة مرة وحدة بمعرّفها وبيومها الحقيقي (حتى لو اللوحة كانت  |
| 13830 | `_ct_earn_book` | 🏦 v3.36.85: ربح Earn في «تداول العملات» كأنه بوت — كل يوم انتهى يُضاف مرة واحدة: لكل محفظة ولكل عملة |
| 13868 | `_ct_name` |  |
| 13880 | `coin_trade_period` | 🪙 ربح تداول العملات لفترة (تواريخ شاملة) — من الدفتر: لكل عملة · لكل بوت · لكل يوم (المحرر q + المعا |
| 13925 | `coin_trade_all` | 🪙 ربح تداول العملات الكلي لكل عملة (كل الأيام · ويّا المحذوف). |
| 13930 | `acc_pl_tick` | 💵 v3.30.0: ربح بيع المُراكِمات يوم بيوم — كل بيعة مرة وحدة (`مُراكِم\|وقتها` — نفس علامة دفتر الربح)  |
| 14000 | `acc_pl_period` | 💵 ربح بيع المُراكِمات لفترة (تواريخ شاملة): المجموع · لكل مُراكِم · لكل يوم (الخسارة تنقص). |
| 14049 | `_pf_load` |  |
| 14054 | `_pf_save` |  |
| 14061 | `_pf_acc_wid` | 👛 محفظة المُراكِم (نفس مفاتيح شرائه — `_acc_keys`) |
| 14070 | `_pf_wallets` | {مفتاح الدفتر (مجلد البوت): wid} للبوتات الحقيقية الحية · {wid: التسمية} · {wid: [البوتات]} |
| 14084 | `_pf_hid_map` | 🪙 معرّف تسليم العملة ⇐ (مفتاح البوت، الرمز): من حالات البوتات الحية + دفتر العملات (يبقى بعد حذف الب |
| 14109 | `_pf_W` |  |
| 14120 | `_pf_log` | سطر بسجل الصندوق · `merge` (v3.23.0): الربح المباشر ينزل دفعات صغيرة طول اليوم ⇒ يتجمّع بسطر واحد لك |
| 14140 | `_pf_edge` |  |
| 14146 | `_pf_add_usd` | 💵 دولار نزل للصندوق النهائي ⇒ يتقسّم على الصناديق بنسبها · الباقي «غير مقسّم» (بالضبط — ولا كسر يضيع |
| 14161 | `_pf_add_coin` | 🪙 عملة نزلت للصندوق النهائي — تبقى «غير مخصّصة» (ما تتقسّم بالنسب) لحد ما تخصّصها لصندوق بيدك |
| 14172 | `_pf_lo` | أقدم يوم بنافذة اللحاق — اللي قبله انحسم |
| 14178 | `_pf_ghost_add` | 👻 v3.23.0: مُراكِم انتهى أو انتقل لمحفظة ثانية ⇒ أنصبته المسجّلة (أيام نافذة اللحاق، من يوم بدايته ع |
| 14193 | `profit_tick` | 💰 v3.23.0 — لكل محفظة (= مفتاح API) صندوقين · دفتر للعرض (ولا شي يتحرك بالمنصة): |
| 14448 | `profit_close_acc` | 🛑 v3.23.0: إنهاء مُراكِم — اللي جمّعه كله ربح ⇒ 💰 الصندوق النهائي بمحفظته: المخزون كعملة (ما تتقسّم  |
| 14509 | `profit_move_acc` | 👛 v3.23.0: نقل مُراكِم لمحفظة ثانية ⇒ أنصبته المسجّلة تبقى على محفظته القديمة (`ghost`) — قبلها يقيّ |
| 14522 | `profit_op` | 💰 أوامر الصندوق النهائي (دفتر للعرض — ولا شي يتحرك بالمنصة): |
| 14686 | `_pf_amt` | مبلغ الصرف: «all» = الكل بالضبط · فرق تقريب ≤ نص سنت = الكل · أكثر من الرصيد ⇒ رسالة |
| 14704 | `_flow_earn_wallets` | 🏦 v3.36.85: محافظ الخريطة التي فيها Earn (أو أُضيف ربحها لتداول العملات) ⇒ {بصمة المفتاح: اسمها} |
| 14721 | `_flow_earn_node` | 🏦 v3.36.85: عقدة Earn بالخريطة — اليوم لكل عملة (يُضاف نهاية اليوم) · ما أُضيف لتداول العملات حتى ال |
| 14742 | `flow_view` | 🗺️ لقطة الخريطة (v3.23.0) — لكل محفظة: البوتات ⇒ 📥 صندوق الربح المحرر ⇒ المُراكِمات (نهاية اليوم بنس |
| 15008 | `_loss_day` | 📉 v3.25.5: بهاليوم وبهالمحفظة صارت خسارة؟ (يوم سالب بالدفتر لبوت منها · خسارة دولار بصفحة الخسائر ·  |
| 15032 | `profit_audit` | 🧮 تدقيق دفتر الربح (للتقرير التشخيصي) — 👛 لكل محفظة ولكل يوم: |
| 15106 | `alltime_view` | 📈 v3.22.2: الإجماليات حتى الآن — البوتات الحية + **المحذوفة** (تنحفظ أرقامها لحظة الحذف) ⇒ ما تنقص ل |
| 15155 | `_tp_alltime` | 📈 إجمالي التداول حتى الآن = إجمالي المحرر (نفس رقم الكرت) + 💠 داخل الأوامر + 💠 للمُراكِم — ويّا المح |
| 15163 | `trade_book` | 📚 v3.22.3: أرقام الأيام بنفس محرّك التقرير (`_pv_per_rows`): |
| 15245 | `trade_stats` | 📊 للشريط والتقارير — من `trade_book` (نفس محرّك التقرير): متوسط اليوم (آخر 30 يوم) · المعدل الشهري ( |
| 15253 | `_bot_label` | اسم بوت للتقارير: العملة · النوع (· المجلد لو بوتين بنفس العملة والنوع) — والمحذوف يتعلّم. |
| 15269 | `trade_now` | 🔄 للشريط العلوي: ربح التداول اليوم ومكوّناته + مكوّنات إجمالي التداول. |
| 15280 | `_tp_range` | الفترة بالضبط: يومي = أمس · أسبوعي = آخر 7 أيام كاملة · شهري = **الشهر الميلادي الماضي كاملاً**. |
| 15292 | `build_report` | 📊 التقرير اليومي/الأسبوعي/الشهري — ربح التداول (بدون + 💠) لكل عملة ولكل يوم + الربح المحرر. |
| 15405 | `reinvest_report` | 💠 ملخّص إعادة الاستثمار (زر اللوحة) — نفس أرقام التقرير الرئيسي بالضبط، Markdown. |
| 15435 | `_tp_chunks` | حد تيليغرام 4096 حرف — نقسّم على حدود الأسطر. |
| 15449 | `_tg_report` | 📨 إرسال تقرير بأمان: يتقسّم تحت حد تيليغرام · ولو تيليغرام رفض التنسيق ينرسل نصاً عادياً — ما يضيع. |
| 15468 | `_key_type` | 🔗 نوع بوت من مفتاح الدفتر — الحي من إعداداته · المحذوف من سطره بالدفتر أو سجل المحذوفات |
| 15485 | `bot_day_events` | 🧾 v3.26.4: كل صفقة لبوت واحد بيوم — **من نفس المصدر اللي ينحسب منه رقمه** (فالسجل يجمع للرقم دائماً) |
| 15586 | `trade_log` | 🧾 سجل ربح اليوم (ضغطة 🔄 ربح التداول): الملخص من `trade_period` (نفس رقم الشريط) · لكل بوت رقمه وسطور |
| 15657 | `released_log` | 💵 الربح المحرر اليوم: من وين جا (كل بوت) · وين راح يروح (المُراكِم) · وحركة آخر 7 أيام. |
| 15703 | `flow_days` | 💵 حركة الأموال المحررة — آخر n يوم منتهٍ: كم تحرر · نصيب كل مُراكِم · كم بقى لك · وشنو انشرى فعلاً. |
| 15732 | `_flow_lines` | 💵 قسم «حركة الأموال المحررة» بالتقرير اليومي — آخر 7 أيام: من وين وين راحت. |
| 15759 | `ticker_cfg` | ⚙️ إعدادات الشريط من ملف الإعدادات الرئيسي — العملة بلا زوج تنكمل تلقائياً بـUSDT. |
| 15777 | `ticker_fetch` | 📡 سعر وتغير 24 ساعة لكل عملة بالشريط — OKX العام ثم Binance احتياطاً (قراءة عامة بلا مفاتيح). |
| 15809 | `ticker_view` |  |
| 15820 | `_ind_candles` | 🕯️ شموع الساعة (7 أيام) — قراءة عامة: OKX ثم Binance. ترجع من الأقدم للأحدث. |
| 15844 | `_ema` |  |
| 15854 | `_rsi` | 📉 مؤشر القوة النسبية — فوق 70 مشترى زايد · تحت 30 مباع زايد (تهدئة بطريقة وايلدر). |
| 15873 | `_atr_pct` | 🌊 متوسط حركة الساعة كنسبة من السعر — كل ما زاد، الشبكة تاكل درجات أكثر. |
| 15884 | `indic_cfg` |  |
| 15889 | `indic_fetch` | 📊 لكل عملة مختارة: الاتجاه · القوة النسبية · حركة الساعة · موقع السعر بمدى 7 أيام + مؤشر الخوف والطم |
| 15926 | `_fng_ar` | تصنيف مؤشر الخوف والطمع بالعربي. |
| 16007 | `_news_parse` | 📰 RSS 2.0 · Atom · RSS 1.0 (RDF) ⇒ [(العنوان · الرابط · الوقت)] — النص نص فقط (يُهرَّب عند العرض) ·  |
| 16046 | `news_fetch` | 📥 كل المصادر مرة (كل 15 دقيقة) ⇒ آخر 72 ساعة |
| 16068 | `news_build` | 🧩 القصص المهمة: على موضوعاتنا + مصدران موثوقان للقصة نفسها (تشابه الكلمات · خلال 36 ساعة) أو جهة رسم |
| 16113 | `news_tick` | ⏱️ كل دقيقة من حلقته — الجلب كل 15 دقيقة · قصة أصبحت مهمة ⇒ إشعار (الحد اليومي · موضوع واحد كل 6 ساع |
| 16156 | `news_view` | 🗞️ GET /api/news — القصص المهمة (آخر 72 ساعة) بلغة البرنامج + المصادر + الإعدادات |
| 16175 | `news_set` |  |
| 16193 | `news_tape` | 📰 الشريط: قصص آخر 24 ساعة المهمة (3 على الأكثر) |
| 16204 | `news_loop` |  |
| 16230 | `early_fetch_pm` | 🎲 أسواق التوقعات (Polymarket — عام): أحداث موضوعاتنا الأكثر تداولاً (لا رهانات «السعر فوق/تحت») · اح |
| 16279 | `early_build` |  |
| 16295 | `early_tick` | ⏱️ من حلقة الأخبار — كل 30 دقيقة · قفزة سوق توقعات ⇒ إشعار واحد للحدث في اليوم · الحد اليومي وساعات  |
| 16343 | `early_view` | ⚡ GET /api/early — أسواق التوقعات + الإعدادات |
| 16349 | `early_tape` | 📰 الشريط: قفزات أسواق التوقعات (آخر يوم) |
| 16363 | `tape_items` | 📰 v3.36.88: شريط السوق والأحداث — جمل واضحة مثل الإشعارات (المالك: «خلي فيه ٣ و ٥ واشعارات التوقعات  |
| 16404 | `indic_view` |  |
| 16432 | `indic_loop` | ⏱️ يحدّث المؤشرات كل 5 دقائق (شموع ساعة — ما تحتاج أسرع) · 📊 v3.26.5: ويّاها «المؤشرات» الكاملة (`in |
| 16613 | `_i2_signals` | إشارات المؤشرات العشرة عند الشمعة t: {مفتاح: (إشارة −1..+1 · سطر)} — نفس الدالة للحاضر وللفحص على ال |
| 16745 | `_i2_backtest` | 🎯 دقة كل مؤشر على نفس العملة: إشارة كل ساعة من الماضي ⇒ صح لو السعر بعد H ساعات راح باتجاهها (حركة > |
| 16829 | `ind2_coin` | 📊 كل المؤشرات لعملة وحدة + المعدل + الدقة (قراءة عامة من OKX بلا مفاتيح) |
| 16878 | `_i2_track` | 📒 دقّة حيّة: لقطة كل ساعة (السعر · المعدل · كل مؤشر) ⇒ بعد IND2_H ساعات تنحكم صح/غلط بسعر تلك الساعة |
| 16918 | `ind2_fetch` | ⏱️ كل العملات المختارة (⚙️ «📈 شريط الأسعار») — بفاصل حتى ما نتجاوز حد OKX العام |
| 16939 | `ind2_view` |  |
| 16961 | `ind2_api` | 📊 GET /api/indicators — لو لسه ما انحسب ⇒ يبدي بالخلفية والنافذة ترجع تسأل بعد ثواني |
| 16987 | `_etf_parse` | 🏦 جدول Farside ⇒ {بداية اليوم UTC: صافي التدفق بملايين الدولارات} — «(569.7)» خروج · صفوف الإجمالي و |
| 17014 | `_mkt_etf` | 🏦 صافي تدفق صناديق ETF الأمريكية يوماً بيوم (Farside — عام بلا مفتاح) — كل 3 ساعات |
| 17040 | `_mkt_db` |  |
| 17045 | `_mkt_stable` | 💵 عرض العملات المستقرة كلها يوم بيوم (DefiLlama — مجاني بلا مفتاح) — مرة كل 6 ساعات |
| 17066 | `_mkt_cb` | 🇺🇸 علاوة كوينبيس: BTC-USD بكوينبيس ÷ (BTC-USDT بـOKX × USDT-USD) − 1 · كل 5 دقائق (آخر 48 ساعة) + إغ |
| 17102 | `_mkt_cg` | 🌐 CoinGecko العام (مجاني بلا مفتاح): حجم السوق · تغيّر 24 ساعة · سيطرة BTC/ETH/USDT — كل 15 دقيقة +  |
| 17124 | `_mkt_back` | أقرب قيمة محفوظة قبل `days` يوم من t (يقبل يومين فرق) |
| 17133 | `_mkt_build` | 🧭 صفوف 🌐 السوق للنافذة — من المحفوظ (ولا طلب) |
| 17213 | `mkt_tick` | ⏱️ ويّا المؤشرات (كل 5 دقائق) — كل مصدر بوقته · قراءة عامة بس |
| 17230 | `mkt_view` |  |
| 17237 | `_mkt_rel` | 🎯 صدق 💵 السيولة و🇺🇸 العلاوة على البيتكوين: كل يوم بالماضي ⇒ قراءتهم وقتها ⇒ صح لو البيتكوين بعد 7 أي |
| 17284 | `_xc_ad` | 🧲 خط A/D (تايكن) + OBV + الحجم التراكمي + عوائد اللوغ |
| 17298 | `_xc_ad_at` | 🧲 قراءة يوم t: صافي السيولة (A/D + OBV ÷ الحجم) مقابل حركة السعر (بمقياس تذبذبه) ⇒ تجميع · تصريف · ص |
| 17320 | `_xc_rs_at` | 💪 قراءة يوم t: العملة ÷ البيتكوين — 7 و30 يوم + فوق/تحت متوسطه (20) |
| 17329 | `_xc_acc` |  |
| 17345 | `xc_coin` | 🧲💪 مؤشرات العملة الإضافية (برّه معدل 📊 وتصويت 🔮) على شموع اليوم — القراءة هسه + صدقها على ماضي نفس ا |
| 17423 | `_pro_db` |  |
| 17428 | `_pro_dk` | مفتاح اليوم (UTC) من ثوانٍ أو ملّي ثانية |
| 17436 | `_pro_merge` | يدمج [(اليوم, القيمة)] في السلسلة المحفوظة ويقصّها لآخر PRO_KEEP يوماً |
| 17446 | `_pro_okx` |  |
| 17451 | `_pro_due` |  |
| 17455 | `_pro_ls` | ⚖️ نسبة حسابات العقود الطويلة إلى القصيرة لكل عملة (OKX العام · يومي · 180 يوماً) — كل 6 ساعات |
| 17481 | `_pro_tk` | 🐂 حجم الشراء مقابل البيع بسعر السوق في العقود لكل عملة (OKX العام · يومي · بالدولار) — كل 6 ساعات |
| 17508 | `_pro_pc` | 🎲 نسبة البيع إلى الشراء (Put/Call) في خيارات OKX: العقود المفتوحة والحجم (يومي · 72 يوماً) — كل 6 سا |
| 17533 | `_pro_dv` | 🌡️ مؤشر التقلب الضمني DVOL من Deribit (يومي منذ 2021 أول مرة ثم الجديد فقط) — كل ساعة |
| 17569 | `_pro_mv` | 🔗 MVRV = القيمة السوقية ÷ القيمة المحققة (كلفة المالكين) — CoinMetrics المجاني · يومي منذ 2018 · لكل |
| 17602 | `_pro_pct` | موقع x بين القيم (0..1) |
| 17609 | `_pro_pctxt` | موقع القراءة من تاريخها بكلام: الأعلى/الأدنى أو «أعلى من x%» |
| 17620 | `_pro_sorted` | السلسلة مرتبة (الأيام · القيم) — fresh: إن كانت آخر قراءة أقدم من هذا العدد من الأيام تُعدّ متوقفة ( |
| 17629 | `_pro_ls_sig` | ⚖️ الإشارة عند اليوم i من تاريخه هو فقط: ازدحام في جهة ⇒ قراءة عكسية (−1..+1) |
| 17639 | `_pro_tk_sig` | 🐂 نصيب الشراء العدواني من حجم العقود خلال 7 أيام (−1..+1) |
| 17650 | `_pro_pc_sig` | 🎲 نسبة البيع إلى الشراء في العقود المفتوحة: مرتفعة جداً = تحوّط وخوف ⇒ قراءة عكسية |
| 17659 | `_pro_mv_sig` | 🔗 مناطق MVRV التاريخية |
| 17665 | `_pro_q` | موقع القيمة i بين آخر n قيمة قبلها ومعها (0..1) — None إن قلّ التاريخ عن m |
| 17671 | `_pro_top_sig` | 🐋 كبار المتداولين: ميلهم أعلى من 85% من آخر 3 أشهر ⇒ +1 · أقل من 15% ⇒ −1 (نتبعهم) |
| 17677 | `_pro_fund_sig` | 💸 التمويل: أعلى من 90% من آخر 3 أشهر ⇒ الشراء مزدحم (−1) · أقل من 10% ⇒ البيع مزدحم (+1) — قراءة عكس |
| 17683 | `_pro_basis_sig` | 📆 العلاوة الفصلية: أعلى من 90% من آخر 3 أشهر ⇒ حماس زائد (−1) · أقل من 10% ⇒ تشاؤم (+1) — قراءة عكسي |
| 17689 | `_pro_oi_sig` | 🏦 العقود المفتوحة [العقود · سعر اليوم]: زيادة 3 أيام أعلى من 80% من آخر 3 أشهر مع حركة سعر ≥ 1% ⇒ بج |
| 17701 | `_mkt_cbp_sig` | 🇺🇸 علاوة كوينبيس (%): أعلى من 85% من آخر 3 أشهر ⇒ +1 · أقل من 15% ⇒ −1 |
| 17707 | `_mkt_stb_sig` | 💵 العملات المستقرة: تغيّر 7 أيام أعلى من 80% من تغيّرات السنة ⇒ +1 · أقل من 20% ⇒ −1 |
| 17723 | `_sg_oi_px` | 🏦 العقود المفتوحة مع إغلاق العملة لليوم نفسه ⇒ (المفاتيح بعد إغلاق يومها, [[العقود, السعر]]) |
| 17737 | `_sg_mkt2` | 🇺🇸 العلاوة (%) = إغلاق كوينبيس ÷ إغلاق OKX لليوم نفسه − 1 · 💵 المعروض · 🗓️ مواعيد الأخبار عالية التأ |
| 17756 | `_sg_cal_ev` | 🗓️ عند إغلاق الشمعة t: هل يقع خبر أمريكي عالي التأثير داخل الشمعة التالية؟ ⇒ (M-cal, +1) — المواعيد  |
| 17767 | `_pro_grade` | 🎯 صدق إشارات يومية مقابل الصدفة على إغلاقات يومية {يوم: سعر} بعد H يوماً (`_fc_grade`) |
| 17793 | `_pro_closes` |  |
| 17797 | `_pro_volx` | 🌋 حجم الحركة بعد العلامة مقسوماً على الحركة المعتادة (×) — بلا اتجاه |
| 17813 | `_pro_bytes` | ملف خام (CSV أو dta) — requests أولاً ثم urllib · None إن فشل |
| 17830 | `_pro_text` |  |
| 17835 | `_pro_coin` | ⚖️🐂 قراءة العملة الآن (+ صدقها على ماضيها إن وُجدت إغلاقاتها) — للشارة والتفاصيل في 📊 |
| 17865 | `_pro_rows` | 🏦 صفوف «المحترفون» (BTC · ETH) للنافذة — من المحفوظ فقط |
| 17937 | `_cal_ar` | 📅 v3.36.88: اسم الخبر بالعربية بلا حروف لاتينية — «الوظائف الأمريكية (NFP)» ⇐ «الوظائف الأمريكية» (ق |
| 17947 | `_cal_name` |  |
| 17954 | `_pro_cal` | 📅 تقويم الأسبوع (ForexFactory العام · JSON) — الأحداث الأمريكية عالية التأثير تُحفظ وتتراكم لقياس تق |
| 17983 | `_pro_page` | صفحات OKX للخلف (end = أقدم وقت في الصفحة السابقة) — None إن فشل الطلب الأول |
| 18001 | `_pro_rubik` | 🏦 سلسلة يومية لكل عملة من إحصاءات OKX للعقود (نحو 400 يوم أول مرة · ثم الجديد) — col: رقم العمود |
| 18028 | `_pro_oi` | 🏦 العقود المفتوحة لكل عملة (OKX العام · يومي · بعدد العملات لا بالدولار) — كل 12 ساعة |
| 18033 | `_pro_top` | 🐋 نسبة مراكز كبار المتداولين الطويلة إلى القصيرة لكل عملة (OKX العام · يومي) — كل 12 ساعة |
| 18038 | `_pro_fund` | 💸 التمويل لكل عملة: متوسط اليوم من الرسوم المحققة (OKX العام · آخر 3 أشهر فقط ثم يتراكم) — كل 8 ساعا |
| 18067 | `_pro_basis` | 📆 علاوة العقود الفصلية على المؤشر (سنوياً %) للبيتكوين والإيثيريوم — لقطة يومية من الآن (المنصة لا ت |
| 18099 | `_pro_cbp` | 🇺🇸 إغلاقات البيتكوين اليومية في كوينبيس (العامة · BTC-USD · سنوات للخلف أول مرة) — العلاوة تُحسب مقا |
| 18130 | `_pro_stb` | 💵 المعروض الكلي للعملات المستقرة بالدولار (DefiLlama العام · يومي) — كل 12 ساعة |
| 18152 | `_cal_row` | 📅 أقرب حدث أمريكي عالي التأثير + «يوم ساخن» + تقلب أيام الأحداث (من السجل الحي) |
| 18187 | `_dta_read` | 📦 قارئ ملفات Stata 118/119 (dta) بلا مكتبات — يرجع {اسم المتغير: [القيم]} للأرقام فقط (المفقود None) |
| 18230 | `_mdy` | MM/DD/YYYY ⇒ مفتاح اليوم |
| 18236 | `_pro_vix` | 😱 VIX من CBOE (CSV رسمي مجاني منذ 1990) — كل 6 ساعات |
| 18256 | `_pro_us10` | 📜 عائد السندات الأمريكية لعشر سنوات (وزارة الخزانة · CSV سنوي) — أول مرة السنوات الثلاث الأخيرة ثم ا |
| 18293 | `_dxy_of` | 💱 مؤشر الدولار بمعادلته الرسمية (ICE) من أسعار الصرف المرجعية: الدولار مقابل اليورو والين والإسترلين |
| 18302 | `_pro_dxy` | 💱 مؤشر الدولار من أسعار البنك المركزي الأوروبي (Frankfurter — مجاني بلا مفتاح) — كل 6 ساعات |
| 18322 | `_pro_epu` | 🏛️ مؤشر عدم اليقين في السياسة الاقتصادية الأمريكية اليومي (Baker · Bloom · Davis — من الصحف) — كل 12 |
| 18341 | `_pro_gpr` | 🌍 مؤشر المخاطر الجيوسياسية اليومي (Caldara · Iacoviello — من الصحف) · ملف Stata نقرؤه بلا مكتبات — ك |
| 18360 | `_pro_tone` | 📰 نبرة الأخبار العالمية عن الكريبتو وحجم تغطيتها (GDELT — مجاني · طلب كل 5 ثوانٍ كحد أقصى) — كل 6 سا |
| 18389 | `_mac_sig` | 🗞️ إشارة القراءة عند اليوم i من تاريخها هي فقط (−1..+1 · موجب = يشجع المخاطرة) + أرقام العرض |
| 18434 | `_mac_rows` | 🗞️ صفوف «الاقتصاد والأخبار» + 🧭 مزاج المخاطرة — من المحفوظ فقط |
| 18478 | `_pro_move` | 🌋 الحركة القادمة (بلا اتجاه): تقلب ضمني مرتفع · يوم أحداث ساخن · قفزة VIX · انتباه إعلامي مفاجئ — بج |
| 18497 | `pro_tick` | ⏱️ مع المؤشرات (كل 5 دقائق) — كل مصدر بوقته · قراءة عامة فقط |
| 18527 | `_pro_build` |  |
| 18537 | `pro_view` | من الذاكرة · أول مرة من الملف — لا تنتظر الجلب أبداً (النافذة ما تعلق) |
| 18547 | `_pro_rel` | 🎯 صدق كل قراءة على ماضيها (يعمل مع 🔮 كل نصف ساعة لأن الإغلاقات اليومية هناك) + قراءات العملات للشارا |
| 18598 | `pro_loop` | ⏱️ حلقة مستقلة (كل 5 دقائق) حتى لا تؤخر المؤشرات — تبدأ بعد المؤشرات بقليل · فقط والمؤشرات شغّالة |
| 18913 | `guide_audit` | 📖 كل مؤشر يظهر في النوافذ له شرح كامل في الدليل (يرجع الناقص) — مؤشر جديد بلا شرح ⇒ يظهر هنا |
| 18920 | `guide_view` | 📖 GET /api/guide — الأقسام والمداخل + آخر موثوقية محفوظة (إن وُجدت) لكل مؤشر |
| 19008 | `_bot_vx` | حجم يوم i: أعلى حجم بآخر 3 أيام (i-2..i) ÷ متوسط الـ20 يوماً قبلها — نفس ci/sig_check4.py |
| 19113 | `_fc_okx_rows` | 🕯️ شموع OKX العامة (الأحدث أول) ⇒ [[ts, o, h, l, c, v, مسكّرة؟]] |
| 19130 | `_fc_bin_rows` | 🛟 احتياط: Binance (للعملة اللي OKX ما رجّع شموعها) — الأقدم أول |
| 19150 | `_fc_cache` | شموع مسكّرة (الأقدم أول · محفوظة وتتحدث بالجديد بس — التاريخ كله أول مرة صفحة صفحة) + الشمعة الحالية |
| 19197 | `fc_candles` | 🕯️ شموع اليوم UTC (لحد ~5.5 سنين) |
| 19202 | `fc_candles4` | 🕯️ شموع 4 ساعات (لحد ~250 يوم) — لمدى اليوم |
| 19207 | `_fc_group` | شموع 3 أيام (من 1970 مثل OKX) أو أسبوع (يبدي الاثنين UTC) من اليومي ⇒ (المسكّرة, الحالية) |
| 19238 | `_fc_lcf` | 🧠 صفات Lorentzian لكل شمعة (كلها 0..1): RSI 14 · RSI 9 · CCI 20 · WaveTrend · ADX |
| 19267 | `_fc_lc` | 🧠 Lorentzian: أقرب 8 حالات بالماضي (كل 4 شموع · نتيجتها معروفة وقت t) ⇒ كم منها صعدت بعد H شمعة (−1. |
| 19294 | `_fc_nw` | 〰️ Nadaraya-Watson (Rational Quadratic) لكل شمعة — من الشموع اللي قبلها بس (ما يعيد الرسم) |
| 19303 | `_fc_sq` | ⚡ انضغاط التذبذب: Bollinger (20 · 2) داخل Keltner (20 · 1.5×ATR) ⇒ هدوء قبل حركة كبيرة |
| 19315 | `_fc_pack` | كل السلاسل لشموع مدى واحد (مرة وحدة): 📊 _i2_series + الاتجاه (من شموع الاتجاه المسكّرة وقتها) + Lore |
| 19337 | `_fc_read` | 📋 قراءة كل المؤشرات عند الشمعة t لمدى k ⇒ ({مفتاح: (إشارة −1..+1, سطر)}, المستويات) — نفس الدالة للح |
| 19378 | `_fc_vote` | 🗳️ كم مؤشر صاعد · نازل · محايد ⇒ الحكم |
| 19389 | `_fc_grade` | 🎯 صدق القراءة مقابل الصدفة (نفس خلطة صعود/نزول) · الفترات المستقلة من مدة فحصها هي (التمويل تاريخه 3 |
| 19407 | `_fc_bt` | 🎯 فحص الماضي (بلا نظر للمستقبل): كل شمعة مسكّرة ⇒ قراءة المؤشرات وقتها ⇒ صح لو السعر بعد H شمعة راح  |
| 19461 | `_fc_rq` | 📏 كمّيات حركات الماضي (بعد H شمعة) — كل حركة بتذبذب هسه (أثره يخف للمدى البعيد) ⇒ 10 · 25 · 50 · 75  |
| 19481 | `_fc_rcal` | 📏 عرض النطاق يتعيّر على النص الأول من ماضي العملة (يضيق أو يتوسع لحد ما يصدق 80%) وينقاس على النص ال |
| 19508 | `_fc_levels` | 🧱 الدعم والمقاومة: منطقة القيمة (Volume Profile) · VWAP من آخر قاع/قمة · آخر قاع/قمة · خط Supertrend |
| 19522 | `_fc_fng` | 😨 تاريخ الخوف والطمع (alternative.me — مجاني بلا مفتاح) — مرة كل 12 ساعة |
| 19542 | `_fc_fund` | 💸 تاريخ التمويل لعقد العملة الدائم (OKX العام — آخر 3 أشهر بس) — مرة كل 8 ساعات |
| 19573 | `_fc_track` | 📒 سجل حي: قراءة كل مدى تنحفظ مرة باليوم ⇒ لما يجي وقتها تنحكم بسعر ذاك اليوم (صح/غلط · داخل النطاق؟) |
| 19605 | `fc_coin` | 🔮 عملة وحدة: الشموع ⇒ لكل مدى: المؤشرات (نفس 📊 + الإضافات) + صدقها + النطاق + الدعم والمقاومة |
| 19676 | `fc_fetch` | ⏱️ كل العملات المختارة (⚙️ «📈 شريط الأسعار») — عملة عملة بفاصل (حد OKX العام · والمعالج ما يثقل) · ا |
| 19711 | `_fc_run` |  |
| 19721 | `fc_view` |  |
| 19729 | `fc_api` | 🔮 GET /api/forecast — لو لسه ما انحسب ⇒ يبدي بالخلفية والنافذة ترجع تسأل بعد ثواني |
| 19746 | `fc_loop` | ⏱️ التوقعات كل نص ساعة · يبدي بعد المؤشرات بشوية حتى ما يزاحمها · بس لما المؤشرات شغّالة |
| 21018 | `_an_lv_cfg` | 🔔 v3.36.76: مستوى كل نوع — المحفوظ (an_lv) · وإلا القديم (an_types: مطفي ⇒ ⛔) · وإلا الافتراضي |
| 21507 | `_an_ema` |  |
| 21515 | `_an_sd` |  |
| 21522 | `_an_lr` |  |
| 21526 | `_an_trend_seq` | حالة الاتجاه لكل يوم: صاعد = فوق متوسط 200 ومتوسط 50 فوقه وصاعد · نازل = العكس · غير ذلك عرضي — وتثب |
| 21548 | `_an_since` |  |
| 21558 | `_an_volstate` | 🎢 تذبذب آخر 30 يوماً مقارنةً بأيام السنة: أين يقع (0…100) ⇒ هادئ · عادي · هائج |
| 21569 | `_an_levels` | 🧱 أقرب دعم ومقاومة (قيعان وقمم واضحة خلال الشهر — كل واحدة أدنى/أعلى من يومين قبلها وبعدها) + منطقة  |
| 21606 | `_an_rsi` |  |
| 21618 | `_an_coin` | 🪙 العملة الآن: [(الأيقونة · السطر · الحالة)] + الأرقام |
| 21700 | `an_present` | 🔎 الآن في السوق كله ولكل عملة — من الشموع المحفوظة وقراءات اللوحة (لا شبكة) |
| 21809 | `_an_range` | لكل مدة: التذبذب (آخر 48 شمعة من إطارها) × √المدة ⇒ بين كم وكم بثقة 80% — {مفتاح: {lo, hi, w%}} |
| 21827 | `_an_newdata` | 📈 v3.36.77: أسطر «الآن» الجديدة للسوق — 🇺🇸 علاوة كوينبيس · 💵 العملات المستقرة · 🏦 عقود البيتكوين · 📆 |
| 21863 | `_cal_facts` | 🗓️ قبل نحو نصف ساعة من خبر أمريكي عالي التأثير ⇒ إشعار واحد لكل خبر |
| 21889 | `an_scan` | 🔎 + 🔮 في عامل الفحص (بلا شبكة): الآن لكل عملة وللسوق + المدى المتوقع لكل مدة |
| 21899 | `_an_load` |  |
| 21909 | `_an_grade` | ✅ كل مدى سُجّل يُحكم عند نهاية مدته (إغلاق شمعة الساعة التي تنتهي فيها): السعر داخله ⇒ صدق · خارجه ⇒ |
| 21933 | `_an_issue` | 📝 يُسجَّل المدى عند إغلاق شمعة إطاره فقط (4 ساعات ⇐ شمعة 4 ساعات · غداً ⇐ اليومية · الأسبوع ⇐ يومية  |
| 21951 | `_an_mv` | تغيّر السعر % خلال آخر n ساعات (شموع الساعة المحفوظة) |
| 21960 | `_an_mine_mv` |  |
| 21966 | `_an_facts` | 📨 ما تغيّر بين لقطتين ⇒ [(مفتاح التكرار, {sym · ty · lv · urg · ln (سطر البطاقة) · t (للسجل) · b})]  |
| 22045 | `an_feed` | 📈 بعد كل فحص: يحفظ «الآن» والمدى والميل · يحكم المدى القديم · ويعيد ما تغيّر (مرة لكل حدث) — التسليم |
| 22083 | `an_view` | 📈 GET /api/market — الآن والمدى لكل عملة من عملاتك وللسوق + صدق المدى الحي |
| 22159 | `_gp_codes` | كل رمز معروف (الأنظمة الـ36 + القراءات) ⇒ أسرته — مؤشر جديد يُضاف إلى _SG_NM أو _SG_XNM يظهر هنا وحد |
| 22170 | `gp_members` | أعضاء المجموعة (المؤشرات): كل رمز من أسرها + المضاف بالاسم − المستبعد · قراءات السوق كله خارج مجاميع |
| 22179 | `_gp_fires` | كل شمعة ⇒ {الرمز: الجهة} (الجهتان معاً على الشمعة نفسها ⇒ لا شيء · أحداث الجهة الواحدة بجهتها) |
| 22191 | `_gp_keys` | ما انطلق في المجموعة على الشمعة i ⇒ {العضو: الجهة}: المؤشرات + التوليفات (اثنان بالجهة نفسها · الثان |
| 22215 | `_gp_med` | وسيط حركة آخر w شمعة (\|عائد\|) حتى كل شمعة |
| 22225 | `_gp_outs` | نتيجة كل شمعة لشغل المجموعة بعد h شمعة (للحكم وللعادي): +1 · −1 · 0 (لمس الهدف والوقف معاً) · None ( |
| 22265 | `_gp_pb` | العادي لعضو: لو أُطلق التنبؤ عشوائياً بالجهات نفسها (نصيب الصعود q) على شموع نصيب «+1» فيها u ونصيب  |
| 22273 | `_gp_states` | 🤝 حال السوق لكل شمعة من الإطار ⇒ {المساعد: {وقت الشمعة: الجهة}} — مساعدون للمجاميع (لا يرسلون وحدهم) |
| 22318 | `_gp_svol` | 🤝 S-vol للعملة نفسها: حجم الشمعة ≥ ضعف وسيط آخر 20 شمعة ⇒ بجهة الشمعة |
| 22331 | `gp_walk` | 🧩 F = {العملة: (الشموع, الإشارات)} لإطار واحد (العملات: كل العملات · السوق: البيتكوين وحده ومعه قراء |
| 22470 | `_gp_path` | مسار التنبؤ بجهته بعد الشمعة i حتى h شمعة: [الحركة عند الإغلاق · أسوأ عكس قبلها · أحسن حركة] (نسبة · |
| 22481 | `gp_pathst` | متوسطات مسار ما كان سيصل: [العدد · متوسط الحركة · متوسط أسوأ عكس · متوسط أحسن حركة · نصيب العكس الأس |
| 22491 | `gp_score` | سجل ما كان سيصل: [صدق · المحكوم · مجموع العادي] (الحركة الصغيرة والتي لم تُغلق بعد لا تُحسب) |
| 22503 | `gp_pack` | 🧩 للوحة: لكل مجموعة — سجلها (ما كان سيصل: كله · آخر ربع · لكل عملة من عملاتك) مع العادي · الأعضاء (ك |
| 22533 | `_gp_surge` | 🚀 الصعود المفاجئ للسوق كله: ≥ 30% من العملات (10 فأكثر) صعدت ≥ 2.5× حركتها المعتادة في الشمعة نفسها  |
| 22542 | `_gp_wide` | 🌐 قراءات السوق كله لكل إطار ⇒ تُضاف لكل عملة: 🌊 الانهيار و🚀 الصعود المفاجئ (10 عملات فأكثر) · 📊 عدد  |
| 22588 | `gp_build` | 🏗️ (العامل · بلا شبكة · مرة باليوم بعد إغلاق اليوم) كل عملة بكل إطار على تاريخها (GP_HIST) بالكود نف |
| 22621 | `gp_now` | 🔔 الفحص الحي (كل شمعة مغلقة): على آخر شمعة لكل عملة وإطار ⇒ ما انطلق من أبطال كل مجموعة (المحفوظين ف |
| 22663 | `gp_load` | آخر بناء من الملف (بالذاكرة حتى يتغير الملف) |
| 22675 | `_gp_need` | يحتاج بناءً الآن؟ لا بناء · أقدم من 30 ساعة · عملة من عملاتك (لها شموع) ليس لها سجل — ولا يُعاد قبل  |
| 22683 | `gp_name` | اسم العضو بكلام واضح: المؤشر باسمه المحايد (GP_NM) · التوليفة «أ + ب» |
| 22693 | `_gp_grp` |  |
| 22697 | `_gp_best` | أصدق الأبطال المنطلقين ⇒ صف العضو [المفتاح · صدق · أخطأ · أيام · الحالة · العادي] |
| 22703 | `gp_proven` | 📲 للمجموعة على هذا الإطار؟ سجلها نفسه (ما كان سيصل) ≥ العادي + GP_SAY على 30 مرة فأكثر · 🎯 v3.36.78: |
| 22712 | `gp_hz` | المدة بكلام واضح: الإطار × عدد الشموع ⇒ «خلال الساعة القادمة» · «خلال الساعات الأربع القادمة» · «خلا |
| 22720 | `_gp_pxln` | سطر المسار: متوسط الحركة بعد المدة · أسوأ عكس قبلها (على 30 تنبؤاً فأكثر) |
| 22725 | `_gp_facts` | 📨 ما انطلق الآن من أبطال كل مجموعة ⇒ [(مفتاح التكرار, {sym · ty · lv · urg · ln · t · b · dup})] — 🪙 |
| 22764 | `gp_recs` | ⚙️ سجل كل مجموعة بكل إطار (ما كان سيصل): {g_المجموعة: {الإطار: [صدق · المحكوم · مجموع العادي]}} |
| 22774 | `gp_coin_now` | 🔮 ما تتوقعه مجاميع العملة الآن: {العملة: [[الإطار · المجموعة · الجهة · اسم العضو · صدق · المحكوم · ا |
| 22792 | `gp_view` | 🧩 GET /api/groups — المجاميع كما بُنيت آخر مرة (من الملف · لا ينتظر الحساب) + ما انطلق الآن + مستوى  |
| 22873 | `pxa_cfg` |  |
| 22920 | `pxa_tick` | 🔔 جولة إشعارات الأسعار (بعد كل تحديث للأسعار · العيّنة كل دقيقة) — ترجع الإشعارات اللي طلعت |
| 23013 | `_pxa_send` | 📨 رسالة وحدة للجولة: إشعار واحد ⇒ عنوانه هو الإشعار · أكثر ⇒ «🔔 إشعارات الأسعار (N)» وكل عملة بسطر |
| 23035 | `pxa_set` |  |
| 23050 | `pxa_test` | 🧪 إشعار تجربة بنفس الطريق (حتى تشوف شكله بتيليغرام والموبايل) |
| 23064 | `pxa_view` |  |
| 23082 | `_ina_sq` | ⚡ الانضغاط على شموع الساعة المسكّرة: شغّال هسه + من كم شمعة · أو خرج منه هسه (بعد ≥ 6 شموع) وباتجاه  |
| 23111 | `_ri_orphans` | 🧹 أوامر مكبّرة **يتيمة** (بلا بند تفكيك) وإعادة الاستثمار مطفية — من نسخة قديمة مسحت البنود |
| 23147 | `_gd_hist_recent` | سطور سجل البوت خلال آخر `hours` ساعة (الأحدث أولاً). |
| 23161 | `_gd_trade_scan` | 📡 **مراقبة التداول** لكل بوت شبكة — كل جولة رقابة، من نفس بيانات المنصة (بلا طلبات زايدة): |
| 23246 | `_gd_rec_scan` | 🔁 v3.25.2: فحص **كل بوت دوري** بكل جولة رقابة — قراءة فقط (ولا أمر ينحط ولا ينلغى ولا ملف بوت ينكتب) |
| 23380 | `_gd_cover_scan` | 🤝 v3.25.5: تغطية العملة المشتركة — لكل محفظة × عملة: اللي تحتاجه البوتات **حر** بالمحفظة (أوامر الدو |
| 23440 | `_gd_ri_scan` | 🔄 يتابع كل عملة ودولار بعد إطفاء إعادة الاستثمار لحد ما يوصل مكانه: |
| 23502 | `_gd_acc_scan` | 🪙 يراقب المُراكِم: جولته اليومية · توزيع ربح كل يوم · الأمر المعلّق · الفلوس الواقفة. |
| 23617 | `ticker_loop` | ⏱️ يحدّث الأسعار كل 10 ثواني — ويوقف كلياً لو الشريط مطفي (🔔 v3.26.6: إلا لو إشعارات الأسعار شغّالة  |
| 23631 | `ri_archive_map` | 💠 مبلغ إعادة الاستثمار لكل يوم بين تاريخين — الأرشيف أولاً ثم السجل الحي. |
| 23650 | `_today_parts` | 📅 ربح اليوم مفصّلاً — 🔗 v3.26.4: من نفس محرّك بطاقة 🔄 (كل الأنواع · كان من سجل صفقات الجرد بس). |
| 23656 | `ri_daily_map` | 💠 نمو إعادة الاستثمار لكل يوم — أرشيف + سجل حي. |
| 23661 | `ri_period` | 💠 نمو إعادة الاستثمار خلال فترة التقرير — من سجل الصفقات. |
| 23677 | `_ri_at` | أقرب لقطة عند اليوم أو قبله — يتحمّل أيام مفقودة (انقطاع/إطفاء). |
| 23697 | `_snap_yday` | يخزّن سعر كل رمز مرة يومياً — مرجع لحساب أثر حركة السعر |
| 23708 | `backup_states` | 🗄️ نسخة يومية من ملفات الحالة والإعدادات — رجوع آمن دائماً |
| 23738 | `_rej_why` | 🚨 v3.36.60: سبب الرفض بالعربي من رمز OKX أو رسالتها الإنجليزية ⇒ (السبب، الرمز) أو ("", "") |
| 23748 | `_rej_short` | 🚨 v3.36.60: «⚠️ [رفض أمر شراء] … (المستوى -13 · الجزء 1) — الرصيد لا يكفي (51008)» بدل الإنجليزي الم |
| 23756 | `_rej_cash` | 🚨 v3.36.60: أمر شراء رُفض لأن الدولار نفد — له إشعاراته الخاصة (⏳ المؤقت · 💵 توفر دولار · 🛡️ نفد الد |
| 23762 | `health_alert_tick` | 🚨 تنبيه تليجرام عند فشل أوامر متكرر (مرة كل ساعة لكل بوت) · v3.36.60: الرفض الحديث فقط · نفاد الدولا |
| 23786 | `boot_quiet` | 🖥️ v3.36.87: أول دقائق التشغيل — إشعارات التداول (ما تلحقه البوتات بعد الإقلاع) تُعلَّم مقروءة بلا إ |
| 23791 | `_hb_write` |  |
| 23795 | `boot_notice` | 🔔 عند إقلاع اللوحة: يقارن آخر نبضة بالوقت الآن — فيكشف انقطاعاً حصل |
| 23803 | `_boot_notice_inner` | 🖥️ v3.36.87: إشعار واحد عند كل تشغيل للوحة — رقم إصدارها (وما تحدّثت منه) ومدة التوقف إن طالت |
| 23825 | `_graceful_bye` | 🔌 عند إطفاء السيرفر/اللوحة: تنبيه قبل الخروج |
| 23839 | `heartbeat_loop` |  |
| 23844 | `health_loop` |  |
| 23852 | `reports_loop` |  |
| 23883 | `_new_bot_folder` | 🆔 v3.36.20 (طلب المالك 7-11): مجلد بوت جديد = البادئة + كود عشوائي من 6 حروف — المجلد هو هوية البوت  |
| 23901 | `find_script` |  |
| 23910 | `wallet_keys` |  |
| 23917 | `compute_dca_table` |  |
| 23923 | `_dca_table_classic` | 📋 v3.22.1 (ح٥): جدول خطة DCA قبل النشر — **صافي بعد العمولة** بنفس حساب المحرك: |
| 23948 | `_target` |  |
| 24063 | `compute_grid_range_table` | يحسب جدول أوامر جرد النطاق قبل التشغيل: كل المستويات بين الحدّين، |
| 24149 | `deploy_dca` | ينشئ بوت DCA بإعدادات نمط 3Commas · ⚡ v3.36.57: DCA+ = صفوف المالك (plus_rows) |
| 24215 | `deploy_rec` | 🔁 v3.25.0: ينشئ بوت دوري (شراء/بيع متكرر). الإعدادات تثبت من الإنشاء — من الكرت: إيقاف الأمر الدوري  |
| 24311 | `_step_round` |  |
| 24319 | `_step_layout` | نسخة حرفية من step_layout بالمحرك (main_step.py) — [{"j","k","bp","sp","q","sq","side"(+"skip")}] |
| 24351 | `_step_args` | قراءة نموذج النشر (نسب مئوية ⇒ كسور) · (args, None) أو (None, سبب الرفض) |
| 24381 | `_step_taken` | 🪜 v3.36.18 (المالك 6-11: «واحد لكل عملة»): مجلد شبكي متدرج موجود على هالعملة (أي محفظة) · None = لا |
| 24392 | `step_plan` | 📋 جدول ما قبل النشر (حساب فقط · بلا مفاتيح ولا كتابة) — كل مستوى: قاعدته · بيعاته وربح كل بيعة صافيا |
| 24742 | `deploy_step` | 🪜 نشر الشبكي المتدرج: نفس الجدول (يرفض بنفس الأسباب) · سعر البداية يُثبَّت بالإعداد (الجدول = المحرك |
| 24820 | `step_audit` | 🪜 تدقيق الشبكي المتدرج (بدل سلّم الشبكة): كل خانة لها أمر واحد على الأكثر · أوامر البوت لا تتلاقى (ش |
| 24843 | `_step_keep_levels` | 🪜 v3.36.20: المستويات اللي تنعرض كاملة بالبطاقة لمن الخانات كثيرة — أي جزء عنده أمر (منشور · بالطريق |
| 24861 | `_step_near` | 🪜 v3.36.20: قائمة الشبكة العامة (ذاكرة بيع/شراء) لبوت متدرج كبير — الأقرب `n` بس (أدنى بيع · أعلى شر |
| 24868 | `_step_sl_far` | 🪜 v3.36.20: المستويات اللي ما انعرضت كاملة (خانات كثيرة) — [المستوى, سعر الشراء, شراء ينتظر بالذاكرة |
| 24910 | `_step_merge_lv` | البطاقة: شراءات المستوى الواحد (نفس السعر) تظهر سطراً واحداً — الكمية مجموعة · n = عدد أوامرها المنف |
| 24923 | `deploy` |  |
| 25025 | `edit_bot` |  |
| 25055 | `rebuild` |  |
| 25067 | `_gone_archive` | 🗃️ v3.22.2: لحظة الحذف — أرقام البوت الكلية تنحفظ (المحرر · 💠 داخل الأوامر · 💠 للمُراكِم · ربح العمل |
| 25110 | `_arch_record` | 🗄️ لحظة الحذف (قبل نقل المجلد): تاريخ التشغيل الثابت · ربح التداول بكل أيامه (عادي + 💠) · المحرر · 💠 |
| 25136 | `step_ladder_view` | 🪜 v3.36.20: السلّم الكامل لبوت متدرج عند الطلب — كل الخانات (بلا اختصار) + كل صفوف إعادة الاستثمار · |
| 25151 | `archive_view` | 🗄️ الأرشيف (للعرض): كل مجلد بـ_archive = بوت محذوف — إعداداته (بلا مفاتيح) · تشغيله · حذفه · مدته ·  |
| 25351 | `delete_bot` |  |
| 25360 | `_delete_bot_do` |  |
| 25393 | `shutdown_all` |  |
| 25412 | `_books_since` | 📒 v3.22.6: أول يوم بالدفاتر بعد «بداية جديدة للحسابات» ("" = من البداية). |
| 25427 | `_books_locked` |  |
| 25443 | `books_fresh_start` | 📒 v3.22.6: «بداية جديدة للحسابات» — كأنها لوحة جديدة **من اليوم**: كل الدفاتر (المحرر · التداول · ال |
| 25494 | `reset_ledger_only` | يصفّر سجل الأرباح (الرسم والتقارير) بلا لمس أرباح البوتات — لتنظيف أرقام وهمية قديمة |
| 25512 | `reset_ledger` |  |
| 25527 | `_ri_request_write` | 📨 طلب للبوت بملف — **ما يكتب فوق طلب سابق ما انطبق بعد** (كان الأول يضيع بصمت لو ضغطت مرتين بسرعة). |
| 25543 | `control` | 🧪 v3.36.59: أزرار بطاقة الديمو تعمل مثل الحقيقي — بلا إشعار |
| 25553 | `_control_do` |  |
| 25927 | `settings_payload` |  |
| 25947 | `settings_save` |  |
| 25954 | `wallet_op` |  |
| 26086 | `_http_json` | طلب موحّد: requests أولاً (مثل بوتاتك) ثم urllib احتياطاً. |
| 26118 | `_okx_pub` | يجرّب مضيفات OKX بالتناوب ويتذكّر الناجح — يحصّن ضد حجب مضيف واحد |
| 26130 | `_okx_ts` |  |
| 26143 | `_okx_post_raw` | إرسال أمر موقّع — requests أولاً. |
| 26163 | `_okx_hosts_ordered` | 🔑 v3.22.7: مضيفات الطلبات الموقّعة — العالمية بس، آخر واحد رد صح أولاً. |
| 26171 | `_okx_get_raw` | استعلام موقّع — requests أولاً (مثل بوتاتك) وعبر عدة مضيفات |
| 26190 | `_okx_get_on_raw` | 🔑 v3.22.7: استعلام موقّع على مضيف محدّد (لفحص المفتاح مضيف مضيف) |
| 26206 | `ExchangeAdapter` | 🔌 مترجم منصة: يستقبل طلباً بلغة OKX ويرجّع رداً بشكل OKX · `features` تقول ما تدعمه المنصة (اللوحة ت |
| 26246 | `_ExOKX` | 🔌 OKX — اللغة الأصلية: كل طلب يمر كما كان (لا ترجمة) |
| 26278 | `ex_register` | 🔌 منصة جديدة = مترجم واحد يُسجَّل هنا (المحركات واللوحة لا تتغير) |
| 26288 | `ex_get` |  |
| 26292 | `ex_valid` |  |
| 26296 | `ex_list` |  |
| 26304 | `_ex_keymap` | مفتاح API ⇒ منصته: المحافظ («exchange») ثم إعدادات البوتات — يُعاد بناؤه كل 30 ثانية (وبعد أي تعديل  |
| 26329 | `ex_id_of_key` |  |
| 26334 | `ex_for_key` |  |
| 26338 | `ex_keys_ok` | 🔑 المفاتيح كاملة لمنصة هذا المفتاح (منصة بلا Passphrase يكفيها اثنان) |
| 26343 | `ex_id_of_wallet` |  |
| 26347 | `ex_id_of_bot` |  |
| 26352 | `_ex_tag` | رد منصة غير OKX يحمل اسمها (`_ex`) ⇒ نصوص الرفض تسمّيها · OKX كما هو |
| 26359 | `_okx_get` | 🔌 v3.36.83: طلب موقّع بلغة OKX ⇒ منصة هذا المفتاح (OKX: كما كان تماماً) |
| 26365 | `_okx_post` | 🔌 v3.36.83: أمر موقّع بلغة OKX ⇒ منصة هذا المفتاح (OKX: كما كان — مضيف واحد · لا إعادة على ضياع الرد |
| 26371 | `_okx_get_on` |  |
| 26376 | `key_test` | 🔌 v3.36.83: فحص المفتاح على منصته (المحفظة تقول أي منصة) — قراءة فقط |
| 26384 | `_okx_key_test` | 🔑 v3.22.7: فحص مفتاح OKX على المضيفين العالميين — قراءة بس، ولا أمر: |
| 26446 | `okx_code` |  |
| 26453 | `okx_errmsg` | 🔑 v3.22.7: نص رفض OKX — ولو الرفض من المفتاح: اسم المحفظة/البوت + شنو تسوي. |
| 26470 | `_scope_err` |  |
| 26483 | `ex_open_counts` | 📋 v3.26.0: «الأوامر المنشورة على المنصة» — كل أمر مرة وحدة. |
| 26557 | `ex_spec` | 📏 v3.36.83: مواصفة العملة على منصة معيّنة بلغة OKX (minSz · lotSz) — OKX: `_acc_spec` كما كان |
| 26714 | `earn_cfg` |  |
| 26743 | `_earn_key` | 🔌 مفتاح العملة بالدفتر: OKX باسم العملة وحده (كما كان) · غيرها «منصة\|عملة» |
| 26758 | `_eb_tick` | 🏦 ربح Earn الحقيقي يوماً بيوم: فرق «الربح المتجمّع» الذي تعيده OKX بين قراءة وأخرى (لكل محفظة · قسم  |
| 26823 | `_eb_day_close` | 🏦 نهاية اليوم: أول قراءة بعد منتصف الليل ⇒ إشعار واحد بربح Earn أمس (والشهر) · لا إشعار كل ساعة |
| 26851 | `_earn_wallets` | 🔌 v3.36.83: المحافظ التي تقرأ منصتُها Earn |
| 26879 | `_earn_rates_round` | 🏦 العائد السنوي الحقيقي لإقراض Earn المرن — من منصة كل عملة (OKX: رابطها العام lending-rate-history  |
| 26912 | `_earn_apr_check` | 🏦 عائد مرتفع: عملة تملكها وعائد إقراضها الحقيقي (على منصتها) ≥ حدك ⇒ إشعار مرة في اليوم لكل عملة ومن |
| 26944 | `_earn_coins` | 🏦 صفوف العملات (منصة × عملة) من هذه المحافظ + أخطاء القراءة + آخر قراءة + محافظ لا تقرأ منصتها Earn |
| 27005 | `_earn_wkey` | 🔑 أول أرقام مفتاح المحفظة (كما في الإعدادات) — فقط حين تتشارك محفظتان منصة واحدة |
| 27013 | `_earn_tiles` | 🏦 v3.36.84: خانة لكل محفظة — منصتها · اسمها · أول رقم مفتاحها حين تتشارك المنصة · ما في Earn · ربح ا |
| 27032 | `earn_view` | 🏦 كرت Earn: كل عملات Earn من كل المحافظ + ربح اليوم وأمس والشهر + الفتات (قراءة فقط) · |
| 27084 | `park_cfg` |  |
| 27133 | `_pk_bot_on` | بوت حقيقي على هذه المحفظة: نفس المنصة ونفس الحساب (🔌 بوت على منصة أخرى لا يحجز هنا شيئاً) |
| 27151 | `_pk_uid_round` | 🔑 رقم الحساب لكل مفتاح (مرة · قراءة فقط) — بوتات على مفتاح آخر لنفس الحساب تُحسب حاجتها |
| 27187 | `_pk_same` | نفس الحساب؟ نفس المفتاح أو نفس رقم الحساب · رقم مجهول لأحدهما ⇒ نعم (احتياط: حاجته تُحسب) |
| 27215 | `_pk_future` | 🅿️ ما سيصرفه البوت من رصيده الحر إذا تحرك السعر ضده 15% — {عملة: كمية} · تقدير يميل للزيادة · الأوام |
| 27306 | `_pk_needs` | 🅿️ حاجة البوتات في هذه المحفظة لكل عملة = ما تمسكه حراً (مطالباتها) + مشترياتها/مبيعاتها خلال تحرك 1 |
| 27390 | `park_bill_ours` | 🛡️ الرقابة تسأل: حركة الحساب هذه (تحويل) من الركن التلقائي؟ ⇒ تُعلَّم مستعملة |
| 27413 | `_park_cover` | 💵 مراقبة الدولار ترى نقصاً: الركن يعمل والدولار في Earn ⇒ يُسحب الآن (بدل وقف الشراء) · True = يغطي  |
| 27477 | `_pk_free` | (الحر، الكلي) لعملة بحساب التداول — الحر = الكلي − المحجوز بأوامر (OKX «0» كان يُقرأ كل الرصيد) |
| 27488 | `_pk_young` | 🆕 بوت بدأ للتو على هذه المحفظة (لا حالة بعد · أو أقل من نصف ساعة) ⇒ لا ركن الآن (يأخذ ما يحتاجه للبد |
| 27507 | `_pk_pulled` | ما سُحب لهذه العملة في آخر 6 ساعات (السوق ينزل ⇒ السحب الجاي يأخذ مثله — سحبات أقل) |
| 27585 | `_pk_step` | خطوة واحدة (أو اثنتان متتاليتان) من حركة محفوظة · الرد الضائع يُحسم من المنصة قبل أي إرسال ثانٍ · |
| 27596 | `_pk_step0` |  |
| 27733 | `_pk_advance` | انتهت خطوة بنجاح ⇒ التالية أو الإغلاق مع الإشعار |
| 27750 | `_pk_wallet` | 🅿️ قرار محفظة واحدة من الأرقام المقروءة أصلاً ⇒ حركة واحدة على الأكثر |
| 27851 | `park_tick` | 🅿️ جولة: الحركات المعلّقة أولاً (تكمل حتى لو انطفأ الركن) ⇒ ثم قرار كل محفظة |
| 27878 | `park_loop` |  |
| 27891 | `park_view` | 🅿️ للعرض: الإعدادات · كل عملة (حاجة البوتات · الحر · في Earn · المجموع · الحالة) · الحركات المعلّقة  |
| 27933 | `park_do` | 🅿️ الإعدادات · ▶️ استئناف عملة · ⏸️ إيقاف ركن عملة · ↩️ أرجع الكل الآن |
| 27997 | `earn_do` | 🏦 إعدادات كرت Earn · «🧹 صفّر الفتات» (بعد أن تبيعها بنفسك) — لا يرسل أي أمر |
| 28042 | `balances_once` |  |
| 28133 | `_px_ref` | 📉 v3.21.7: سعر المرجع لليوم لكل عملة = أول سعر شافته اللوحة اليوم (منتصف الليل بتوقيت السيرفر · أو أ |
| 28158 | `_px_ref_save` |  |
| 28170 | `_fx_coin` | 📉 v3.21.7: أثر السعر لعملة = الكمية الكلية × (السعر الحالي − سعر أول اليوم). المستقرة والصفرية بلا أ |
| 28185 | `_bot_fx` | 📉 v3.21.7: حسابات البوتات اللي مفاتيحها مو مضافة كمحفظة — عملة كل حساب تنحسب مرة وحدة (بوتين بنفس ال |
| 28215 | `balances_loop` |  |
| 28225 | `price_loop` |  |
| 28289 | `_demo_quiet` | 🧪 v3.36.59 (المالك 16-11: «ما اريد اشعارات لانه حساب ديمو»): داخل هذا السياق لا يخرج أي إشعار يخص بو |
| 28306 | `_tg_b` | 🧪 v3.36.59: إشعار يخص بوتاً — بوت الديمو بلا إشعار |
| 28313 | `_no_nan` | 🧹 v3.36.88: NaN/∞ ⇒ None (المتصفح يرفض الرد كله إن وُجد واحد) |
| 28324 | `tg_send` |  |
| 28376 | `tg_photo` | 🖼️ v3.23.3: صورة لتيليغرام (بطاقة الأرباح — بس لما تطلبها، فتنرسل حتى لو الإشعارات مكتومة). يرجع (نج |
| 28427 | `_appf_load` | (تحت القفل) الإشعارات المحفوظة — حتى التطبيق ياخذ اللي فاته بعد انقطاع أو إعادة تشغيل اللوحة. |
| 28435 | `_appd_load` |  |
| 28442 | `_appd_save` |  |
| 28448 | `app_devices` |  |
| 28454 | `_app_go` | وين يفتح الإشعار لما تضغطه: كرت البوت · المُراكِم · الرقابة · التقارير · اللوحة. |
| 28470 | `_app_short` | إشعار تيليغرام ⇒ نسخة مختصرة للموبايل: عنوان + سطر · نوعه (صفقة/تنبيه/معلومة) · ربحه بالدولار (للتجم |
| 28495 | `app_feed_push` | 📨 كل إشعار تيليغرام (بعد زر الكتم) ينضاف هنا مختصراً — بس لو في جهاز مربوط · نفس النص خلال 3 ساعات م |
| 28530 | `_wd_n` | 📱 v3.36.13: رقم الويدجت — بإشارته (اختياري) · خانتين فوق 10 وإلا أربع · وحدته ($ ملزوقة · العملة بمس |
| 28541 | `app_widget_view` | 📱 v3.36.13: ويدجت الشاشة الرئيسية (تطبيق 1.9) — للعرض فقط: ربح اليوم · هذا الشهر · الإجمالي · وكل بو |
| 28811 | `app_feed_wait` | ⏳ سحب طويل: الطلب ينتظر لحد ما يجي إشعار جديد (أو تخلص المهلة) — إشعار فوري بلا ما التطبيق يسأل كل ث |
| 28823 | `app_pair` | 🔗 ربط جهاز (من داخل اللوحة وإنت داخل): مفتاح عشوائي يرجع للتطبيق مرة وحدة · هنا ينحفظ مُجزّأ (sha256 |
| 28842 | `app_dev_auth` | مفتاح الجهاز ⇒ الجهاز (أو None). يفتح الإشعارات وتنزيل التطبيق فقط. |
| 28861 | `app_bio_set` | 🔐 v3.27.0: البصمة تفتح اللوحة بهالموبايل بدل كلمة السر — يتفعّل بس وإنت داخل بكلمة السر (كلمة السر ت |
| 28885 | `app_bio_reset_all` | 🔐 كلمة السر تغيّرت أو انشالت ⇒ كل موبايل يرجع يربط بصمته من جديد (أول ما تدخل بكلمة السر الجديدة) |
| 28899 | `app_bio_check` | 🔐 مفتاح الجهاز + مفتاح البصمة ⇒ الجهاز (أو None) |
| 28908 | `app_unpair` |  |
| 28924 | `app_apk` | التطبيق المدمج بهذي النسخة من اللوحة (APK موقّع) + معلوماته — للتنزيل والتحديث الذاتي. |
| 28947 | `_fate_text` | سطر سجل ⇒ (رسالة مصير أمر معلّق، دولارها) أو (None، 0). العملة تطلع برسالة التسليم (وين راحت وبأي مع |
| 28987 | `_fate_kind` |  |
| 28995 | `_fate_line` |  |
| 29003 | `_fate_flush` |  |
| 29014 | `_fate_batch` | 📨 سطور البوت الجديدة ⇒ رسائل: **رسالة وحدة لكل طلب حقن/سحب** (تطلع عند سطر الخلاصة، يعني بعد ما كل د |
| 29063 | `_release_msg` | 🔄 رسالة **وحدة** للإيقاف: من الجهتين — كم دولار وكم عملة انسحب (منشور بالمنصة ✅ مؤكد / ذاكرة / دفتر) |
| 29092 | `_tg_fate_events` | 📨 بعد إيقاف إعادة الاستثمار: كل أمر معلّق يجي مصيره (للذاكرة أو تنفيذ) ⇒ رسالة تگول شنو صار. |
| 29137 | `_px_s` | سعر للعرض بأرقامه المعنوية — العملة الرخيصة ما تصير 0.0000 والغالية ما تطلع بخانات زايدة. |
| 29151 | `_accx_ok` | نفس قيود المحرك وقت الاستئناف: شراء تحت «أدنى سعر» ما ينشرى (v3.21.1) · النطاق: ما يطلع برّا الحدّين |
| 29165 | `_accx_src` | 📦 مخزن الإيقاف {مفتاح: {target_price, locked_qty}} — ♾️ ➕ 🎚️ من accum_* · 🪜 v3.36.45 من خاناته: كل خ |
| 29203 | `_accx_levels` | الدرجات اللي **قطعها السعر** وهي بمخزن الإيقاف = اللي تتنفّذ بأمر واحد لو تستأنف هسه |
| 29217 | `_accx_afford` | 💵 v3.21.8 (ب٢٤): كم درجة من المقطوعة يغطيها دولارك الحر هسه — نفس حساب المحرك بالضبط (من الحافة · سع |
| 29235 | `_accx_snap` | 📦 v3.21.2: عدّاد الإيقاف للكرت والنافذة — **اللي قطعها السعر بس** (يبدي من صفر لحظة الإيقاف ويزيد كل |
| 29255 | `_accx_msg` | (رسالة تيليگرام، سطر مركز الإشعارات): كم أمر · معدل سعر الدرجات · الكمية والمبلغ · تقدير الاستئناف ا |
| 29299 | `_accx_state` |  |
| 29307 | `_accx_save` | يحفظ بس لو تغيّر — والبوتات المحذوفة (مجلدها راح) تنشال من الملف. |
| 29319 | `_accx_tick` | 📦 v3.21.1: إشعار **مرة وحدة** لكل درجة يعبرها السعر وإنت موقف — شراء تحت الأرضية / بيع فوق السقف: |
| 29367 | `_dash_event` |  |
| 29377 | `_ar_cnt` | العدد مع معدوده: 1 ⇒ مرة واحدة · 2 ⇒ مرتين · 3–10 ⇒ مرات · 11 فأكثر ⇒ مرة |
| 29383 | `_ar_mins` |  |
| 29390 | `_pair_stuck_tick` | 🔀 v3.36.92 (المالك 04-12: «انا اريد تفحص كل شيء حتى ما يضيع شي»): الرجل الثاني تأخّر 15 دقيقة ⇒ إشعا |
| 29418 | `notifier_loop` |  |
| 29605 | `ledger_loop` |  |
| 29633 | `_pw_hash` |  |
| 29638 | `_pw_verify` |  |
| 29645 | `auth_cfg` |  |
| 29649 | `auth_enabled` |  |
| 29652 | `_new_session` |  |
| 29661 | `_session_ok` |  |
| 29680 | `_brand_shadow` | 🌗 الخيال الطويل: n نسخة صلبة تنزل يمين-تحت (اتحادها بلا تراكم ⇒ بلا خطوط) وقناع يبهّته كل ما يبعد عن |
| 29693 | `brand_word_svg` | ✍️ «THE HOLY DASHBOARD» بالحروف الرفيعة + خيالها. full ⇒ مساحة الخيال داخل الصورة (للانميشن) · غيرها |
| 29716 | `brand_mark_svg` | 🕯️ الشعار: كل خط عنده اسمه (l1 l2 ساقين · b1 b2 جسمين · br الصاعد) حتى ينرسم/يتحرك بالتحميل. |
| 29727 | `brand_tile_svg` | 🔲 الشعار الرسمي: لوح فاتح محفور + الشعار بخيال طويل (نفس أيقونة أندرويد وويندوز) — خطوطه تنرسم بالان |
| 29744 | `brand_favicon_svg` | ⭐ أيقونة المتصفح (والنافذة بالبرنامج): الشعار على لوحه، مرسوم على شبكة البكسل حتى يبين واضح بالحجم ا |
| 29754 | `brand_ico` | ⭐ favicon.ico + أيقونة برنامج ويندوز (16…256 — الصغيرة مرسومة على البكسل). |
| 29768 | `brand_fill` | يبدّل علامات الهوية بالصفحة (مرة وحدة لكل نسخة — بـ`_page_cache`). |
| 29786 | `win_exe` |  |
| 29800 | `win_url_ok` | عنوان اللوحة اللي ينكتب بالبرنامج: http/https بس · بلا فراغات ولا رموز تحكم · ≤540 بايت. |
| 29808 | `win_exe_for` | نسخة البرنامج وبيها عنوان لوحتك + مفتاح الإشعارات (`عنوان \0 مفتاح \0` بالفتحة — باقي البرنامج نفسه با |
| 29823 | `win_pair` | 💻 v3.26.1: كل تنزيل للبرنامج من ⚙️ = حاسوب مربوط بالإشعارات (المفتاح ينكتب بالبرنامج · هنا sha256 بس |
| 29915 | `_login_page` | 🔒 صفحة الدخول بالشعار (تنبني مرة وحدة). |
| 29923 | `_page_cache` | 🗜️ صفحة اللوحة: تنبني وتنضغط مرة وحدة لكل نسخة — والبصمة (ETag) تخلي المتصفح يعيد استعمال نسخته. |
| 29987 | `sys_stats` |  |
| 30170 | `_note_rem_parse` | ⏰ الموعد من الصفحة (ملّي ثانية من ساعة الجهاز) ⇒ ثوانٍ · 0/فارغ = بلا تذكير · (None, سبب) لو غلط |
| 30188 | `notes_remind_tick` | ⏰ كل 20 ثانية: ملاحظة حان موعدها ⇒ تُعلَّم أولاً (لا تتكرر) ثم إشعار بعنوانها فقط · سطر 🔔 دائماً حتى |
| 30228 | `_note_px_parse` | 💲 «ذكّرني عند سعر»: العملة + السعر + الاتجاه (auto ⇒ من السعر الآن) ⇒ (dict أو None، سبب) |
| 30252 | `notes_px_tick` | 💲 كل 20 ثانية: ملاحظة سعرها وصل ⇒ تُعلَّم أولاً (لا تتكرر) ثم إشعار بعنوانها وسعر العملة فقط · 🔔 حتى |
| 30314 | `notes_remind_loop` |  |
| 30335 | `_font_label` |  |
| 30343 | `user_fonts` |  |
| 30368 | `user_font_path` |  |
| 30375 | `user_font_add` |  |
| 30398 | `user_font_del` |  |
| 30406 | `_overview_cached` | ⚡ لو أكثر من جهاز/تبويب يطلب الملخص بنفس الثانية ⇒ حساب واحد يخدم الكل (والأفعال تصفّره). |
| 30418 | `_client_ip` |  |
| 30421 | `_cookie_token` |  |
| 30429 | `_authed` |  |
| 30445 | `_send_login` |  |
| 30458 | `log_message` |  |
| 30461 | `_check_pin` |  |
| 30465 | `_gz_ok` |  |
| 30468 | `_json` |  |
| 30565 | `do_GET` |  |
| 30838 | `do_POST` |  |
| 30899 | `_do_POST_inner` |  |
| 42210 | `_eng_fp` | بصمة مستقرة: تطبّع نهايات الأسطر والمسافات الذيلية فلا تتأثر بطريقة كتابة الملف على القرص |
| 42220 | `_file_fp` |  |
| 46201 | `engine_for` |  |
| 46225 | `start_all_bots` | user=True: زر «تشغيل الكل» — بوت DCA خلّص «آخر دورة» يبدي دورة جديدة (مثل ▶️ بكرته) · |
| 46257 | `kill_all_bot_procs` | 💀 قتل قسري لكل عمليات البوتات تحت هذا الجذر — يمسح أي عملية يتيمة عالقة على المنفذ |
| 46307 | `stop_all_bots` |  |
| 46322 | `_write_state_flag` |  |
| 46333 | `_step_left_orders` | 🪜 v3.36.17 (F8): كم أمر للبوت (ببصمته) باقٍ مفتوحاً على المنصة · None = تعذّر السؤال (لا اتصال / لا  |
| 46348 | `delete_purge` | 💣 حذف نهائي: البوت الحي يلغي أوامره بنفسه؛ الميت تلغى أوامره من اللوحة (بصمته فقط) — ثم أرشفة |
| 46395 | `upgrade_engines` |  |
| 46431 | `_port_busy` |  |
| 46440 | `_kill_port_squatter` | يطفي أي محرك ماسك المنفذ: بأدب (die) أولاً، وإذا نسخة قديمة لا تعرفه → بالقوة عبر netstat/taskkill |
| 46471 | `_vtuple` | «3.36.91» ⇒ (3, 36, 91) · غير مقروء ⇒ () (يُعامل كأقدم) |
| 46479 | `_peer_get` | طلب محلي واحد للوحة الماسكة المنفذ ⇒ (رمز الرد, JSON) · لا رد ⇒ (0, {}) |
| 46488 | `_port_peer` | 🏷️ p190 (المالك 4-12: شغّل v3.36.93 فظهرت v3.36.91): من يمسك المنفذ؟ ⇒ ("take" \| "same" \| "other", ر |
| 46510 | `_in_temp` | 🗜️ p190: هذا الملف يعمل من مجلد المؤقتات (يحدث عند فتحه من داخل الملف المضغوط مباشرة) |
| 46521 | `_peer_note` | 🏷️ p190: نص «لوحة من مجلد آخر» (فصحى — يراه الزبون) · العاملة بهذه النسخة أو أحدث ⇒ "" (لا داعي) |
| 46534 | `_win_notice` | 🪟 p190: رسالة ويندوز قبل النافذة (python.exe يعمل بلا شاشة سوداء ⇒ لا أحد يرى print) · غير ويندوز ⇒  |
| 46547 | `_startup_peer` | 🏷️ p190: المنفذ مشغول عند التشغيل ⇒ True إذا استلمت هذه النسخة مكان العاملة (وإلا نافذة عليها كما كا |
| 46569 | `_block_forever` |  |
| 46575 | `main` |  |
| 46657 | `_boot_army` |  |
| 46684 | `_full_shutdown` |  |
| 46774 | `_open_app_window` | يفتح كروم/إيدج بوضع التطبيق (--app): نافذة نظيفة مستقلة، وإغلاقها يُنهي العملية فنراقبها |
| 46804 | `health_scan` | 🩺 فحص شامل — **قراءة فقط**، ولا يكتب ولا يلمس ملف بوت أبداً. |
| 46922 | `money_audit` | 🧾 تدقيق حركة الأموال — كل سنت: من وين جا · وين راح · وشنو معلّق. قراءة فقط. |
| 46934 | `chk` |  |
| 47047 | `_money_audit_md` | قسم التقرير التشخيصي: تدقيق حركة الأموال. |
| 47072 | `_diag_bot_checks` | 🧾 فحوص محسوبة لبوت — تنقرا بلا تشغيل شي (للتشخيص). |
| 47114 | `_diag_exchange` | 🔌 صورة المنصة لكل محفظة (قراءة فقط): الأوامر المفتوحة والأرصدة — **ولا حرف من المفاتيح**. |
| 47135 | `books_audit` | 🧮 v3.22.6: تدقيق الحسابات (قراءة فقط) — كل رقم مقابل مصدره، للتقرير التشخيصي. |
| 47223 | `_loss_audit` | 🧮 v3.25.4: سجل الخسائر — كل خروج بخسارة بسجلات البوتات (من بداية السجل) انقرا · ولا خسارة مكررة |
| 47251 | `books_audit_md` |  |
| 47290 | `diag_bundle` | 📦 حزمة تشخيص: تقرير md + json + بيانات كل بوت — **قراءة فقط**. |
| 47388 | `env_report` | 🩺 تقرير بيئة التشغيل — يُكتب عند كل إقلاع وعند أي فشل. |
| 47420 | `_write_env` |  |

## ١ · التقسيم العام للملف

| الأسطر | القسم |
|---|---|
| 1-105 | الرأس · الثوابت · المسارات · `APP_VERSION` · `FEE_RATE_DEFAULT` |
| 106-169 | أدوات ملفات آمنة (`load_json` المخزَّن · `save_json_atomic`) |
| 170-1003 | اكتشاف البوتات و**لقطة البوت** `bot_snapshot` ومشتقاتها |
| 1004-1594 | 🩺 الصحة · تدقيق السلّم · **التغطية** · حجب الأسرار |
| 1595-1949 | `export_md` — التقرير التشخيصي الكامل |
| 1950-2868 | 🪙 **المُراكِم بالكامل** (تسعير · شراء · بيع · تسوية · توزيع) |
| 2871-6580 | الواجهات المجمّعة: `overview` · `history_of` · `feed_all` · `series_of` |
| 6583-7273 | 🧰 المكتبات · **الإطلاق/الإيقاف** · الحارس (watchdog) |
| 7274-8428 | 💰 **سجل الأرباح** `Holy_Ledger` · التقارير · النسخ الاحتياطي · النبض |
| 8429-9047 | المعاينات · النشر · الاستنساخ · التعديل · الحذف |
| 9048-9193 | `control()` — كل أفعال البوت الواحد |
| 9194-9233 | الإعدادات (تيليگرام + المحافظ) |
| 9234-9621 | 📡 **طبقة OKX** (requests أولاً · عدة مضيفات) |
| 9623-9803 | ✈️ تيليگرام · `notifier_loop` · `ledger_loop` |
| 9804-9926 | 🔐 المصادقة + القفل التلقائي |
| 9910-10372 | `Handler` — خادم HTTP (كل المسارات) |
| 10374-15882 | 🎨 **الواجهة** `HTML_PAGE` (HTML + CSS + JS بسلسلة وحدة) |
| 15883-24947 | 🧬 **المحركات المضمّنة** B64 + بصماتها |
| 24948-25729 | التشغيل الجماعي · `main()` · الإقلاع |
| 25730-28093 | الإطفاء · 🩺 الفحص الشامل · 📦 حزمة التشخيص · تقرير البيئة |

**الإحصاء:** 158 دالة بايثون · صنفان (`_AuthMixin` 3570 · `Handler` 3599) · 66 متغيّراً عاماً · 159 دالة JS · 21 مساراً · 11 خيطاً خلفياً.

---

## ٢ · الملفات على القرص ومن يلمسها

| الملف | يُنشئه | يقرأه | يكتبه |
|---|---|---|---|
| `monitor_config.json` (`APP_CFG` · س42) | اللوحة | `app_cfg` 106 | `save_app_cfg` 109 |
| `dashboard_config.json` (`DASH_CFG` · س43) | اللوحة | `dash_cfg` 113 | `settings_save` · `savePw` |
| `Holy_Ledger.json` (`LEDGER` · س47) | اللوحة | `bot_snapshot` · `day_profit` · `global_daily` · `build_report` | `ledger_tick` 2252 · `reset_ledger_only` 2911 |
| `Holy_Profit.json` (`PROFIT_FILE` · v3.22.8) | `profit_tick` (أول تشغيل — يبدي من اليوم) | `flow_view` · `profit_audit` · `diag_bundle` | `profit_tick` (الباقي بعد المُراكِمات · باقي العملة · الطرح) · `profit_op` (الصناديق) — تحت `_PF_LOCK` |
| `<bot>/config.json` | `deploy` 2768 | كل مكان عبر `bot_dirs` 119 | `write_cfg_keys` 1896 · `edit_bot` 2841 |
| `<bot>/grid_state_<SYM>.json` | **المحرك** | `paths_of[0]` | 🔴 **المحرك فقط** (واللوحة تكتب أعلاماً محدودة) |
| `<bot>/dca_state_<SYM>.json` | **المحرك** | `paths_of[0]` | 🔴 المحرك |
| `<bot>/trade_history_<BASE>.json` | المحرك | `paths_of[1]` · `history_of` · `feed_all` | المحرك |
| `<bot>/log_main.txt` | المحرك | `paths_of[2]` · `_tail_reason` 1904 | المحرك |
| `<bot>/main.py` | `_drop_*`/`upgrade_engines` 7276 | `_file_fp` 6457 | اللوحة (من B64) |
| `<bot>/reinvest.py` | `_drop_reinvest` 2010 | `reinvest_snapshot` | اللوحة (من B64) |

**ملاحظة مفصلية:** دفتر إعادة الاستثمار **مو ملفاً مستقلاً** — يعيش داخل `grid_state` تحت مفتاح `reinvest`
(فيه `levels` و`orphan_usd`). يعني الدفتر ينجو من إعادة التشغيل تلقائياً لأن المحرك يحفظ حالته.

---

## ٣ · الذاكرة الحية (متغيّرات عامة)

| المتغيّر | السطر | المحتوى | من يملأه | من يقرأه |
|---|---|---|---|---|
| `PROCS` | 49 | عمليات البوتات | `launch` | `is_alive` · `watchdog_loop` |
| `TG_LAST` · `TG_MUTED` · `TG_DIAG` | 49-50 | كبح تكرار الإشعارات | `tg_send` | `tg_send` |
| `WD_HIST` · `WATCHDOG` | 49-51 | سجل الحارس | `watchdog_loop` | لوحة التحكم |
| `LOCK` | 52 | قفل الكتابة | كل الكتّاب | — |
| `BAL` | — | أرصدة المحافظ مفهرسة **بمجلد البوت** | `balances_loop` 3277 | `coverage_of` · `bot_snapshot` |
| `PX` | — | أسعار لحظية | `price_loop` 3287 | `bot_snapshot` · `_acc_price` |
| `_WALLET_IDS` | — | ترقيم المحافظ بمفتاح API | `wallet_id` 366 | الواجهة (`b.wid`) |
| `_FEE_CACHE` | — | عمولة OKX لكل (مفتاح+زوج) | `okx_fee_rate` 297 | `bot_snapshot` (`fee_src`) |
| `LAUNCH_ERR` | — | آخر خطأ إطلاق | `launch` | الكرت (`launch_err`) |

🔴 **الذاكرة تضيع بإعادة تشغيل اللوحة.** أي ميزة تعتمد عليها لازم يكون إلها مصدر على القرص.

---

## ٤ · الخيوط الخلفية (11) — من يلمس شنو

| الخيط | السطر | الدورة | يلمس |
|---|---|---|---|
| `notifier_loop` | 3371 | مستمر | يقرأ `trade_history` → تيليگرام |
| `watchdog_loop` | 2182 | مستمر | `launch` عند موت بوت (لو `auto_restart`) |
| `ledger_loop` | 3490 | مستمر | `ledger_tick` → `Holy_Ledger.json` |
| `reports_loop` | 2498 | يومي | `build_report` · `backup_states` · `_snap_yday` |
| `health_loop` | 2490 | ساعي | `health_alert_tick` |
| `heartbeat_loop` | 2485 | مستمر | `_hb_write` (لكشف الانقطاع) |
| `accum_loop` | 1673 | بعد منتصف الليل | `accum_tick` — **الوحيد اللي يشتري** |
| `balances_loop` | 3277 | مستمر | يملأ `BAL` من OKX |
| `price_loop` | 3287 | مستمر | يملأ `PX` |
| `serve_forever` | 7429 | — | HTTP |
| `_boot_army` | 7431 | مرة | إطلاق البوتات عند الإقلاع |

---

## ٥ · الواجهة الخلفية — المسارات والأفعال

### GET (س9927)
`/` · `/api/overview` 3673 · `/api/history` 3675 · `/api/feed` 3677 · `/api/series` 3679 ·
`/api/settings` 3681 · `/api/report` 3683 · `/api/export.zip` 3635 · `/api/export.md` 3654

### POST (س10003)
`/api/control` 3733 · `/api/deploy` 3819 · `/api/deploy_dca` 3821 · `/api/dca_preview` 3823 ·
`/api/accum` 3829 · `/api/okx_check` 3941 · `/api/systemd` 3977 · `/api/set_pw` 4024 ·
`/api/ledger_reset` 4043 · `/api/grid_range_preview` 4045 · `/api/settings` 4051 ·
`/api/wallet` 4053 · `/api/logout` 3696

### أفعال عامة داخل `/api/control` (بلا `dir`)
`tg_test` 3735 · `diag` 3738 · `refresh_bal` 3774 · `start_all` 3778 · `upgrade_engines` 3781 ·
`shutdown_beacon` 3783 · `die` 3789 · `mute` 3794 · `libs` 3797 · `watchdog` 3805 ·
`boot` 3808 · `shutdown_all` 3810 · `reset_ledger` 3812 · `send_report` 3814

### أفعال البوت الواحد → `control()` س9049
`start` 2990 · `stop` 2999 · `auto` 3003 · `guard` 3007 · **`reinvest` 3010** · `rebuild` 3039 ·
`buy_now` 3041 · `pause` 3051 · `resume` 3057 · `delete_purge` 3063 · `delete` 3065 ·
`edit` 3067 · `clone_info` 3072 · `pause_buy` · `pause_sell` · `accum_buy` · `accum_sell`

### أفعال المُراكِم → `/api/accum`
`list` · `save` 3832 · `delete` 3882 · `toggle` 3888 · `buy_now` 3902 ·
`sell_preview` 3920 · `sell` 3923 · `withdraw` 3926 · `run` 3929 · `preview` 3932

---

## ٦ · 🔴 نقاط الكتابة على OKX — الحصر الكامل

اللوحة **ما تضع ولا تلغي أي أمر جرد أبداً** (تعليق المؤلف س9235). الكتابة الوحيدة عبر `_okx_post` س9318:

| المستدعي | السطر | العملية |
|---|---|---|
| `acc_buy_now` | 1302 | شراء سوقي للمُراكِم |
| `acc_sell_now` | 1196 | بيع سوقي للعملة المتراكمة |
| `delete_purge` | 7244 | إلغاء أوامر **بوت ميت** ببصمته فقط |

كل ما عداها قراءة: `_okx_get` 3208 (أرصدة · عمولة · تسوية) · `_okx_pub` 3164 (أسعار · مواصفات).

**قاعدة لأي ميزة جديدة:** لا تضيف مستدعياً رابعاً لـ`_okx_post` بلا نقاش صريح.

**🔑 v3.22.7:** الموقّع (`_okx_get` · `_okx_post` · `_okx_get_on`) على `_OKX_SIGNED_HOSTS` = `www` · `aws` **بس** (العالمي — مثل البوتات) · `app.okx.com` = OKX الأمريكي ⇒ 50119 لمفاتيحك. الأمر ينرسل **مرة وحدة** (`_http_json(once=True)`) — الاستثناء الوحيد رفض 50119 الصريح ⇒ المضيف الثاني. ضياع الرد ⇒ البصمة `inflight` + `_okx_no_order` (تنمسح على 51603 بس).

---

## ٧ · 💰 مسار المال — السلسلة الكاملة

```
المحرك (main.py)
  └─ ينفّذ بيعاً → يحدّث total_profit داخل grid_state.json   [ربح إجمالي · مبالغ فيه]
        │
        ├─ reinvest.py (لو مفعّلة) يلتقط الفرق ويرجّع total_profit
        │     └─ يكتب الربح داخل state["reinvest"]["levels"][رقم الدرجة]
        │         (ربح داخلي — ولا رقم يتحرك باللوحة)
        │
        ▼
  اللوحة تقرأ grid_state
        │
        ├─ net_factor(b) س762  ← 🔴 تحويل الإجمالي لصافي بعد عمولة الجهتين
        │     المعامل = (خطوة − 2×عمولة − خطوة×عمولة) ÷ (خطوة × 0.999)
        │     0.6% → 0.7333    0.8% → 0.8000    التعادل = 0.160%
        │     يُستدعى عبر _safe(net_factor, …) بـ bot_snapshot س846
        │
        ├─ bot_snapshot س797 ينتج: profit (صافي) · profit_gross · net_f · today · rate_daily
        │
        ├─ ledger_tick س7275 → Holy_Ledger.json {مجلد البوت: {daily: {تاريخ: مبلغ}}}
        │     ← يستدعيه ledger_loop 3490 و reports_loop 2498
        │
        ├─ day_profit س2009 يقرأ الدفتر ← يستدعيه accum_tick · acc_alloc_summary
        │
        └─ accum_tick س2491 (مرة بعد منتصف الليل)
              ├─ pct    → «قيد الشراء» → acc_buy_now → OKX → «المتراكم»
              ├─ coin_pct → accum_coin_handoff س2611 ← العملة المحرَّرة من إعادة الاستثمار
              │              (مباشرة بمعدّلها المدموج — بلا شراء وبلا عمولة)
              └─ acc_alloc_summary س2779 يمنع أي تكرار أو ضياع
```

### بوابات المُراكِم بالترتيب (س2491)
1. `min_buy` — تحته الفلوس تنتظر بالمجمّع
2. داخل النطاق + مفعّل → يشتري
3. خارج النطاق أو موقوف → `_acc_move_to_reserve` س2471
4. خلل كهرباء/إنترنت/نافذة → يبقى بالمجمّع ويعيد المحاولة
5. `start` — لا يوزّع ربح يوم أسبق من إنشاء المُراكِم

---

## ٨ · مفردات الحالة والتهيئة (حرفياً كما بالكود)

### مفاتيح `grid_state` / `dca_state` اللي تقرأها اللوحة
```
limit_buys · limit_sells · virtual_buys · virtual_sells · accum_buys · accum_sells
total_profit · total_coin_profit · total_sold_qty · total_usdt · avg_price · target_price
current_price · ladder_base · buy_floor · sell_ceiling · pause_buy · pause_sell · paused
status · phase · filled · cycles_done · last_cycle · last_trade · pending_levels
active_sells · reinvest · _ri_seen
```

### مفاتيح `config.json` لكل بوت
```
symbol · bot_type · dca_type · is_demo · api_key · secret_key · passphrase · bot_id
grid_percentage · grid_pct · usd_value · min_price · lower_price · upper_price
forced_base_price · knife_guard · auto_restart · reinvest · fee_rate · exchange_orders
base_order_qty · avg_order_qty · first_deviation · step_multiplier · size_multiplier
max_safety_orders · take_profit_pct · cycle_wait_sec
```

### مفاتيح `monitor_config.json`
```
wallets · accumulators (كل مُراكِم: … · wid = محفظته — v3.22.9) · acc_window_h · tg_token · tg_chat_id
dash_pin · dash_port · pw_hash · lock_mins
```

🔒 المحفظة بـ`wallets`: `{name · api · sec · pass}` — بالسجلات والتقرير التشخيصي `_jr_clean` يحجب `_JR_SECRET` (جزء من الاسم) + `_JR_SECRET_EXACT` = `api` · `sec` (v3.22.7).

🔒 `SECRET_KEYS` س1559 — `_redact` س1561 يحجبها بكل تصدير: `api_key · secret_key · passphrase · pw_hash · token · chat_id · bot_token · tg_token · pin · dash_pin · password`

---

## ٩ · شجرة الاستدعاء للدوال الحرجة

> ⚠️ **انتبه:** الدوال الحسّاسة تُستدعى عبر الدرع `_safe(fn, …)` س946، فما تظهر بأي بحث نصي مباشر.

| الدالة | يستدعيها | تستدعي |
|---|---|---|
| `bot_snapshot` 376 | `overview` | `_dca_snapshot` · `_eng_old` · `first_seen_of` · `is_alive` · `pack_levels` · `paths_of` · و7 عبر `_safe` |
| `net_factor` 341 | `_safe` س846 **فقط** | — |
| `coverage_of` 669 | `_safe` س864 **فقط** | `load_json` · `paths_of` |
| `reinvest_snapshot` 189 | `_safe` س866 **فقط** | `_file_fp` · `_rung_key` |
| `okx_fee_rate` 297 | `_safe` س871 | `_okx_get` · `write_cfg_keys` |
| `wallet_id` 366 | `_safe` س865 | — |
| `health_of` 564 | `_safe` س862 | — |
| `ladder_audit` 626 | `_safe` س863 | — |
| `control` 2941 | `_do_POST_inner` | `launch` · `stop_bot` · `rebuild` · `edit_bot` · `delete_bot` · `delete_purge` · `tg_send` … |
| `launch` 2021 | `watchdog_loop` · `deploy` · `deploy_dca` · `edit_bot` · `rebuild` · `control` · `start_all_bots` · `upgrade_engines` | `bot_pids` · `kill_bot_pids` · `engine_for` · `_file_fp` · `_tail_reason` |
| `stop_bot` 2082 | `edit_bot` · `rebuild` · `delete_bot` · `shutdown_all` · `control` · `stop_all_bots` · `upgrade_engines` | `kill_external` · `write_cfg_keys` |
| `tg_send` 3338 | **21 مستدعياً** | `dash_cfg` |
| `accum_tick` 1450 | `accum_loop` | `day_profit` · `acc_buy_now` · `accum_coin_handoff` · `acc_in_window` … |
| `ledger_tick` 2252 | `ledger_loop` · `reports_loop` | `bot_dirs` · `save_json_atomic` |
| `load_json` 58 | **30 مستدعياً** | — |
| `save_json_atomic` 86 | **16 مستدعياً** | — |

**كل الكتابة على القرص تمر بـ`save_json_atomic` س86.** أي ميزة جديدة تستعمله — لا تكتب بـ`open()` مباشرة.

---

## ١٠ · 🎨 الواجهة (JS) — الخريطة

### الدورة الأساسية
`tick()` 6246 → `api('/api/overview')` → `syncCards` 4858 → `calcFund` 4845 → `buildCard` 4644 / `updCard` 4696 · `updTop` 4907
`pxLoop()` 6253 → تحديث الأسعار بلا إعادة رسم
`pollNotif()` 4617 → مركز الإشعارات الداخلي

### حقول الكرت (`data-k=`) وربطها بالخلفية
| الحقل | السطر | مصدره بالخلفية |
|---|---|---|
| `fund` / `fdrow` | 4663 | `calcFund` ← `vbuyCost` 4844 ← `b.ladder.vbuys` ← `pack_levels` 165 |
| `rirow` / `rinv` / `rilad` | — | `b.ri` ← `reinvest_snapshot` 189 |
| `balr` | — | `b.bal` ← `BAL` ← `balances_loop` 3277 |
| `exo` | — | عدادات أوامر المنصة من `balances_once` 3237 |
| `chips` | 4740+ | `alive` · `guard` · `ri` · `floor` · `ceil` · `eng_old` · `launch_err` |

### دوال الواجهة المفصلية
`walletKey` 4843 (تجميع بالمحفظة) · `vbuyCost` 4844 · `calcFund` 4845 · `sortBots` 4824 ·
`askReinvest` 5251 · `openReinvestLadder` 5274 · `gridLadder` 5412 · `gridDetails` 5369 ·
`renderAccum` 5544 · `accAlloc` 5745 · `accSell` 5770 · `showHealth` 6119 ·
`gridRangePreview` 6162 · `dcaPreview` 6023 · `openDeploy` 6214 · `runDiag` 5539

---

## ١١ · من يستهلك أي رقم (مرجع تقاطعي)

| الرقم | مصدره | مستهلكوه |
|---|---|---|
| `need_usdt` · `cov_usdt` | `coverage_of` 669 | التقرير 856 · 873 · 915 · الصحة 6146 · تيليگرام 7657 · التغطية الجماعية 7668 |
| `profit` (صافي) | `net_factor` × `total_profit` | الكرت · اليومي · السجل · تيليگرام · المُراكِم |
| `ri.usd` · `ri.coin` | `reinvest_snapshot` | صف إعادة الاستثمار · سلّم التفكيك · `accum_coin_handoff` |
| `fee` · `fee_src` | `okx_fee_rate` → `_FEE_CACHE` | `net_factor` · تحذير التعادل · التقرير |
| `age_days` | `first_seen_of` 526 | `rate_daily` (اليومي) · التقرير |
| `wid` | `wallet_id` 366 | `walletKey` بالواجهة → تجميع «تحتاج» |

🔴 **أي تعديل على `need_usdt` يحرّك ستة مواضع.** أضف مفاتيح جديدة بدل تغيير معناه.

---

## ١٢ · ⚠️ نقاط الاشتباك الخطرة

1. **المحركان المقدّسان** — جرد `2b3589ff9d` · DCA `3a062709a7`. أي ميزة **حول** المحرك، بملف لافّ أو باللوحة.
2. **`_safe()` س946** — يبلع الاستثناءات. أي دالة جديدة تمر بيه ما راح تعطي خطأ ظاهراً، تعطي قيمة افتراضية بصمت. **دقّق يدوياً.**
3. **`load_json` مخزَّن بالذاكرة** (س58) — يُعاد من الكاش ما دام mtime والحجم نفسهما. لو كتبت ملفاً بحجم متطابق بنفس الثانية، تقرأ القديم.
4. **`enforce_max_four` بالمحرك** يقصّ الذاكرة عند `cp×0.6 … cp×1.4` — أي رقم مبني على `virtual_*` مقطوع بنيوياً.
5. **`round(qty, 2)` بالمحرك** — يبعثر حجم الأمر على العملات الغالية ويصفّره على الأغلى.
6. **`exact_qty=None`** — حارس فعلي بالمحرك (سطور 348 · 357). لا يُلمس.
7. **`kill_external`** — المطابقة بـ`/proc/<pid>/cwd` مو بسطر الأمر. لا ترجع لـ`pkill -f`.
8. **الواجهة سلسلة نصية وحدة** (`HTML_PAGE` 4058-6277) — أي قوس أو backtick ناقص يكسر اللوحة كاملة بلا خطأ بايثون. **تحقّق دائماً بـ`py_compile` + فتح الصفحة.**
9. **المحركات B64** — تعديل أي محرك يعني إعادة توليد الـB64 وتحديث البصمة، ويعني إعادة تشغيل كل البوتات.
10. **`delete_purge` 7244** — المستدعي الوحيد لـ`_okx_post` اللي يلغي أوامر. خطر: يلغي ببصمة البوت.

---

## ١٣ · كيف تعيد توليد هذي الخارطة

```python
import ast, json
src = open('Holy_Dashboard.pyw', encoding='utf-8').read()
tree = ast.parse(src)
funcs = sorted((n.lineno, n.name, (ast.get_docstring(n) or '').split('\n')[0])
               for n in ast.walk(tree) if isinstance(n, ast.FunctionDef))
names = {n: l for l, n, _ in funcs}
calls = {}
for node in ast.walk(tree):
    if isinstance(node, ast.FunctionDef):
        s = set()
        for c in ast.walk(node):
            if isinstance(c, ast.Call):
                f = c.func
                if isinstance(f, ast.Name) and f.id in names and f.id != node.name: s.add(f.id)
                elif isinstance(f, ast.Attribute) and f.attr in names: s.add(f.attr)
        calls[node.name] = sorted(s)
rev = {}
for k, v in calls.items():
    for t in v: rev.setdefault(t, []).append(k)
```
ولا تنسَ `grep -on "_safe([a-z_]*"` — الاستدعاءات غير المباشرة ما تظهر بالشجرة.
