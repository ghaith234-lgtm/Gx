# 🗺️ خارطة الكود — v3.36.82
> `sha256 526877fb5292f…` · الفهرس الآلي وأرقام أسطر اللوحة بالأقسام أدناه **مولّدة لهذي البصمة** (أُعيد ترقيمها آلياً من v3.36.81 بمطابقة الأسطر — `devtests/tools/map_remap.py`، وأقسام 🪜 مع أسطر محركه) · أرقام أقسام `reinvest.py` تخص ملفه هو (ما تغيّر) · أقسام المحركات بأسطر ملفات المحرك.

## 💰🏦🅿️ v3.36.82 — كل المحفظة برقم واحد · كرت Earn · ⏰ ذكّرني · الركن التلقائي في Earn المرن
> `p159_wallet_total` — JS `wAll` 39332 · `wAllLine` (الرقم الكبير بـ💰 محفظتي = التداول + Earn المرن + الثابت + التمويل · سطر الأجزاء · «مجموع كل المحافظ») — عرض فقط.
> `p160_earn_card` — `EARN_BOOK_FILE` 25384 (`Holy_EarnBook.json`) · `earn_cfg` · `_eb_tick` 25452 (ربح اليوم = نمو `earnings` بين قراءتين لكل محفظة·قسم·عملة · النقص لا يُحسب · يناديه `_wallet_earn` 25293) · `_eb_day_close` 25505 (إشعار واحد بنهاية اليوم) · `_earn_rates_round` 25555 (العائد الحقيقي من `lending-rate-history` العام — `rate` بالرصيد هو أقل سعر إقراض) · `_earn_apr_check` 25588 (مرة باليوم لكل عملة) · `earn_view` 25618 (الكرت · الفتات الأخضر ≥ 1.5 × minSz و> 2$) · `earn_do` 26587 (الإعدادات · 🧹) · GET `/api/earn` 29085 · POST `/api/earn` 29309 · الزر `bEarn` 31614 · JS `openEarn` 39283 · `earnRow` 39303 · ⚙️ «🏦 Earn والركن التلقائي».
> `p161_note_remind` — `_note_rem_parse` 28668 · `notes_do` 28605 (`rem` · `rem_done`) · `notes_remind_tick` 28686 (العنوان فقط · 🔔 دائماً · `tg_send(nolog=True)` 26896) · `notes_remind_loop` (خيط 44717) · JS `noteRemIn` 35268.
> `p162_earn_park` (+ `p163`…`p166`) — `PARK_FILE` 25685 (`Holy_EarnPark.json`: coins · ops · ev · log · uid · scan) · `park_cfg` 25703 (متوقف افتراضياً · 20/10/30 · الحد 100$) · `_pk_uid_round` 25756 (رقم الحساب لكل مفتاح مرة) · `_pk_future` 25817 (شبكات: دولار تحت + عملات بيع فوق · DCA: ما بقي + دورة كاملة · الدوري · مسار القيمة) · `_pk_needs` 25908 (+ `_gd_free_claims` + المُراكِمات + `_cw_held`) · `park_bill_ours` 25985 (للرقابة) · `_park_cover` 26008 (لمراقبة الدولار 10558 · 11011) · `_pk_free` 26072 (الحر = الكلي − المحجوز) · `_pk_young` 26083 · `_pk_pulled` 26102 · `_pk_step0` 26191 (تحويل بـclientId · شراء/سحب Earn · الرد الضائع من `transfer-state` ثم رصيد التمويل · مهلة الإعادة `t_next`) · `_pk_advance` 26328 · `_pk_wallet` 26345 (القرار من `WDET`+`WEARN` · حركة وحدة لكل محفظة) · `park_tick` 26446 · `park_loop` (خيط 44718) · `park_view` 26486 · `park_do` 26523 · POST `/api/park` 29304 · الرقابة: الحركة معروفة 9519 · سطر «🅿️ ركن Earn» 9568 (`p165`: مرة وحدة) · JS `parkHtml` 39251.

## 🏦📝 v3.36.81 — المحفظة تقرأ Earn والتمويل · الكتم ينحفظ · 📝 الملاحظات
> `p156_wallet_earn` — `WEARN` 25278 · `_earn_px` 25283 · `_wallet_earn` 25293 (قراءة فقط GET: `/finance/savings/balance` · `/finance/staking-defi/orders-active` · `/asset/balances` · كل قسم وحده بقيمته وربحه المتجمّع وعائده · كل دقيقتين · `WEARN_FORCE` من 🔄) · `balances_once` 26626 يناديها لكل محفظة · `settings_payload` 24851 (`earn` تحت المحفظة) · JS `earnHtml` 39316 (تحت حساب التداول في 💰 محفظتي) — **لا يدخل رصيداً حراً لأي بوت ولا أي مجموع ربح ولا أي سطر سجل**.
> `p157_mute_saved` — `TG_MUTED` يُقرأ من `monitor_config.json` («tg_muted») بالسطر 200 · `act == "mute"` 29385 يحفظه · سطر ⚙️ «✈️ تنبيهات تيليغرام» يقول ما يشمله (كل البوتات واللوحة والتطبيق والإشارات والأسعار والسوق — عدا رسالة الاختبار وصورة البطاقة حين تطلبها).
> `p158_notes` — `NOTES_FILE` 28533 (`Holy_Notes.json`) · `NOTES_DIR` (`notes_img/`) · `notes_view` 28551 · `_note_img_put` 28568 (النوع بأول البايتات · الحجم · الاسم يصنعه الخادم) · `note_img_path` 28597 · `notes_do` 28605 (حفظ/تعديل · تثبيت · حذف مع الصور · صورة ملاحظة ثانية ما تنأخذ) · GET `/api/notes` و`/note_img/<اسم>` 29083 (بعد فحص الجلسة) · POST `/api/notes` 29314 (قبل سطر السجل — لا يُكتب بالسجلات) · الزر `bNotes` 31616 (بين 🛡️ و🗄️) · JS `openNotes` 35281 · `noteEdit` 35292 · `noteShrink` 35309 (تصغير ≤ 1600 بكسل JPEG بالصفحة).

## 🔢 v3.36.80 — «شبكة عملتين»: عدد المستويات فوق وتحت بيد المالك · يتوقف عند آخر مستوى تكفيه العملة أو حد المنصة
> `p155_pair_levels` — `_pair_args` 23408 (`up_max` / `dn_max` · الكميات اختيارية: فارغ = بلا حد) · `pair_plan` 23450 (فوق: حتى العدد · بقدر الكمية · ويتوقف حين يصغر المستوى عن 1.5 × أدنى حجم — **بلا رفض** · تحت: حتى العدد · بقدر الرئيسية · لا تصفير من فوق إلا بملاحظة · `notes` تقول أين يتوقف ولماذا) · `deploy_pair` 23606 (الحر لا يكفي ⇐ `short` 23625: يُعاد الحساب على الحر ويتوقف عند آخر مستوى يكفيه — كان يرفض · ولا مستوى ⇐ يرفض بالأرقام) · `redeploy_info` فرع «pair» 24178 (`up_max`/`dn_max`) · `openDeployPair` 38292 (حقلا «⬇️/⬆️ عدد المستويات (الأقصى)») · `paBody` 38324 · `paPlanHtml` 38335 (`.pa_note` 38340) · `TUT.grid_pair` 32355 (خطوة «عدد المستويات» + «هل فيه خسارة؟»).

## 🔀 v3.36.79 — «شبكة عملتين»: عملة رئيسية مثل الدولار وعملة ثانية تتداول على سعرها بها عبر USDT · محرك منفصل · البطاقة · الديمو برجلين
> **المحرك الجديد ملف منفصل** `devtests/pair/eng/main_pair.py` (`main.py` و`dca.py` ما تغيّروا) — مضمّن `_GRIDX_B64` 40881 · `GRIDX_SRC` 41057 · `engine_for` 42496 (grid_pair ⇒ main.py من GRIDX) · `_BOT_KINDS["grid_pair"]` (fam «pair» · cur «coin») · `_NONGRID`.
> `p146_pair_core` + `p147_pair_coinbooks` — `_pair_parts` 1265 · `_pair_coin_events` 1271 (معرّف `pair:<t×10>:<j>`) · `_pair_snapshot` 1283 (أقرب 30 مستوى لكل جهة · البيعات · `bf`/`sc`/`pb`/`ps` — p152) · `bot_snapshot` (اليوم من `daily` · حقل `pair`) · `_gd_free_claims` 8972 (الرئيسية · الثانية · USDT المحجوز · قبل الولادة من الإعداد) · `price_loop` 26855 (`PX[الزوج] = PX[الثانية] ÷ PX[الرئيسية]`) · `coin_ledger_tick` المصدر الرابع «pair» 13245 · `ledger_tick` يتخطاه (دفتر الدولار).
> `p148_pair_notices` — `notifier_loop` 27993 (رسالة لكل بيعة بالرئيسية عبر `last_trade.n`) · `reconcile` و`alltime_view` يتخطونه · `export_md` بالرئيسية · `_gone_archive`/`archive_view` ربحه عملة.
> `p149_pair_deploy` — `PAIR_MAX_LV`… 23402 · `_pair_args` 23408 · `_pair_min_step` 23445 (≈ 1.2%) · `pair_plan` 23450 (= معادلة `_born` بالمحرك · ربح الدورة بالعمولات الأربع وفرق السعر) · `_pair_taken` 23527 (واحد لكل زوج · الديمو منفصل) · `_pair_free` 23539 · `deploy_pair` 23606 · `/api/pair_plan` 29493 · `/api/deploy_pair` 29495.
> `p150_pair_usdhold` — `_gd_gather` 9127 (`pair_hold` تحت USDT) · `_cw_low` و`_tp_budget` يطرحونه (ولا بوت ياخذ دولاره).
> `p151_pair_form` — زر «🔀 شبكة عملتين» · `openDeployPair` 38292 · `paBody` 38324 · `paPlan` 38330 · `paPlanHtml` 38335 · `TUT.grid_pair` 32355 · `TUT_SETS.pair`.
> `p152_pair_card` — `pairMN` 32940 · `buildPairCard` 32945 · `updPairCard` 32989 · `pairPause` 33033 (الاستئناف يسأل أول) · `pairLevels` 33044 · `pairDetails` 33057 · `skKind` «pair» + فرع `skModel` 39048 · `cmpToday`/`cmpState` · القوائم (`CMP_T` · `CMP_RGB` · `BT_LBL` · `flIco` · `gtLabel` · `_FREE_T` · `_PV_TYPE_ALL` · `_WD_E` · `ico` · `_RD_FORM` «pair» + `redeploy_info` + `rdOpen`) · `_pv_cfg_txt` · خارج `calcFund` ومقارنة الدولار · `_control_do` 24485 (⏸/▶️ بالنسبة عبر `_pair_pause` 24219 · أزرار الشبكي مرفوضة) · `_pair_del_wait` 24252 + `delete_bot` 24275 + `delete_purge` 44513 (لا حذف وتبديله بالطريق).
> `p153_pair_demo` — `_DEMO_PAIR_TAIL` 7385 (`_PairPaper`: رجلان كلٌّ `_BtEx` نفسه بمحفظة مشتركة · `_pair_route` بالـinstId · `_pair_fakes` · `_feed_loop` للرجلين) · `demo_runner_src(pair)` 7660 · `_demo_write_runner(d, pair)` 7776 · `_launch_do` (المشغّل برجلين لـgrid_pair) · `_demo_bal` يتخطى محفظته · `deploy_demo_pair` 23559 · `paDemo` 38328.
> `p154_pair_nopending` — `balances_once` 26651 (لا سؤال عن أوامر «SOL-XRP» — لا زوج بالمنصة).

## 🎯 v3.36.78 — الإشارة الصحيحة (فحص 18): الساعة على الأربع التالية · الأربع ساعات ويّا 🤝 حال السوق · اليوم كما هو · 📏 مسار كل إشارة
> `p144_engine_options` (+ `p144_engine_v2.txt`) — `GP_P` (+ h · win · help · grade) · `GP_TPX` 21054 · `_GPdq` 21056 · `_gp_keys` 21133 (+ combo 2 الصارمة · «عضو + مساعد» st) · `_gp_outs` 21167 (h · «tp») · `_gp_pb` 21207 (العادي بالجهتين) · `_gp_states` 21215 (S-comp · S-brd · S-btc) · `_gp_svol` 21260 (S-vol) · `gp_walk` 21273 (h · win بنافذة للنتائج والعادي · combo · help + S · `path` · `U2`) · `_gp_path` 21412 · `gp_pathst` 21423 · `gp_pack` 21445 (+ «U2» · «px» · «px1») · `gp_build` 21530 (`_gp_states` للمساعدين) · `gp_now` 21563 (+ cdb · المساعدون بالحي).
> `p145_right_signal` — `GP_PF` 21055 (`1H` h 4 · `4H` help + combo 2 · `1D` كما هو) · `gp_build` (قاعدة كل إطار `pf`) · `gp_now` (قاعدة بناء الحزمة) · `gp_proven` 21645 (+ متوسط الحركة > 0 لمجاميع الجهة) · `gp_hz` 21654 (المدة بالكلام) · `_gp_pxln` 21662 (سطر المسار) · `_gp_facts` 21667 (المدة الحقيقية · المسار · الشرط) · `gp_coin_now` 21716 · `gp_view` 21734 (+ «hz» · «helpers» · أسماء المساعدين) · `GP_NM` 20355 (+ S-comp · S-brd · S-btc · S-vol) · `gpG` 34696 · `gpCell` 34698 (المسار تحت النسبة · ✅ بالشرط نفسه) · `gpDet` 34709 (⏳ المدة · 🤝) · `gpTab` 34725 (سطر شرح المدة) · `.gp-px` 31100 · `APP_VERSION` 3.36.78.
> الفحص: `devtests/t_groups.py` (36 — ⑰) · `ui_sig` (35 + 5) · `ci/sig_check18.py` (كل خيار على الأسعار الحقيقية — HANDOFF §٧ر١٦٥).

## 🧩 v3.36.77 — المؤشرات من جديد: مجاميع للعملة وللسوق · 🏦 بيانات العقود · 🇺🇸 كوينبيس · 💵 العملات المستقرة · 🗓️ الأخبار الأمريكية · 🧹 الجداول والميل انشالوا
> `p138_group_engine` — **🧩 المحرّك**: `GP_FR` 21048 · `GP_FRN` 21049 · `GP_HIST` 21050 (ساعة 2160 · 4 ساعات 3000 · يوم 2600) · `GP_MV` 21051 · `GP_BIGX` 21052 · `GP_P` 21053 (dmin 30 · lift 5% · gap 2% · cap 2 · combo) · `GP_SAY` 21057 (📲 للمجموعة المثبتة: ≥ العادي + 3% على 30) · `GP_ONE` 21058 · `GP_JOBS` 21059 (dir · big · rs) · `GP_GROUPS` 21064 (🪙 8 · 🌐 7: القسم · الأيقونة · الاسم · الشغل · ما يقوله الإشعار · fam/add/no · المستوى) · `GP_SECN` 21095 · `GP_MKTWIDE` 21096 · `GP_FILE` 21097 (`Holy_Groups.json`) · `GP_VER` 21098 · `_gp_codes` 21101 · `gp_members` 21112 · `_gp_fires` 21121 · `_gp_keys` 21133 (المؤشرات + التوليفات — نفسها للتاريخ وللحي) · `_gp_med` 21157 · `_gp_outs` 21167 (نتيجة كل شمعة لكل شغل) · `_gp_pb` 21207 (العادي) · `gp_walk` 21215 (بترتيب الزمن · الأبطال · ما كان سيصل) · `gp_score` 21433 · `gp_pack` 21445 · `_gp_surge` 21475 · `_gp_wide` 21484 (🌊 🚀 📊 🧭 على التاريخ أو آخر الشموع) · `gp_build` 21530 (البناء اليومي بالعامل) · `gp_now` 21563 (الفحص الحي).
> `p139_groups_wired` — `SG_N` 19336 (الساعة 2160) · `sg_scan_calc` 19830 (آخر الشموع · `_gp_wide` · `build` ⇒ `gp_build` · `gpn` ⇒ `gp_now`) · `sg_tick` 20268 (`_gp_need` · `Holy_Groups.json` · `st["gpn"]` · يمسح `Holy_Board.json`) · `GP_NM` 20355 (الأسماء المحايدة — بدل `SB_ROWS` · + P-fund) · `AN_TY` 20725 (بلا «tend») · `_an_facts` 20908 (بلا الميل) · `an_feed` 20987 (+ `_gp_facts` · `dup` لكل إشعار) · `AN_TY.update` 21600 (نوع `g_<المجموعة>` لكل مجموعة) · `GP_DUP` 21601 · `gp_load` 21605 · `_gp_need` 21617 · `gp_name` 21625 · `_gp_grp` 21635 · `_gp_best` 21639 · `gp_proven` 21645 · `_gp_facts` 21667 (النص · عملاتك بس · السوق · 📲 للمثبتة) · `gp_recs` 21706 (⚙️) · `gp_coin_now` 21716 (🔮) · `gp_view` 21734 (`/api/groups`) · `sg_view` 21765 (+ `gpr` · `frs`) · `fc_api` 18691 (`gp`) · **انشال:** `SB_*` · `_sb_*` · `sb_feed` · `sb_view` · `sb_off` · `/api/board` · `TD_P` · `td_walk` · `td_score` · `td_prep` · `td_pack`.
> `p140_groups_tab` — `.gp-secs` … 31096 (CSS بمتغيرات المظهر) · `GPV` 34690 · `gpLoad` · `gpSec` · `gpCoin` · `gpNm` · `gpG` · `gpRec` · `gpCell` 34698 · `gpNow` 34705 · `gpDet` 34709 · `gpCard` 34717 · `gpTab` 34725 (🪙 العملات · 🌐 السوق) · `sgCfg` 34788 (🔴 · 🪙 المجاميع بنسبها · 🪙 الحقائق · 🌐 المجاميع · 🌐 الحقائق) · `fcGp` 34869 (🔮 سطر 🧩) · **انشال:** `sbLoad` · `sbTable` · `sbRow` · `sbCell` · `fcTdTop` · `fcTd` وCSS `.sb-*` (بقى `.sb-tabs` · `.sb-top`).
> `p141_pro_no_lookahead` — `SG_PLAG` 19342 (قراءة العقود بعد يومها) · `_sg_ctx` (مفاتيح العقود + `SG_PLAG`).
> `p142_new_data` — `PRO_EVERY` (+ oi · top · fund · basis · cbp · stb) · `pro_tick` (كل عملات المجاميع) · `_pro_q` 16643 · `_pro_top_sig` 16649 · `_pro_fund_sig` 16655 · `_pro_basis_sig` 16661 · `_pro_oi_sig` 16667 · `_mkt_cbp_sig` 16679 · `_mkt_stb_sig` 16685 · `_SG_PSF` 16696 · `_SG_MSF` 16698 · `_sg_oi_px` 16701 · `_sg_mkt2` 16715 (العلاوة مقابل إغلاق OKX · المستقرة · مواعيد الأخبار) · `_sg_cal_ev` 16734 (M-cal) · `_pro_page` 16954 · `_pro_rubik` 16972 · `_pro_oi` 16999 · `_pro_top` 17004 · `_pro_fund` 17009 · `_pro_basis` 17038 · `_pro_cbp` 17070 · `_pro_stb` 17101 · `_SG_XNM` (+ P-oi · P-top · P-basis · M-cbp · M-stb · M-cal) · `_sg_mkt` (+ `cdb`) · `_an_newdata` 20767 (أسطر 📈) · `_cal_facts` 20803 (🗓️ قبل نص ساعة) · `AN_TY["cal"]` · `p143_version_words` — `APP_VERSION` 3.36.77 · نص التجربة و⚙️ واللوحة المصغرة.
> الفحص: `devtests/t_groups.py` (31) · `t_newdata.py` (19) · `t_market` (32) · `t_plain` (14) · `ui_sig` (35 + 5) · `ci/sig_check16.py` (المجاميع على الأسعار الحقيقية) · `ci/sig_check17.py` (البيانات الجديدة) — HANDOFF §٧ر١٦٤.

## 🔔 v3.36.76 — الإشعارات منظّمة · 🎯 الميل اليومي · 🔮 على نفس الأساس · 🧹 كود المحلل القديم انشال
> `p131_tendency_engine` — **🎯 الميل اليومي**: `TD_P` 21042 (dmin 50 · up 0.60 · dn 0.52 · dec 1.0 · cap 2 · k 1 · mv 0.002 — فحص 15 ثبّتها) · `_td_fires` 21101 (قاعدة الجداول: الجهتان معاً ⇒ لا شيء) · `_td_fam` · `td_walk` 21157 (بترتيب الزمن: سجل كل صف للعملات معاً · الأبطال بما عُرف وقتها · فجوة الأمان · بطلان من كل أسرة · ميل العملة وحكمه) · `td_score` 21433 · `td_prep` 21445 (كل عملة بكامل تاريخها اليومي — يستعمله ci/sig_check15.py) · `td_pack` 21475 · `sg_scan_calc` 19830 (اليومي بكامل تاريخه ⇒ «td»).
> `p132_grade_move` — `SB_MV` 20369 = 0.2% · `_sb_grade` 20526 (أصغر منها لا يُحسب) · `p133_poc_hourly` — `_an_levels` 20509 (`h1`: 720 شمعة ساعة · السعر النموذجي × الحجم · 40 خانة).
> `p134_notify_cards` — `AN_TY` 20725 (14 نوعاً: الأيقونة · الاسم · المجموعة urgent/coin/mkt · المستوى الافتراضي) · `AN_LV` · `AN_DUP` (bstorm 6 س · wave/surge 12 س) · `AN_COOL` 6 س · `_an_lv_cfg` 19958 (an_lv · القديم an_types) · `_an_mv`/`_an_mine_mv` 20893 · `_an_facts` 20908 (سطور البطاقات · 🎯 · 🪙 · 🔴 🌊 🚀 ⚡) · `an_feed` 20987 (`A["td"]` · سطر 🔮 الغد) · `_sg_deliver` 20109 (المستويات · الطارئ يوقف البطاقات · بطاقة لكل عملة · `st["cool"]` · الحد 12 · الهدوء) · `_sg_flush` 20179 · الصفحة: `sgCfg` 34788 (📲 · 👁 · ⛔ لكل نوع) · `anLog` 34782 (وصلك/بالنافذة/…) · `.an-ty`/`.an-seg`/`.an-tag` 31092.
> `p135_cleanup_catalog` — انشال: `sg_build` · `_sg_search` · `_sg_compass_hist` · `sg_catlist` · `sg_record` · `sg_rebuild` · `sg_est`/`sg_estimate` · `sg_fc` · `_sg_process` · `_sg_analyst` · `_sg_rec` … (39 دالة · 20 ثابتاً · 12 دالة صفحة) · `sg_cfg` 19965 (on · coins · cap 12 · quiet · ch · alv) · `sg_set` 20000 · `sg_view` 21765 · `sg_api` 21792 · `sg_tick` 20268 (بلا دليل · ينظّف بقايا الحالة وcatalog.json مرة).
> `p136_fc_same_basis` — `fc_api` 18691 (`an` · `rec` · `hz2` · `td`) · `fcTdTop` 34869 · `fcTd` 34874 · `fcRng` 34873 · `fcRender` 34877 · `.fc-tdt`/`.fc-td` 31093 · `p137_range_month` — `AN_HZ` 20742 (+ «1m» · «3m») · `AN_WIN` 20744 (90 شمعة) · `_an_range` 20749 · `_an_issue` 20875 (الشهر يوم 1 · الأشهر الثلاثة يناير/أبريل/يوليو/أكتوبر).
> الفحص: `devtests/t_tendency.py` (11) · `t_market` (33) · `t_board` (26) · `t_sigs` (26 — الحي فقط) · `ui_sig` (36 + 5) · `ci/sig_check15.py` (الميل والمدى — HANDOFF §٧ر١٦٣).

## 📈 v3.36.75 — السوق: الآن والمتوقع (المحلل من الصفر كخبير تداول · بعد فحصي 13 و14)
> `p130_market_now` — **🔎 الحاضر** (بعامل الفحص): `AN_TREND` 20444 · `_an_ema` 20447 · `_an_sd` · `_an_lr` · `_an_trend_seq` 20466 (صاعد/نازل/عرضي يتأكد بيومين) · `_an_since` · `_an_volstate` 20498 (تذبذب 30 يوم مقابل السنة: هادئ < 25 · هائج > 75) · `_an_levels` 20509 (قمم وقيعان 30 يوم + منطقة أكثر تداول) · `_an_rsi` · `_an_coin` 20558 (سطور العملة: الاتجاه · القصير · مقابل البيتكوين وترتيبها · التذبذب · الحجم ×24 ساعة/معدل 20 يوم · الدعم والمقاومة · السيولة · التشبّع) · `an_present` 20640 (السوق: البيتكوين · كم فوق متوسط 50 · موسم البيتكوين/البديلة · الحركة · المزاج · أكثر حركة) · `sg_scan_calc` 19830 يرجّع `"an"` (`an_scan`).
> **🔮 المدى وسجله**: `AN_TY` 20725 (العشرة: trend · rs · vol · lvl · out · ad للعملة · mtrend · storm · wave · fng للسوق) · `AN_FILE` (`Holy_Market.json`) · `AN_HZ` 20742 (4h ⇐ `c1`×√4 · 1d ⇐ `c4`×√6 · 1w ⇐ `c`×√7) · `AN_Z` 1.2816 · `_an_range` 20749 · `an_scan` 20831 · `_an_load` 20841 · `_an_grade` 20851 (بنهايته من إغلاقات الساعة · البيتكوين وحده `btc_*` · 3 أيام بلا شمعة ⇒ ينشال) · `_an_issue` 20875 (بإغلاق إطاره بس · 1w يوم الاثنين) · `_an_facts` 20893 (ما تغيّر · كل نوع بزره · الكسر من `lvd` = مستويات إغلاق أمس) · `an_feed` 20987 (يحفظ · يحكم · يصدر · `lvd` بإغلاق اليوم · مرة كل 20 ساعة) · `an_view` 21025 ⇐ `/api/market` 29033.
> **الجولة والتسليم**: `sg_tick` 20268 (`build_now = False` — الدليل القديم ما ينبني · `an_feed` بدل إشعارات المحلل) · `sg_cfg` 19965 (`cap` 12 داخلي · `sum` None · `atypes` من `an_types`) · `sg_set` 20000 (`atypes` + رسائل «📈 تنبيهات السوق») · `_sg_deliver` 20109 («📈 السوق — تنبيهات جديدة» · «🔕 وصلت حد تنبيهات السوق اليوم») · `_sg_flush` 20179 («🌙 تنبيهات السوق أثناء ساعات الهدوء»).
> **الصفحة**: `.an-card` 31086 (+ `.an-l` · `.an-rng` · `.an-rr` · `.an-mv`) · `openInd` 34669 («📈 السوق — الآن والمتوقع» · `now`⇒🪙 · `an`⇒🌐 · `cat`⇒📋) · `sgTab` 34679 · `ANV`/`ANO` 34754 · `anLoad` 34755 · `anLines` · `anRng` 34758 · `anHelp` 34761 · `anMkt` 34767 · `anCoin` 34774 · `anCoins` 34778 · `anLog` 34782 · `sgSet` 34787 · `sgCfg` 34788 (🪙 عملاتك · 🌐 السوق كله · العملات · الهدوء · القناة) · `sgRender` 34814 (🌐 · 🪙 · 📋 · 📜 · ⚙️) · `sgFcTop` 34819 («📈 السوق الآن» بـ🔮) · `sgFcAn`/`sgFc`/`fcAn` ترجّع فاضي · `sgMini` 34820 (لوحة الشريط) · `holyGoNow` 36416 (`sig` ⇒ 🪙) · انشالت: `sgAn` · `sgCatUI` · `sgCat` · `sgLog` · `sgEst` · `sgRecDl` · `sgRow` · `sgHead` · `SGCOMP` · **ميت للإصدار B**: `_sg_build` · `sg_catlist` · `sg_fc` · `/api/signals_cat`.
> الفحص: `devtests/t_market.py` (20) · `ui_sig` (انكتب من جديد — 35 + 5) · `ci/sig_check13.py` · `ci/sig_check14.py` (الدليل — HANDOFF §٧ر١٦٢).

## ⏳ v3.36.74 — وقف الشراء المؤقت: العدد يلحق السعر
> `p129_tp_follow` — `_tp_split` 10671 (الفايتة ≥ السعر · والتي تحته) · سجل الرقابة بـ`_cash_watch` 10975 (`n` الفايتة · `w` تنتظر · `k` يغطيه الدولار) · `_cw_card` 11104 (+`w`) · `_tp_open` 10922 (`na` · `nw` · `ka` · `kw` · الرسائل) · الصفحة: `accChipsOf` 32689 (⏳ و📦 من `accx` الحي للمؤقت) · `tempOpen` 32677 (الفايتة · والتي تنتظر).
> الفحص: `devtests/t_temp_follow.py` (♾️ ➕ 🎚️ بقصة SUI).

## 📋 v3.36.73 — جداول المؤشرات (السوق · كل عملة) · كل صف يتنبأ ويُحكم من الصفر
> `p127_board_engine` — الإطارات: `SG_BAR` 19332 (+ «1H» = `c1` · `SG_SEC`/`SG_LK`/`SG_HZ`/`SG_N` 720/`SG_MIN`/`SG_FN`/`SG_NST_AGE` بالساعة) · `_fc_cache` (خطوة الساعة) · `_sg_events`/`_sg_extra` بـ`dx` (لا `F-` على الساعة) · الفحص `sg_scan_calc` يحسب `SB_FR` ويرجّع «e1» 19873 (ما انطلق على الشمعة نفسها) + `_sb_surge`/`_sb_wide` · `sg_tick`: `due` بعلامتين (`b_` للجداول كل شمعة · `t_` للمحلل حين يجهز دليله — 20327) · `sb_feed` بعد كل فحص 20331 · المحلل يأخذ 4H و1D بس · الجلب الجزئي ما يمحو ⚠️.
> الجداول: `SB_FR` 20363 · `SB_FRN` · `SB_FILE` (`Holy_Board.json`) · `SB_MKT` «MKT» · `SB_ALL` «*» · `SB_MINN` 10 · `SB_ONE` · `SB_ROWS` 20371 (70 صفاً — الرقم ثابت · اسم محايد) · `SB_NUM`/`SB_NM` · `SB_COMBOS` 20449 (101+ — فاضية لحد فحص 13) · `_sb_load` 20453 · `_sb_surge` 20463 (🚀) · `_sb_wide` 20472 (🌊 الساعة · 📊 عدد العملات بتخلّف · 🧭 البوصلة) · `_sb_count` 20516 ([✅ · ❌ · أيام مختلفة · آخر يوم]) · `_sb_grade` 20526 (الشمعة الجاية من نفس الإطار · ما تحرك ⇒ ما ينحسب · قديم ينشال) · `_sb_fired` 20558 (المؤشرات + التوليفات: الاتفاق يبدأ الآن) · `sb_feed` 20581 · `sb_view` 20615 (`/api/board?s=` 29031) · `sb_off` 20639 (`act == "sb_off"` 29463) · قراءات جديدة بـ`_SG_XNM` 19464 (`W-surge` · `W-breadth` · `W-comp`).
> `p128_board_page` — تبويب «🎯 المؤشرات»: `SBV`/`SBS`/`SBSORT`/`SBO` 34690 · `sbLoad` 34691 (كل دقيقة) · `sbOff` · `sbSort` · `sbScore` 34697 (ويلسون لمن له ≥ 10) · `sbCell` 34699 · `sbRow` 34706 · `sbTable` 34712 (🌐 السوق + عملاتك · ⭐ · 🧪 قيد الاختبار · ⏸ موقوفة · «📊 اتجاه المؤشرات الآن» للعملة) · `sgInd` 34748 · CSS `.sb-*` 31095 · انشالت `sgIndCoin`/`sgIndRow`/`sgIndTen`.
> الفحص: `devtests/t_board.py` (26) · `ui_sig` (الجداول بالمتصفح) · `ci/sig_check13.py` (الجداول بالماضي · التوليفات · وقت التنبيه).

## 🖥️ v3.36.72 — ويدجت الحاسوب (نفس ويدجتي الموبايل) · برنامج ويندوز 2.1
> `p123_desktop_widgets` — `WIDGET_PAGE` 27235 (صفحة `/widget?k=bots|px` بلا بيانات: canvas ينقل `WidgetArt.render`/`renderPx` من التطبيق 2.3 · المفتاح من `#d=` ⇒ ترويسة `X-Holy-Device` لـ`/api/app/widget` · وإلا `/api/widget` بـ`X-Dash-Pin` · كل 60 ث · الضغط يفتح `holy_main`) · الطريق `/widget` 28969 (قبل حارس الدخول) · `/api/widget` 29027 (بعد الدخول والـPIN = `app_widget_view`) · الصفحة: `winWgSec` 36617 (💻 «🖥️ ويدجت سطح المكتب» / «🖥️ ويدجت لأي حاسوب») · `winHw` 36624 (`hw:bots` · `hw:px` · `hw:top` · `hw:state`) · `wgSync` 36625 · `wgPop` 36626.
> `p124_win_hello` · `p125_win_hello_diag` — `winHello` 36552 (يعاد بـ4.2 و8 ث بعد شاشة الافتتاح · «hello-fail …» يقول ليش · `#top .brand` · `#top`) · `p126_winold_21` — `winOldBar` 36572 (`cur<2`: التنزيل لبرنامج 1.x بس · 2.0 بلا WebView2 ⇒ نصّب WebView2).
> البرنامج المدمج: `WIN_EXE_CODE` 45501 = 6 · `WIN_EXE_NAME` 45502 = "2.1" (`windows/embed.py`) · المصدر `windows/holy_win.c` 2.1.0 (build 210): صنف «HolyWidget» (WS_POPUP|WS_THICKFRAME · أداة بلا شريط مهام · زوايا 20 · الحافة 7 · `wg_bots`/`wg_px`/`wg_bots_on`/`wg_px_on`/`wg_top` بـholy.ini · قائمة الأيقونة · `--widget=bots|px` · `ensure_env` بيئة WebView2 وحدة) · فحص ويندوز `ci/win_check.ps1` 7b.
> الفحص: `devtests/t_desktop_widget.py` (17) · `ci/sig_check12.py` يقارن الفلترين (النتائج بـHANDOFF §٧ر١٥٩).

## 🎯 v3.36.71 — المؤشرات بكلام واضح · تبويب واحد · إعداد واحد · 🔮 على نفس المؤشرات
> `p121_plain_indicators` — **الجدول الواحد**: `_SG_NM` 19349 (الأنظمة الـ36: اسم الصعود · اسم الهبوط · معنى كل جهة — الفني من `SYS`) · `_SG_XNM` 19423 (الباقي: الأسرة · الاسمين · المعنيين · الفني — العشرة `O-*` · `F-*` · `X-*` · `W-crash` · `M-*` · `P-*` · `P-fund` لـ🔮) · `SG_GRP` 19513 (7 أسر: المفتاح · الأيقونة · الاسم · ماذا تقيس) · `_sg_plain` 19538 (رمز ⇒ أسرة العرض · الاسمين · المعنيين · الفني — `P-*` ⇒ «pro») · `sg_plain_all` 19552 (للنافذة · محفوظ بـ`_SG["plain"]`) · `_sg_meta` يأخذ الأسماء من الجدول ⇒ `_sg_name` = الجدول بكل مكان.
> **إعداد واحد**: `SG_MINC` 19956 = 15 · `SG_RNDC` = True (ثابتين — `sg_cfg` 19965 يتجاهل `sg_min`/`sg_rnd` القديمة · `sg_set` و`_sg_cfg_merge` ما يقبلونها) · `sg_view` 21765 يرجّع `plain` + `grp` (قبل بناء السجل أيضاً) والإشارات المفردة النشطة كلها (+ 60 مجموعة) · بحث `sg_catlist` يلقى الفني والمعنى.
> **الصفحة**: التبويبات (`sgRender` 34814): 🧠 المحلل · 🎯 المؤشرات · 📚 المجموعات · 📜 السجل · ⚙️ الإشعارات — `sgIndLoad` 34680 (معدل العشرة `/api/indicators`) · `sgPl` 34682 · `sgIndAvg` 34683 («📊 اتجاه المؤشرات الآن» — وصف لا توقع) · `sgIndRow` 34688 (إشارة نشطة: الاسم · المعنى · «صدق … من …» · العشوائي · الفني صغير) · `sgIndTen` 34693 (أحد العشرة بحاله الآن) · `sgIndCoin` 34698 (البطاقة: المعدل · «نشطة الآن» · الأسر) · `sgInd` 34716 (التبويب · عملات العشرة تبين قبل السجل) · `sgCfg` 34813 (النسبة وحدها) · **انشالت**: `sgNow` · `sgCoin` · `indRender` · `indLoad` · `indTog` (أرقامها بالأقسام القديمة صارت تأشر للجديد) · `openSig('now')` ⇒ `ind`.
> `p122_fc_same_indicators` — `fc_api` 18691 يرجّع `plain` · `FCK` 34865 (مفاتيح 🔮 ⇒ رموز الجدول) · `fcPl` 34866 (اسم الحال · المعنى · الفني) · `fcAn` 34869 («🧠 المحلل (غداً / الشهر القادم)» أول «يوم» و«شهر») · «📊 ميل المؤشرات … وصف لا توقع».
> الفحص: `devtests/t_plain.py` (حارس القاعدة 16) · `ci/sig_check12.py` (المحلل يعيش بالماضي — النتائج بـHANDOFF §٧ر١٥٨).

## 🪙 v3.36.70 — ويدجت الأسعار (التطبيق 2.3)

> `p119_price_widget` — `app_widget_view` 27111 يرجّع «px» من `app_widget_px` 27209 (عملات الشريط · السعر `_wpx_s` 27167 · التغيّر · الخط 0…1000) · الخطوط بالخلفية `_wpx_refresh` 27185 (شموع 30m × 48 · كل 5 د `WPX_SP_EVERY`) · الصفحة: صف «🪙 ويدجت الأسعار» بلوحة 📱 + `appPinPrices` 36639 · `APP_APK_*` = 2.3 (الرمز 14) · التطبيق: `android/java/com/holy/dash/HolyPxWidget.java` · `WidgetArt.renderPx/badge/spark/speakPx` · `HolyWidget.any/draw` (smali) · `MainActivity$Bridge.pinPrices` · `build.py axml_add_receiver`. · `p120_price_widget_fill`: المربعات لحد 96 dp إذا العملات أقل من المكان (التطبيق وحده — نفس أسطر اللوحة).


## 🧠 v3.36.69 — المحلل: 📊 المؤشرات هي المحلل (🎯 بداخلها) · مجموعات متفقة مثبتة بالفترات الأربع · غداً والشهر القادم

> `p115_analyst_engine` — المدد `SG_HZ` 19334 (4 ساعات × 6 = غداً · يومي × 30 = الشهر القادم · `SG_HZW` · `SG_PMIN` · `SG_W`) · `SG_N` 19336 (اليومي 2600) · `_sg_sig` 19773 (تذبذب العملة قبل الدخول × √المدة ⇒ بُعد الهدف والوقف) · `_sg_out` 19791 (الحَكَم: الهدف قبل الوقف · الاثنين = خسارة · وإلا حركة السعر بعد العمولة) · `_sg_search` 19816 (جديد: اتفاق صارم بلا معاكس — 🌊 ليس «ضد» نفسه وقراءة السوق وحدها بلا فلتر · 4 فترات · `c4` = غلب العشوائي بكل فترة · `pp` لكل فترة · `nd` نوافذ مستقلة · لا 💎) · `_sg_backfill` 20214 (تاريخ أقدم مرة وحدة) من `_sg_refresh` 20233 · `sg_scan_calc` 19830 يحمل `s` و`m50`/`m200` · `_sg_grade` 20259 بالهدف/الوقف · `_sg_pass` 20028 يشترط `c4` · `SG_CAT_VER` 3.

> `p116_analyst_window` — `_sg_strict_on` 21788 (المجموعة شغّالة = كل إشاراتها بجهتها ولا معاكس) بـ`_sg_process` 20326 (والإطلاق edge بنفس القاعدة · `nowv` يحفظ `s`/`m50`/`m200` · `st["nst"]` حالات «الآن في السوق» `SG_NST` 21774) · `_sg_analyst` 21798 (الكلمة buy/buyc/wait/avoid/risk · `hz` غداً/الشهر: الاتجاه · الدقة · الهدف · الوقف · لماذا من `SG_WHY` · `nst` · الاتجاه) · `sg_view` 21765 (`an` لكل عملة · `mkt`) · الصفحة: `openInd` 34669 نافذة وحدة بستة تبويبات · `openSig` 34677 اسم بديل · `sgHz` 34817 · `sgAnCoin` 34821 · `sgAnMkt` 34827 · `sgAn` 34835 · `sgRender` 34814 (تبويب 📈 يحمّل `indLoad` داخل `#ind_body`) · لا 💎 بالواجهة.

> `p117_analyst_notify` — `_sg_tyk` 20096 (المفتاح: 🌊 😨 🗞️ بنوعها · العملة 🟢 buy / 🔴 sell بالجهة) · `_sg_why` 20101 · `_sg_block` 20111 (جديد: «🟢 دخول شراء — … · غداً» · تحليل لا أسعار ولا أسماء مؤشرات) · `_sg_nst_block` 20135 (🔎 حالة جديدة · مرة باليوم) · قراءة السوق غير المثبتة لا تصل (عدا 🌊) · `sg_record` 20147 + `_sg_mon` 20165 (الإجراء `sg_rec` · 3000 محكوم) · `sg_fc` 21813 (`an` لكل عملة بـ🔮) · الصفحة: `sgLog` 34766 (📅 الشهري · 📥) · `sgCfg` 34813 (🪙 عملاتك: 🟢 · 🔴 · 🔎 · 🌐 السوق) · `sgRecDl` 34840 (`holySave` ⇒ `holy_analyst_record.csv`) · `sgFcAn` 34821 (🧠 ملخص المحلل) · `sgMini` 34825.

> `p118_analyst_quiet` — `SG_NST_NOTE` (🔎 يُشعَر بس بـ`X-ad` و`P-tk`) بعد `SG_NST_AGE` · عناوين الرسائل بـ`_sg_deliver`/`_sg_flush` باسم المحلل.

## 🗑️ v3.36.68 — «📊 تنبيهات المؤشرات» القديمة أُزيلت · 🎯 المكان الوحيد

> `p114_remove_old_alerts` — كتلة القديمة (`ina_*` · `INA_*` · `mkt_scan` · `_mkt_rows/_at` · `MKT_REAL` · `_ina_rel/_levels/_lvtxt`) انقصّت ⇒ بقى بسطر 22018: `INA_SQ_MIN` + `_ina_sq` 22024 (الانضغاط بـ📊) + `MKT_COINS` (عملات القياس بـ🎯) · `indic_loop` و`fc_loop` بلا «أو التنبيهات» · `O-botv` (القاع المؤكد بالحجم) بـ`_sg_old` سطر 19606 + اسمه بـ`_SG_XNM` · 🌊 بـ`_sg_process`/`sg_estimate` بلا شرط القديمة · الصفحة: `pxaRender` 34665 (🔔 الأسعار + 🎯 بس) · بلا `inaPanel/inaSet/inaTest/INAV/INAO` · بلا أوامر `ina_set/ina_test` · `SG_CAT_VER` (نسخة الدليل: دليل أقدم بلا `O-botv` يُعاد بناؤه وحده · `cv` بالدليل).

## 🪙 v3.36.67 — عملات الإشارات بيد المالك

> `p113_signal_coins` — السيرفر: `sg_set` 20000 (عملة جديدة ⇒ جولة `sg_tick` بالخلفية · رسالة «🪙 أُضيفت …») · `sg_view` يرجّع `bad` (المنصة لا تعرفها) و`short` (تاريخ قصير) بسطر 21774 · الصفحة: قسم «🪙 عملات إشعاراتك» `#sg_coins` بسطر 34825 (عملاتك بـ✕ `.sg-cn` · «➕ أضف» `#sg_cadd` · «↩️ مثل الشريط» · عملات القياس مطوية `details`) · `sgCoinAdd` 34806 (الاسم ⇒ `-USDT` · رفض الغلط · ≤ 40) · `sgCoinTog` · CSS `.sg-add` `.sg-cn`.

## 🎯 v3.36.66 — الإشارات: كل المؤشرات وتركيباتها بسجلها · البوصلة · إشعارات بنسبتك · داخل 🔮

> `p112_signals` (+ `p112_signals_server.py` يحمل كود السيرفر) — **السيرفر** من سطر 18728: `_SG_LIB` 18728 = كتلة `ci/sig_check6.py` حرفياً (المؤشرات + الأنظمة الـ36 + `mirror` + `fwd` · `t_sigs` ① يتأكد) · الثوابت `SG_DIR` 19328 · `SG_MLAG` 19341 (تأخر النشر: الخوف والطمع 0 · VIX/الدولار/السندات/النبرة 1 · عدم اليقين 2 · المخاطر الجيوسياسية 8) · `_SG_NM` 19349 (أسماء الأنظمة بالعربي شراء/بيع) · `_SG_XNM` (القديمة · 🔮 · 🧲 · 💪 · 🌊 · 😨 · 🗞️ · 🏦).
> **الأحداث** (نفس `ci/sig_check7.py`): `_sg_lib` 19525 (مساحة أسماء خاصة) · `_sg_meta` 19537 · `_sg_type` 19570 (🧲/🔻 فيها X-ad · 📈/📉 كلها اتجاه+زخم · 🟢/🔴 · وحدها: 🌊 😨 🗞️) · `_sg_series` 19570 · `_sg_old` 19588 (📊 العشر + الحكم + 🟢 القاع) · `_sg_extra` 19614 (🔮 · 🧲 · 💪 · 😨🗞️ مؤخّرة · 🏦) · `_sg_events` 19683 (عملة · فريم ⇒ `{(رمز, جهة): [شموع ≥ t0]}`) · `_sg_mkt` 19708 · `_sg_crash` 19756 (🌊 ≥ 30% من ≥ 10 عملات z ≤ −2.5).
> **الدليل** (عامل منفصل · بلا شبكة): `_sg_search` 19816 (كل إشارة وحدها + شعاع 2…6 مثل `ci/sig_check9.py` · تعلّم 60% · اختبار 40% · 💎 6–30 حالة ≥ 75%) · `_sg_compass_states` 19791 (منعّمة 3 أيام) · `_sg_compass_hist` 19826 · `sg_build` 19830 ⇒ `_signals/catalog.json` · `sg_scan_calc` 19830 (آخر شمعة: الشغّالة الآن والسابقة + 🌊) · `sg_child` 19887 (بعملية: كل دوال الجلب والإرسال معطّلة · `nice`) · `_sg_spawn` 19907 (`--holy-sig` · خيط في البرنامج المجمّع أو `HOLY_SIG_THREAD=1`) · المدخل `"--holy-sig"` بسطر 45513.
> **الإعدادات والسجل**: `sg_cfg` 19965 (`sg_on/thr/min/rnd/rare/rmin/types/fr/coins/cap/quiet/sum/ch` بـ`Holy_Settings`) · `_sg_universe` 19984 (عملاتك + الشريط + `MKT_COINS` ⇒ ≤ 34) · `_sg_cat` 20000 · `_sg_rec` 20014 (الاختبار + الحي · 💎 كل التاريخ) · `_sg_pass` 20028 · `sg_estimate` 20045 (إشعارات بالأسبوع: مجموعات عملة·نوع·شمعة من أحداث الاختبار) · `sg_set` 20000.
> **النصوص والإرسال**: `_sg_ar` 20052 (العدد ومعدوده) · `_sg_wlb` 20059 (حد ويلسون الأدنى — ترتيب «الأصدق» و«أقواها») · `_sg_mktwide` 20070 / `_sg_days` (قراءة للسوق كله ⇒ «اختبارها في N أيام مختلفة» من `nd` · `_sg_dtxt` الأيام بالكلام · `_sg_rec` يرجّع `d` = الحالات المستقلة: أيام مختلفة لا عملات · `_sg_pass` يقارن «أقل عدد» بها) · `_sg_chunks` 20070 (تيليغرام ≤ 3800 حرف) · `_sg_block` 20111 (إشعار عملة لنوع) · `_sg_tg` 20084 (تيليغرام/التطبيق قناة `ind` تفتح `sig` · الكتم) · `_sg_deliver` 20109 (رسالة للجولة · الحد اليومي · 🌙 الهدوء · 🗓️ الملخص) · `_sg_flush` 20179 · `_sg_compass` 20193 · `_sg_comp_block` 20213 · `_sg_refresh` 20233 (`_fc_cache` بملف `_signals/candles.json` · 4400/1100) · `_sg_grade` 20259 (السجل الحي بعد 18/7 شموع صافي بعد 0.2%) · `_sg_res_block` 20306 · `_sg_process` 20326 (أُطلقت = كلها شغّالة الآن ولم تكن كلها في السابقة · مرة كل LK · لا تكرار يوم/3 أيام إلا +10 نقاط) · `_sg_mkt_block` 20417 (🌊 لا يتكرر إذا «📊 تنبيهات المؤشرات» مفعّلة) · `_sg_cidx` 20259 · `sg_tick` 20268 · `sg_loop` 21750 (كل 5 د · الخيط بسطر 44726).
> **العرض**: `sg_view` 21765 · `sg_catlist` 21781 · `sg_test` 21781 · `sg_rebuild` 21792 · `sg_api` 21792 · `sg_fc` 21813 (🔮) · `_sg_cfg_merge` 21831 · `sg_est` 21852 · المسارات `/api/signals` و`/api/signals_cat` بسطر 29029 · أوامر `sg_set/sg_est/sg_test/sg_rebuild` بسطر 29461.
> **الصفحة**: `openSig` 34468 (`<h2>🎯 الإشارات …` · 4 تبويبات) · `sgRow` 34682 · `sgHead` 34686 (🧭 + 60 يوماً) · `sgCoin` 34682 · `sgNow` 34715 · `sgCatUI` 34752 · `sgCat` 34763 · `sgLog` 34766 · `sgEst` 34776 (المؤشر ⇒ التقدير حياً) · `sgCfg` 34813 · `sgRender` 34814 · `sgFcTop` 34819 / `sgFc` 34593 (🔮 فوق النافذة وعلى كل عملة بسطر 34884) · `sgMini` 34597 (إعدادات الشريط) · ⚙️ صف «الإشارات وإشعاراتها» بسطر 34514 · `holyGoNow` `sig` بسطر 36428 · CSS `.sg-*` بسطر 31105.
> **الملفات**: `_signals/candles.json` (شموع عامة) · `_signals/catalog.json` (الدليل) · `_signals/job_*` (العامل) · `Holy_Signals.json` (الحي: `pend` · `rec` · `now` · `sent` · `log` · `comp`) — بلا مفاتيح · الفحوص `t_sigs` (59) · `ui_sig` (22+3) · CI `ci/sig_dash_check.py`.

## ♻️ v3.36.65 — البوت المحذوف يرجع بنموذج نشره معبّأ

> `p111_redeploy` — السيرفر: `_RD_FORM` + `redeploy_info` بسطر 24127 (قراءة فقط: الإعداد المؤرشف ⇒ حقول نموذج النشر · المحفظة باسمها · الديمو بأرصدة بدايته · بلا مفاتيح) · المسار `/api/archive_redeploy` بسطر 29145 · `_delete_bot_do` يرجّع `arch`/`sym` (سطر 24315) · الصفحة: `rdSet` 31825 · `rdOffer` 31829 (بعد 🗑/💣 من `ctl` 31868) · `rdOpen` 31833 (النموذج الصحيح يتعبّى بأزراره) · زر الأرشيف بسطر 35351 · `.rdnote` · نموذج 🪜 `demoFld('st',!!pre.demo)`.

## 🔒 v3.36.64 — الكرت المقفل ينفتح من سطره المختصر · 📉 زر «DCA»

> `p108_lock_compact` — مستمع قفل البطاقات (الالتقاط) بسطر 39152: `if(e.target.closest('.lkbtn,.cmini'))return;` (السطر يفتح ويسد بلا فتح القفل ولا تجديد دقيقته) · CSS بسطر 30369 (`.card.lk button:not(.lkbtn):not(.cmini)` · `.card.lk>.cmini .cm-sym::after{content:" 🔒"}`) · `p109_dca_label` — زر الشريط بسطر 31599: «📉 DCA» (كان «📉 نشر DCA»). · `p110_compact_cancel` — نهاية حركة `cmpToggle` (`fin`): `finish` · `cancel` من برّا · مؤقّت `el._cmT` (340+400ms) — أول وحدة تكمّل.

## 📏 v3.36.63 — الكروت المختصرة

> `p107_compact_cards` — صفحة بس · CSS بسطر 30375 (`.card>.cmini{display:none}` · `.card.cmp:not(.cmpo)>:not(.cmini){display:none}` · `.card.cmp{content-visibility:visible}` · `.card.cmp:not(.cmpo){align-self:start}` · `.cmini` · `.cm-*`) · مفتاح ⚙️ بسطر 34496 (`T('📏','الكروت المختصرة','uiCmpToggle()','bCmp',…)` تحت «🃏 شكل البطاقات») · النداء بـ`syncCards` (31881 `cmpApply(el,cmpBot(b),b)`) وبـ`renderAccum` (31882 `cmpApply(el,cmpAcc(a),a)`).

| السطر | الدالة | الوصف |
|---|---|---|
| 28878 | `uiCmp` | 📏 المختصر مشغّل لهذا الجهاز؟ (`dash_cmp=on`) |
| 28879 | `cmpAll` | يطبّق السطر على كل الكروت (`CARDS` + `ACARDS`) |
| 28881 | `uiCmpToggle` | مفتاح ⚙️: يقلب · يسد كل المفتوح · يعيد ⚙️ · توست |
| 28884 | `CMP_T` · `CMP_RGB` | اسم النوع ولونه (خط السطر — `--cm-rgb`؛ `--k-rgb` موجود بس مع الأشكال) |
| 28888 | `cmpType` | نوع البوت بالسطر (⚡ DCA+ بيعي/شرائي من `b.dca.plus`) |
| 28889 | `cmpState` | الحالة ولونها: متوقف · ⏳ مؤقت (`cashw.tp`) · 🚨 (`health.state=bad`) · ⏸ موقوف الشراء · نشط |
| 28895 | `cmpToday` | ربح اليوم بوحدته (`b.today`: العملة لـ`dca` و`rec_sell` · $ للباقي) |
| 28898 | `cmpBot` | نموذج سطر البوت (🧪 للديمو · السعر `JPX`→`cp`→`rec.cp`→`dca.cp`) |
| 28901 | `cmpAcc` | نموذج سطر 🏦 المراكم: يجمع/موقوف/⏸ خارج النطاق/🚨 فشل الشراء · «الربح» = `pl` (+`pl_pct`) أو «المخزون» قبل أول عملة |
| 28907 | `cmpApply` | يبني السطر `button.cmini` أول ابن (أيقونة العملة نسخة) ويحدّثه · `cmp`/`cmpo` حسب المفتاح و`_cmO` |
| 28927 | `cmpMotion` | الحركة؟ لا بـ⚡ الخفيف ولا بـ«تقليل الحركة» (إلا `hwForce`) |
| 28929 | `cmpToggle` | فتح/سد بحركة ارتفاع `el.animate` 340ms (القياس بنفس الإطار) · ضغطة أثناء السد ⇒ يفتح (`_cmC`) · `cmpa` = overflow hidden |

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
| 19317 | `compute_dca_table` | يرفض فوق الحد · ولا قسمة على صفر (سعر خروج صفر) |
| 19387 | `grid_up_calc` | نسبة أصغر من أن تُحسب ⇒ رسالة |
| 23793 | `_do_POST_inner` | جسم JSON مو كائن ⇒ 400 · `value` مو كائن ⇒ فارغ · `dir` نص · `shutdown_beacon` انشال |
| 21893 | `app_pair` | رقم نسخة التطبيق يُقرأ بأمان |

## 🔌📦 v3.36.49 — أسطر الانقطاع تبقى بملف البوت ولا تُعرض · «📦 شراء N» انفحص

> `p81_hide_cut_lines` · الفحوص `t_hide_cut` · `t_plus_count` · HANDOFF §٧ر١٣٦

| السطر | الدالة | الدور |
|---|---|---|
| 6702–6711 | `_CUT_RE` · `_cut_line(e)` | سطر عن انقطاع الاتصال/الكهرباء ⇒ لا يُعرض (يبقى بالملف) |
| 6713 | `history_of` | 📜 نافذة سجل البوت بلا أسطر الانقطاع |
| 6726 | `feed_all` | 🔔 مركز الإشعارات بلاها |
| 873 | `bot_snapshot` | `last_event` = أحدث سطر عادي |
| 360 · 419 | `journal_ingest_bots` · `journal_query` | السجلات المفصّلة: ما تنسخ · ولا تعرض المنسوخ قبل |
| 22264 · 22296 | `_accx_levels` · `_accx_snap` | «📦 شراء N ≈ $X» = مستويات `accum_buys` اللي قطعها السعر بأسعارها (`t_plus_count` يتأكد) |

## 📖🔌 v3.36.48 — زر الشرح بجانب ✕ · 🧮 مثال بالأرقام بدل المتحرك · كتابة أكثر · ولا ذكر لانقطاع الكهرباء أو الإنترنت

> `p80_tutorial_text` · الفحص `ui_tut` (انعاد) · HANDOFF §٧ر١٣٥

| السطر | الدالة | الدور |
|---|---|---|
| 27881–28064 | `TUT_BTN` · `TUT_NUM` · `TUT` (لكل بوت: `t` · `idea` · `steps` · **`ex`** · `btns` · `faq`) · `TUT_FAQ` (12) | محتوى الشرح — بلا ذكر انقطاع |
| 28065 | `openTutKind(kind, back)` | الأقسام: الفكرة · خطوة بخطوة · 🧮 مثال بالأرقام · أزرار البطاقة · أرقامها · أسئلة وأجوبة (المثال المتحرك وكوده انشالوا) |
| 28084–28093 | `TUT_SETS` · `TUT_SEL` · **`TUT_LBL`** · **`tutX(set)`** · `tutQ` · `tutTab` · `tutBack` | زر «📖 شرح …» القصير بشريط العنوان · النافذة بتبويباتها · الرجوع |
| 33712 · 33342 · 29603 · 33648 · 29162 | `openDeploy` · `openDeployDca` · `openDeployRec` · `openDeployStep` · `openDeployVa` | `<h2 class="tuth"><span>العنوان</span>${tutX(…)}</h2>` — الزر جنب ✕ |
| 24646–24651 | CSS `h2.tuth` · `.tutx` · `.tutex` | العنوان flex · الزر بارتفاع ✕ · صندوق المثال |

## 📖 v3.36.47 — الشرح داخل نماذج النشر: زر واحد بكل نموذج ⇐ نافذة بتبويب لكل بوت · شيلنا 📖 البطاقة

> `p78_tutorial_deploy` + `p79_tutorial_one_button` · الفحص `ui_tut` (انعاد) · HANDOFF §٧ر١٣٤

| السطر | الدالة | الدور |
|---|---|---|
| 28026 | `openTutKind(kind, back)` | نافذة شرح النوع (كانت `openTut(dir)` من البطاقة) · من النموذج: تبويبات `.tuttabs` لبوتاته + «↩️ رجوع إلى النموذج» · الشرح بـ`.hwb.tuthwb` جنب النموذج المخفي |
| 28114–28122 | `TUT_SETS` · `TUT_SEL` · `TUT_STASH`/`TUT_SET` · `tutQ(ev, set)` · `tutTab` · `tutBack` | بوتات كل نموذج · النوع المختار يفتح أول · النموذج يختفي بمكانه (`display:none`) · الرجوع يرجّعه باللي انكتب وبمكان التمرير |
| 33745 · 33373 · 29633 · 33680 · 29191 | `openDeploy` · `openDeployDca` · `openDeployRec` · `openDeployStep` · `openDeployVa` | زر واحد «📖 شرح …» (`.tutrow .tutone`) تحت العنوان |
| 24644–24649 | CSS `.tutone` · `.tuttabs` · `.tutrow` · `.tutbk` | ألوان المظهر بس |

## 🧪📖 v3.36.46 — الديمو بالمحرك الحقيقي (منصة وهمية بسعر OKX الحي) · زر التعليم بكل بطاقة

> `p75_demo_core` · `p76_demo_ui` · `p77_tutorial` · الفحوص `t_demo` (`--kind=` · `--ri`) · `ui_demo` · `ui_tut` · HANDOFF §٧ر١٣٣

| السطر | الدالة | الدور |
|---|---|---|
| 6897 | `DEMO_RUNNER` · `DEMO_WALLET` · `_DEMO_HEAD` · `_DEMO_TAIL` | مشغّل الديمو `holy_demo.py`: المنصة الوهمية (`_Paper(_BtEx)` · المحفظة · السعر الحي · `HOLY_DEMO_FEED` للفحوص) وتشغيل المحرك الحقيقي |
| 7105 | `demo_runner_src` | يجمع المشغّل من مصدر اللوحة نفسه (`ast`: `_bt_dec` · `_bt_on` · `_bt_num` · `_BtEx` · `_BtResp` · `_bt_mod` · `_bt_route` · `_bt_fakes`) |
| 7143 | `deploy_demo` | الإعداد من دالة النشر نفسها بعملية منفصلة (`--holy-demo-cfg`) · المجلد · المحرك · المحفظة الوهمية · التشغيل |
| 7200 · 7223 | `_demo_bal` · `_demo_cfg_child` | رصيد بطاقة الديمو وأوامرها من المحفظة الوهمية · العملية المنفصلة (بلا شبكة) |
| 7235 | `launch` | الديمو ⇒ `holy_demo.py <script> <engine>` |
| 20519 | `balances_once` | الديمو ⇒ `_demo_bal` |
| 27863 · 27870 | `demoFld` · `demoMark` (`demoTgl` · `demoVal`) | «🧪 ديمو» بالنماذج الخمسة · علامة الكرت وإطاره |
| 27881–28064 | `TUT_BTN` · `TUT_NUM` · `TUT` · `TUT_FAQ` · `openTutKind` (كانت `openTut`) · `tutInit` · `tutStep` · `tutDraw` | 📖 التعليم: النافذة والمحتوى والمثال المتحرك لكل نوع (`tutMark` انشالت بـv3.36.47) |
| 28121 | `syncCards` | الحقيقية أولاً · خط `#demoSep` · الديمو · `demoMark` |

## ♾️🪜 v3.36.45 — ♾️ تصليحات البلس نفسها (بموافقة المالك) · 🪜 عدّاد الإيقاف من الخانات · 🔕 سطر «أُوقف» الكاذب

> المحرك ♾️ `p72_main_cash` (`_ENGINE_B64` — p65 · p66 · p67 · p69 كما هي) · اللوحة `p73_cash_quiet` · `p74_step_accx` · الفحوص `t_step_pause` (+`--ri`) · `t_plus_cash --grid` · `t_plus_paths --grid/--ri` · HANDOFF §٧ر١٣٢

| السطر | الدالة | الدور |
|---|---|---|
| 9500 | `_cw_pause` | 🔕 ولا سطر «⏸💵 أُوقف» لما أرضية المالك فوق السعر أصلاً (ما تغيّر شي) |
| 21857 | `_accx_src` | مخزن الإيقاف: ♾️ ➕ 🎚️ من `accum_*` · 🪜 من خاناته (خلف الأرضية/السقف: المقطوعة + بقدر النافذة) |
| 21895 · 21927 · 22011 | `_accx_levels` · `_accx_snap` · `_accx_tick` | العدّاد · الشارة · إشعار العبور — كلها من `_accx_src` |
| 34458 | `_ENGINE_B64` | ♾️ المحرك (p72) |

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
| 10561 | `guard_cfg(cash_pause=…)` | المفتاح · إيقاف الرقابة/المفتاح ⇒ استئناف فوري |
| 27611 | `accChipsOf` | «🟠 ينتظر دولار — يحتاج $X · ⏸» |
| 30287 | `#gv_cash` | صف المفتاح بنافذة 🛡️ |

## 🎨 v3.36.43 — مجموعتا ألوان هادئتان: ❄️ «جليدي» · 🩵 «سماوي نهاري» · 🧭 فحص النسق الثابت

> الرقعة `devtests/step/patches/p64_themes_calm` (`add_theme()` للمجموعات الجاية) · الفحص `devtests/ui_themes.py` + `ui_themes.js` (8) · النسق `devtests/t_style.py` + `devtests/style_baseline.json` · HANDOFF §٧ر١٣٠ · §١ قاعدة 15

| السطر | الدالة | الدور |
|---|---|---|
| 23792 | `html[data-theme="sky"]{--glint}` | لمعة الشعار بالمجموعة الفاتحة |
| 25017 · 25022 | `html[data-theme="arctic"]` · `html[data-theme="sky"]` | متغيرات المجموعتين (الفاتحة فيها `color-scheme:light` وألوان الصعود/الهبوط الأغمق) |
| 25046–25058 | قواعد المجموعات الفاتحة | كل `html[data-theme="light"] X` صار معه `html[data-theme="sky"] X` (الأرقام المتدرجة والشريط بألوانها) |
| 30644 · 32881 · 33223 | `pcPal` · `tvTheme`/`tvBg` · `stCol` | تسأل `lightThemes()` بدل `=== 'light'` |
| 32670 · 32671 | `lightThemes()` · `THEMES` | قائمة المجموعات الفاتحة (دالة — `pcPal` يشتغل قبل هالسطر) · 9 مجموعات |

## 🗣️ v3.36.42 — كل اللي يشوفه الزبون بالفصحى · تطبيق أندرويد 2.2

> النصوص تبدّلت بـ`devtests/step/patches/msa/b01…b30` (`msa_apply.py` — **عدد الأسطر ما تغيّر ⇒ كل أرقام الأسطر بهالخارطة باقية**) · `p63_msa_release` · الفاحص `devtests/tools/msa_scan.py` · التطبيق `android/tools/msa22.py` · HANDOFF §٧ر١٢٩

| السطر | الدالة | الدور |
|---|---|---|
| 44 | `APP_VERSION «3.36.42»` | |
| 17915 | `_GD_TR_WARN` | العنصر الأول (يطابق سطر سجل المحرك) ما انلمس · الثالث (اللي ينقرا) فصحى |
| 20434 · 20262 | `_app_short` | تصنيف إشعار التطبيق «تنبيه»: يعرف الصيغ الفصيحة (`لم يشتر` · `لم يستطع` · `تعذّر` · `لم يُطبَّق`) جنب القديمة |
| 20526 | `_FATE_REQFAIL` | يطابق ردود المحرك — ما انلمس |
| 27203 · 27204 | `applyFilter` | سطر «🔍 لا توجد عملة باسم …» ومقارنته بنفس النص |
| 27162 | `icFor` | أيقونة الصف حسب عنوانه — يعرف `القادم` جنب `الجاي` |
| 35695 | `APP_APK_CODE 13` · `APP_APK_NAME «2.2»` · `APP_APK_B64` | التطبيق 2.2 (`sha256 ed801c37…` · نفس المفتاح) |

## 💻 v3.36.41 — برنامج ويندوز 2.0 بلا شريط عنوان (الصفحة + البرنامج المدمج)

> اللوحة + `windows/` (المصدر · `holy_win.c` · `embed.py`) · الرقعة `devtests/step/patches/p62_win20` · الفحص `devtests/ui_win20.py` · ويندوز حقيقي `ci/win_build.ps1` + `ci/win_check.ps1` · HANDOFF §٧ر١٢٨

| السطر | الدالة | الدور |
|---|---|---|
| 25177 | CSS `.wbtn` · `.mbw` · `html.winf` | أزرار النافذة (✕ أحمر عند المرور) · بالشريط المصغّر |
| 25212 | `#wCls` · `#wMax` · `#wMin` (بمجموعة 🔔 ⛶) | — ☐ ✕ أعلى اللوحة (مخفية إلا داخل 2.0) |
| 25266 | `#mbW` بالشريط المصغّر | نفس الأزرار لما تنزل للأسفل |
| 31078 · 31079 · 31080 | `WINF` · `winCmd` · `winFree` | داخل 2.0؟ · `chrome.webview.postMessage('win:…')` · مكان فاضي يسحب (مو زر ولا صندوق) |
| 31081 · 31084 | `winHello` · `winInit` | أماكن الأزرار للبرنامج (فحص ويندوز) · الضغط والتحريك 4px ⇐ `win:drag` · نقرتين ⇐ `win:max` · ☐ ⇄ ❐ |
| 35692 | `WIN_EXE_CODE 4` · `WIN_EXE_NAME «2.0»` · `WIN_EXE_B64` | البرنامج 2.0 المبني والمفحوص بـGitHub (`sha256 8d88dc21…`) |

## 🔤🎬 v3.36.40 — خطوط المالك من مجلد fonts · «تقليل الحركة» يسأل مرة

> اللوحة بس · الرقع `devtests/step/patches/p60_motion_pc` · `p61_owner_fonts` · الفحص `devtests/t_fonts.py` · `devtests/ui_live.py` · HANDOFF §٧ر١٢٧

| السطر | الدالة | الدور |
|---|---|---|
| 22307 · 22315 | `_font_label` · `user_fonts` · `user_font_path` | مجلد `fonts` جنب اللوحة ⇐ القائمة (اسم الملف منظّف · المفتاح `u` + 10 حروف) |
| 22347 · 22370 | `user_font_add` · `user_font_del` | رفع (≤ 12 MB · أول 4 بايت = خط) · حذف بالمفتاح |
| 22632 | `GET /api/fonts` · `GET /font/<k>` | القائمة · ملف الخط (خلف الدخول · `immutable`) |
| 22825 | `POST /api/fonts` | add / del — قبل تسجيل الأوامر (ما ينكتب بالسجلات) |
| 23710 | `hUFonts` (رأس الصفحة) | `dash_ufonts` ⇐ `HFONTS` + `@font-face` (`#hufonts`) قبل الرسم |
| 29167 | `#ufRow` بـ`openSettings` | «➕ أضف خطاً من جهازك» · 🗑 لكل خط |
| 32672 · 32676 · 32681 | `ufontsLoad` · `ufontUp` · `ufontDel` | القائمة من الخادم · الرفع (يختاره فوراً) · الحذف (يسأل) |
| 31480 · 31481 · 31482 · 31489 | `rmStop` · `rmRow` · `rmAsk` · `rmBoot` | «تقليل الحركة» بالجهاز: الزر بصفّي الخلفية والبطاقات · السؤال عند اختيار خلفية (مرة بالجلسة) أو عند الفتح (مرة لهذا الجهاز) |

## 🃏📊🌌 v3.36.39 — حركات البطاقات · عناصر الشريط المصغّر · الخلفية وقت التمرير · 60 بالتطبيق

> اللوحة بس · الرقع `devtests/step/patches/p57_bg_scroll_fps60` · `p58_card_motion` · `p59_mbar_status` · الفحص `devtests/ui_live.py` (+ `.js`) · HANDOFF §٧ر١٢٦

| السطر | الدالة | الدور |
|---|---|---|
| 32606 | `hbLoop` | الخلفية المتحركة — ما توقف وقت التمرير (بس خلف النوافذ والشاشة مطفية) |
| 32510 | `fpsFirst` | التطبيق 1.5+ وما اختار قبل ⇐ 60 مرة وحدة (`dash_fps1`) |
| 24045 · 24046 | CSS `.sk-gfx rect.skb` · `.cfx-*` | أشرطة السلم تمتلئ من طرفها · البطاقة التجريبية |
| 32748 · 32761 | `HCA` · `CA` | مجموعات حركات البطاقات وخياراتها · الحركات نفسها (menu · sec · bars · enter) |
| 32783 · 32794 | `caNumChk` · `caAfterSync` | الرقم الكبير يصعد ⇐ يعدّ/وميض/نبضة · ظهور البطاقات + الأشرطة أول ما تبان |
| 32803 · 32814 · 32819 | `cfxBody` · `setCa` · `cfxRun` | ⚙️ «🃏 حركات البطاقات»: البطاقة التجريبية · الاختيار يتحرك فوراً |
| 29029 · 29031 | `X('cfx')` · `X('mbi')` بـ`openSettings` | صف حركات البطاقات · صف عناصر الشريط المصغّر |
| 25063 | CSS `#mbar` · `.mb1` · `.mb2` · `.mbprev` | الشريط سطرين: الأرباح + الحالة (يلتف بالهاتف) |
| 26709 | `mbarSync` | ينزل الشريط ⇐ حالته فوراً |
| 33375 · 33390 | `MBI` · `mbItems` | العناصر الـ11 ونصوصها (بلا سرعة OKX) |
| 33406 · 33408 · 33411 · 33415 | `mbSysPoll` · `mbStatPaint` · `mbTog` · `mbiBody` | حاسوب البوتات كل 10ث والشريط ظاهر · الرسم · زر العنصر · صف ⚙️ |
| 33428 | `tick` (`MB.rtt` · `MB.last`) | زمن رد الخادم · آخر تحديث |
| 22222 · 22272 | `_sys_cpu_times` · `_sys_ram_up` · `sys_stats` | المعالج · الذاكرة · القرص · مدة التشغيل (ويندوز ctypes · لينكس /proc) |
| 22553 | `GET /api/sys` | خلف الدخول · قراءة بس |

## 📌🎬📲 v3.36.38 — الشريط المصغّر اختياري · سبب توقف الحركة · أزرار الهاتف (تطبيق 2.1)

> اللوحة + `android/` · الرقع `devtests/step/patches/p54_mbar_optional` · `p55_motion_device` · `p56_app21_navbar` · الفحص `devtests/ui_device.py` (+ `.js`) · HANDOFF §٧ر١٢٥.

| السطر | الدالة | الدور |
|---|---|---|
| 25061 | CSS `html.nombar #mbar` (+ رأس الصفحة: `nombar` قبل الرسم) | الشريط المصغّر مطفي |
| 25234 · 25238 | `navOk` · `uiNavOn` · `uiNavToggle` · `uiMbar` · `uiMbarToggle` | أزرار الهاتف (التطبيق 2.1+) · الشريط المصغّر |
| 31240 · 31242 · 31244 | `hwStyle` · `hwDevRm` · `hwForce` · `setMotionForce` | «تقليل الحركة» بالجهاز ⇐ يوقف إلا إذا «شغّلها رغم إعداد الجهاز» |
| `android/smali/com/holy/dash/` | `Prefs.navBar/setNavBar` · `MainActivity.immersive/navShown` · `MainActivity$2` (الحواف) · `MainActivity$Bridge.setNavBar/navBar` · `MainActivity$Bridge$16` | التطبيق 2.1 |

## 🌌🎶 v3.36.37 — الخلفيات المتحركة · النغمة المستمرة · الأرقام بالخط · طبقة النافذة

> اللوحة بس · الرقع `devtests/step/patches/p50_font_numbers` · `p51_window_layer` · `p52_backgrounds` · `p53_tone` · الفحص `devtests/ui_bgtone.py` (+ `.js`) · HANDOFF §٧ر١٢٤.

| السطر | الدالة | الدور |
|---|---|---|
| 23245 | `hFontApply` | + `--fm` (الأرقام بالخط المختار · «IBM Plex» يشيله) |
| 25070 | CSS `#hbg` · `html.abg` · `.bgrid` · `.bgb` · `.tvol` | لوحة الخلفية · الأجرام ترتاح · الشريط العلوي بلا ضبابية |
| 31244 | `hwIn` (+ `hwOut`) | `will-change` من لحظة الفتح ⇒ طبقة النافذة جاهزة قبل الحركة · ينشال بنهايتها |
| 32405 · 32425 · 32470 · 32477 | `HBG` · `HBG_MAKE` · `hbgApply` · `hbPrev` (+ `hbCol` · `hbBase` · `hbSpr` · `hbLoop` · `setBg` · `uiBg` · `hbStill`) | الخلفيات: القائمة · الرسّامين بألوان المظهر · التشغيل/الإيقاف · المعاينات |
| 32481 · 32530 · 32534 | `HTONE` · `htApply` · `htDuck` (+ `HTONES` · `htInit` · `htVoice` · `htSched` · `htArm` · `setTone` · `setToneVol`) | النغمة: القائمة · التشغيل بعد أول لمسة · تخفت مع صوت الربح |

## 🔤🎬 v3.36.36 — الخط على كل حرف · الحركات أسرع وأخف · فحص السلاسة على الجهاز

> اللوحة بس · الرقع `devtests/step/patches/p47_font_all` · `p48_motion_quick` · `p49_motion_check` · الفحص `devtests/ui_fonts.py` (+ `.js`) · HANDOFF §٧ر١٢٣.

| السطر | الدالة | الدور |
|---|---|---|
| 23272 (+ 10 بالـCSS) | `.num` · `pre.rep` · `.pc-*` · `.skin svg text` · `.lg-it` | `'IBM Plex Mono',var(--ff),monospace` — الحروف العربية جنب الأرقام بالخط المختار |
| 30565 | صورة الأرباح 🖼️ (`FA` · `FM`) | بالخط المختار (`--ff`) |
| 31201 | `HW_MS` | 200–340ms (كانت 260–440) |
| 31219 · 31229 · 31272 | `hwPlay` (q = الإغلاق: إطار واحد) · `hwLight` (نسخة الإغلاق: اللي برّا الشاشة ينفرغ بحجمه) · `hwOut` (0.6 من المدة) | |
| 31238 | `motionCheck` | ⚙️ 🩺 «🎬 فحص سلاسة الحركة»: ⚙️ · تأكيد · 📊 فتح وسد ⇐ بدأت بعد · أطول فجوة · تقطّعات · الحكم + الجهاز |

## 🎬⚙️ v3.36.35 — الحركات بلا تقطيع · الإعدادات قائمة · المكان يبقى · رجوع المتصفح يبقى باللوحة

> اللوحة بس · الرقع `devtests/step/patches/p43_smooth` · `p44_keep_scroll` · `p46_back_entries` · `p45_settings_list` · الفحص `devtests/ui_smooth.py` · `devtests/ui_settings.py` (+ `.js`) · HANDOFF §٧ر١٢٢ والقاعدة 14.

| السطر | الدالة | الدور |
|---|---|---|
| 28854 · 28855 · 28859 | `STO` · `stTog` · `openSettings` | ⚙️ قائمة: `X` (صف خيارات يتفتح · `data-k` = theme · skin · font · anim · poll · fps) · `T` (مفتاح `role=switch`) · `L` (نافذة ‹) · `G` (مجموعة) · المفتوح يبقى (`STO`) · `tick`+`gpuFill` بعد الحركة |
| 31201 | `HW` | + `busy` (نهاية الحركة الشغّالة) · `pend` (رجوعات الخطوة) · `q` (نوافذ تنتظر رجوعنا) |
| 31218 · 31223 · 31228 · 31229 | `hwPlay` · `hwIn` · `hwIdle` · `hwOut` | الحركة توقف بأولها لحد أول رسم · «من الزر» بـ`transform-origin` · بلا حركة للخلفية · انتظار نهاية الحركة · النسخة بلا ضبابية |
| 31256 · 31264 · 31268 · 31271 · 31274 | `hwPush` · `hwPop` · `hwFlush` · `hwDrain` · `popstate` | سد+فتح بنفس الخطوة = `replaceState` · الرجوعات سوا (`history.go(-n)`) · الفتح ينتظر وصول رجوعنا |
| 31284 | `showModal` | نفس النافذة (الحجم + العنوان) ⇒ مكان التمرير يبقى |
| 29487 | `coverSync` | + `#btov` (الخلفية تتوقف خلف الاختبار) — ويناديه `hwSync` |
| 32787 | `tick` | يرسم بعد `hwIdle()` |
| 27022 | `tick` (أزرار ⚙️) | `#bWd`/`#bBoot`: `classList.toggle('on')` بس |
| 24919 · 24923 | CSS | الهاتف: بلا `backdrop-filter` خلف `.mbg.full` · `.btov` · `.page` · ⚙️ القائمة: `.sgrid` · `.sgrp` · `.sitem` · `.shd`/`.stg`/`.sln` · `.sval` · `.sbody` · `.ssw` |

## 🪟 v3.36.34 — نمط واحد لكل النوافذ · 🎬 حركة الفتح من ⚙️ · ↩️ الرجوع يسكّر الأعلى أولاً

> اللوحة بس · الرقعة `devtests/step/patches/p42` · الفحص `devtests/ui_windows.py` (+ `.js`) · `devtests/t_windows.py` (الحارس) · HANDOFF §٧ر١٢١ والقاعدة 14.

| السطر | الدالة | الدور |
|---|---|---|
| 31138 · 31142 | `HW_ANIMS` · `HW_MS` · `HW` · `uiAnim` · `setAnim` | الحركات السبع · مدتها · المكدّس · الاختيار (`dash_anim`) يعيد فتح ⚙️ |
| 31147 · 31158 · 31163 | `hwStyle` · `hwKF` · `hwIn` · `hwOut` | الحركة (الوضع الخفيف/تقليل الحركة = بلا) · الإطارات · الدخول · الإغلاق بنسخة `.hwclone` |
| 31180 · 31188 · 31194 · 31197 · 31200 | `hwLayers` · `hwPush` · `hwPop` · `hwSync` · `hwWatch` | الطبقات (نافذة · اختبار · صفحات · تفاصيل · إشعارات) · الترتيب z · خطوة التاريخ (مو بالتطبيق) · المراقب · `popstate` |
| 31208 · 31212 · 31213 | `hwDress` · `showModal` · `showDialog` · `hideModal` | ✕ + `.hwb` · «إغلاق» وحده ينشال · الكاملة/الصغيرة · السد بالحركة |
| 30630 | `holyBack` | «⋯» · نافذة الخط ⇐ الأعلى بالمكدّس ⇐ القديم احتياط ⇐ false |
| 28835 | ⚙️ `#animRow` | «🎬 حركة فتح النوافذ» (7) |
| CSS آخر الأنماط | `.hwx` · `.mbg.full` · `.mbg.small` · `.page .pwrap` · `.page .phead` · `#drawer` · `#notifPanel` · `.btov` · `@media (max-width:720px)` | الإطار الواحد (22px · 1180px · الهاتف كامل) |

## 🃏 v3.36.33 — معدل الربح لكل بطاقة من تداولها · الأشكال ج · ب · OKX تعرض كل شي · 🔤 خط الكتابة

> اللوحة بس · الرقع `devtests/step/patches/p38` (المعدل) · `p39` (الأشكال) · `p40` (الخط) · `p41` (المسار التجريبي: ملف `.dash_tmp` ما ينحسب — `_bt_finished` · `bt_status`) · الفحص `devtests/t_rates.py` · `devtests/ui_skins.py` (+ `.js`) · المجلد بكل الأنواع `devtests/seed_cards.py` · التفاصيل بـHANDOFF §٧ر١٢٠.

| السطر | الدالة | الدور |
|---|---|---|
| 6581 · 6584 | `_BTA_CACHE` · `_bot_trade_all` | ربح التداول لكل بوت بكل أيامه (n + 💠 r · `trade_period`) — مرة كل دقيقة |
| 6608 · 6631 | `_rate_fix` · `overview` | `rate_daily` = تداول البطاقة ÷ أيام تشغيلها (`rate_trade` · `rate_days` · `rate_unit`) · DCA والدوري البيعي بعملتهم · عدّاد الربح ما يتغيّر |
| 29463 · 29465 · 29466 | `rateNum` · `rateTxt` · `rateTip` · `cardRates` (JS) | «يومي / شهري / سنوي» بالإشارة والكسور · التلميح · صفّا 🔁/💹 الجديدين |
| 32136 · 32138 · 32147 | `SK_SEEN` · `skRest` · `skBtnRest` (JS) | كل صف بالبطاقة القديمة ما ظهر بالشكل ⇐ ينضاف · كل زر ⇐ «⋯» · بلا «كل التفاصيل» |
| 32422 | `skModel` (JS) | يبدي `SK_SEEN` (اللي يظهر بمكان ثاني) · يكمّل بالصفوف والأزرار الباقية |
| 23240 · 32098 · 32101 · 28783 | `HFONTS` · `hFontApply` · `uiFont` · `setFont` · ⚙️ `#fontRow` | 9 خطوط · قبل الرسم · لكل جهاز (`dash_font`) · الأرقام تبقى IBM Plex Mono |
| CSS `.card.sk .skin …` | — | بلا «…» بالأشكال — كل نص يلتف · الأزرار بكلامها كامل |

## 📱 v3.36.32 — تطبيق 2.0: ويدجت بشكل كرت B بنفسجي وستة أرقام · مصدر التطبيق بالمستودع · مفتاح توقيع جديد

> اللوحة: الرقعة `devtests/step/patches/p37` · الفحص `devtests/t_app20.py` + `devtests/ui_app20.js` · التطبيق: `android/` (المصدر · `build.py` · `version.json`) · المحاكيات `ci/apk_check.sh` · التفاصيل بـHANDOFF §٧ر١١٩.

| السطر | الدالة | الدور |
|---|---|---|
| 20438 · 20441 · 20264 | `_WD_E` · `_wd_n` · `app_widget_view` | «kb» ستة أرقام (اليوم · أمس · آخر 7 أيام · آخر 30 يوماً · هذا الشهر · الإجمالي) من `trade_period` واحد · «t» نوع كل بوت · «k» القديمة لـ1.9 |
| 22271 | `/api/app/info` (`_app_get`) | تطبيق 1.x (UA «HolyApp/1.») ⇐ `code 0` · «rekey» |
| 30508 | `appAuto` (JS) | داخل تطبيق 1.x: نافذة 📱 تنفتح وحدها مرة كل يومين (`holy_rekey_seen`) |
| 30527 · 30537 | `appRender` · `OLDKEY` (JS) | صف «نسخة جديدة بتوقيع جديد» + «⬇️ احفظها» · الخطوات الأربع · صف الويدجت · المتصفح: «احذف 1.x أولاً» |
| 30596 | `appRekeySave` (JS) | `Holy-2.0.apk` ⇐ «التنزيلات ← Holy» عبر `HolyApp.saveFile` + نسخ العنوان |
| 38123 · 38125 | `APP_APK_CODE` · `APP_APK_NAME` · `APP_APK_REKEY` · `APP_APK_B64` | 11 · «2.0» · أول رمز بالمفتاح الجديد · التطبيق المدمج |
| `android/java/com/holy/dash/WidgetArt.java` | `render` · `speak` | رسم الويدجت (التطبيق) — `HolyWidget.render/speak` يسلّمون له |

## 🔔 v3.36.31 — تنبيهات مقيسة: 🟢 القاع المؤكد بالحجم · 🌊 انهيار السوق كله

> اللوحة بس · التفاصيل بـHANDOFF §٧ر١١٨ · الرقعة `devtests/step/patches/p36` · الفحص `devtests/t_alerts.py` · القياس `ci/sig_check4.py` · `ci/sig_check5.py`.

| السطر | الدالة | الدور |
|---|---|---|
| 16268 · 16277 | `BOT_VOL_X` · `BOT_REAL_V` · `_bot_vx` | حجم الاستسلام (أعلى حجم بآخر 3 أيام ÷ متوسط 20 يوماً قبلها ≥ 2.5) · سجل القاع مع الحجم (69/70% · آخر 40%: 60/61% · بلا حجم 48%) |
| 16301 | `bot_coin` | جزء «vol» (تأكيد · ما يغيّر النقاط) · `vol` · `vx` · `own_v` (سجل العملة مع الحجم) · `real_v` · `novol` |
| 17517 | `INA_SENS` | `minv` (القاع المؤكد: هادئة 60 · متوسطة/حساسة 50) · `mkt` (% العملات المنهارة: 70 · 50 · 30) |
| 17593 · 17596 | `MKT_COINS` · `MKT_REAL` | 28 عملة القياس · سجل كل عتبة (يوم · 3 أيام · آخر 40% · بعد أسبوع) + العملة المنهارة مع السوق |
| — | `_mkt_rows` · `_mkt_at` · `mkt_scan` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: شموع 4 ساعات (ذاكرة · 260) · نزول الشمعة ÷ حركة 120 شمعة + الحجم ÷ 30 شمعة · آخر شمعة مغلقة: كم عملة انهارت + عملات الشريط المنهارة بحجم (≥ 3× · ≥ 3×) · مرة لكل شمعة |
| — | `ina_tick` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: القاع: بس `vol` و≥ `minv` · 🌊: حصة ≥ `mkt` · شمعة أُغلقت خلال ساعتين · مرة لكل شمعة · مرة باليوم · `mkt=` للفحص |
| — | `ina_view` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: نص القاعدة الجديد (المؤكد بالحجم · السوق · المتوقف) |
| 28951 · 28953 | `fcBot` · `fcBotDet` (JS) | «✅ مؤكد بالحجم» / «بلا تأكيد حجم» · سطر سجل الحجم ومتحقق الآن أو لا |

## ⬆️ v3.36.30 — 🪜 حتى 500 مستوى فوق السعر · 3,000 خانة

> اللوحة بس (المحرك بلا حد أصلاً) · التفاصيل بـHANDOFF §٧ر١١٧ · الرقعة `devtests/step/patches/p35` · الفحص `devtests/step/t_up500.py`.

| السطر | الدالة | الدور |
|---|---|---|
| 18832 · 18833 | `STEP_MAX_SLOTS` · `STEP_MAX_UP` | 3,000 خانة (كان 1,500) · 500 مستوى فوق السعر (كان 200) |
| 18879 | `_step_args` | يرفض أكثر من `STEP_MAX_UP` بالرقم |
| 18920 | `step_plan` | يرفض أكثر من `STEP_MAX_SLOTS` · البيعات تحت حد OKX الأدنى بعددها (يحدد أعلى سعر يوصله المبلغ) |
| 31714 | نموذج النشر (JS) | «⬆️ مستويات فوق السعر من عملاتك (0–500)» |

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
| 27570 · 27573 · 27575 | `BT_PER` · `btWin` · `btRealRows` (JS) | المدد الخمسة وشمعتها · تاريخ النافذة · أسطر بطاقة النهاية الحقيقية |
| 27638 · 27652 · 27666 · 27698 | `btNote` · `btProg` · `btResults` · `btPlayer` (JS) | ملاحظة الحقيقي · «⏳ يجلب أسعار OKX الحقيقية… (صفحة)» · سطر الوسيط + عمود «📈 الحقيقي · المسك» · العنوان والتواريخ |

## 🖼️ v3.36.28 — بطاقة الأرباح: البارحة · الأسبوع السابق · الشهر الحالي · الشهر السابق

> اللوحة بس · التفاصيل بـHANDOFF §٧ر١١٥ · الرقعة `devtests/step/patches/p33`.

| السطر | الدالة | الدور |
|---|---|---|
| 11017 | `_prev_week` · `/api/profit` (`per=yday` · `pweek`) | الأسبوع السابق (الاثنين ← الأحد) · البارحة يوم واحد — نفس `profit_view(days, end)` |
| 29981 · 29994 · 29998 | `CARD_P` · `cardSet` · `cardRender` (JS) | 9 فترات بالبطاقة · مفتاح نصّي ⇐ `per=` · رقم ⇐ `days=` |

## 🔬 v3.36.27 — المؤشرات بقياس حقيقي · 🟢 مؤشر القاع · 🔔 تنبيهات القاع · 🎞️ الشريط (F22)

> اللوحة بس (المحركات = v3.36.20) · التفاصيل بـHANDOFF §٧ر١١٤ · الرقع `devtests/step/patches/p29 · p30 · p31 · p32` · القياس `ci/sig_check*.py`.

| السطر | الدالة | الدور |
|---|---|---|
| 16057 | `FC_REAL` · `FC_EDGE` | 🔮 شنو تبع كل ميل على الأسعار الحقيقية (الـCI) لكل مدى — `fc_coin` يحطه بـ`hz.real` ويّا سجل نفس الميل على العملة (`bk` بـ`_fc_bt` · `FC_VER` 5) |
| 16094 · 16105 · 16121 | `BOT_W` · `BOT_REAL` · `_bot_at` · `bot_coin` | 🟢 مؤشر القاع: النقاط (نفس `ci/sig_check3.py`) · المستوى · الأجزاء · سجل العملة · حالة البيتكوين — `fc_coin` ⇐ `out.bot` |
| — | `INA_SENS` (`min`) · `ina_tick` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: 🔔 تنبيهات مؤشر القاع بس (حسب الحساسية · مرة لكل مستوى بالنوبة) — الانقلاب والانضغاط والدعم انطفت |
| 13875 | `_tape_sum` | 🎞️ ملخص كل عملة للشريط (المعدل · «غداً» المقيس · شارة القاع) ⇐ `indic_view.cs` |
| 28443 · 28446 · 28448 · 28450 | `fcRealW` · `fcRank` · `fcBot` · `fcBotDet` (JS) | سطر «أعلى بعدها» · الصادق أولاً · سطر القاع وتفاصيله |
| 28829 | `indicSync` (JS) | الشريط: المعدل بالكلام + غداً + شارة القاع |

## 🧮 v3.36.26 — حاسبة المستويات فوق السعر (نشر الجرد) · ⏩ v3.36.25 — المسار التجريبي للمتدرج (F21)

> اللوحة بس (المحركات = v3.36.20) · التفاصيل بـHANDOFF §٧ر١١٢ · §٧ر١١٣ · الرقع `devtests/step/patches/p27 · p28`.

| السطر | الدالة | الدور |
|---|---|---|
| 18269 | `grid_up_calc` · `GRID_UP_MAX` | 🧮 حساب بس: العدد مفتوح (n) أو آخر سعر بيع (top) ⇐ المستويات · آخر بيعة · العملات المطلوبة · 🎚️ فوق السقف — ما يكتب شي (`/api/grid_up_calc`) |
| 31105 · 31124 | `nUpRun` (JS) · `gridFormBody` | قسم «🧮 حاسبة المستويات فوق السعر» المطوي بنموذج نشر الجرد — الخانتين تعبّي وحدة الثانية · `gridFormBody` ما يقرا خاناتها |
| 4583 | `_BtClock` (`settle` · `_BT_SETTLE`) | ⏩ المتدرج: 6 ث بالوتيرة الحية بعد كل نقطة سعر ثم النقطة التالية (نومة الثانية) — نفس التنفيذات بالضبط |
| 4968 · 5609 | `_bt_run` (`prog`) · `_bt_child` | ⏳ تقدّم المسار الجاري ⇐ `g_n.json` كل ثانية |
| 5481 · 27362 | `bt_status` (`prog` · المتبقي) · `btProg` (JS) | الشريط «⏳ يعمل المحرك على المسار — 37% · المتبقي ≈ …» |

## ⚠️ v3.36.24 — بلا تنبيه «ResizeObserver loop» (F20)

> اللوحة بس (JS · المحركات = v3.36.20) · التفاصيل بـHANDOFF §٧ر١١١ · الرقعة `devtests/step/patches/p26`.

| السطر | الدالة | الدور |
|---|---|---|
| 25149 | `rcFit3` (JS) | مراقب حجم صندوق 🔁 يقيس بالإطار التالي (`requestAnimationFrame`) — ما يغيّر الصندوق داخل رد المراقب ⇐ ولا حلقة |
| 31897 | ماسك `window error` (JS) | يتجاهل «ResizeObserver loop» بس (ملاحظة متصفح مو خلل) · كل خطأ ثاني ⇐ «⚠️ خلل واجهة» |

## 💠↕️ v3.36.23 — جدول إعادة الاستثمار بترتيب البيع (F19)

> اللوحة بس (سطر واحد · المحركات = v3.36.20) · التفاصيل بـHANDOFF §٧ر١١٠ · الرقعة `devtests/step/patches/p25`.

| السطر | الدالة | الدور |
|---|---|---|
| 29280 | `openReinvestLadder` (JS) | جدول 🪙 الماسك عملة بسعر البيع من الأعلى للأوطى (`sp`) — الأقرب لاصق بخط السعر · التعادل بسعر الشراء · جدول الشراء كما هو |

## 🎨 v3.36.22 — خطوط بطاقة المتدرج تبيّن التداخل (F18)

> اللوحة بس (JS البطاقة · المحركات = v3.36.20) · التفاصيل بـHANDOFF §٧ر١٠٩ · الرقعة `devtests/step/patches/p24`.

| السطر | الدالة | الدور |
|---|---|---|
| 31475 · 31477 | `ST_PAL` · `ST_PAL_L` · `stCol` (JS) | 12 لون متباعدة للمستويات (ΔE2000 ≥ 15.9 · المتجاورة ≥ 30 · بلا أحمر) + مجموعة أغمق للثيم الفاتح |
| 31485 | `stLad` (JS) | مسطرة البطاقة: سعر شراء كل مستوى داخل المدى وما عنده أمر شراء = خط منقّط `r:j` بلونه وسعره (تحت الأوامر) ⇐ التداخل يبين |
| 31559 | `stPop` (JS) | ضغطة الخط المنقّط ⇐ تفاصيل المستوى + «لا يوجد له أمر شراء منشور الآن» |

## 🆔 v3.36.21 — كود عشوائي لكل بوت (F17) · تجربة المتدرج والشبكي

> اللوحة بس (المحركات = v3.36.20) · التفاصيل بـHANDOFF §٧ر١٠٨ · الرقعة `devtests/step/patches/p23`.

| السطر | الدالة | الدور |
|---|---|---|
| 18125 | `_new_bot_folder` | مجلد بوت جديد = البادئة + كود عشوائي 6 حروف (ما يكرر مجلد موجود ولا مفتاح بالدفتر ولا مؤرشف) — كل النشر: `deploy` · `deploy_step` · `deploy_dca` · `deploy_rec` · `deploy_va` |

## 🪜🃏 v3.36.20 — البطاقة مفهومة (كل بيعة ⇐ شراؤها الخاص · السلّم الكامل · 💠 صفحة وحدة) · الإعدادات الكبيرة خفيفة (F15)

> اللوحة + سطر بالمحرك (`main_step.py` `4d0cec3e` ⇒ `cffaf9cf` · F16) · المحركات السبعة الثانية والتطبيق 1.9 وملف ويندوز = v3.36.17 بالبايت · التفاصيل بـHANDOFF §٧ر١٠٧ · الرقع `devtests/step/patches/p20 · p21 · p22`.

| السطر | الدالة | الدور |
|---|---|---|
| 18729 · 18754 · 18771 | `_step_keep_levels` · `_step_sl_far` · `_step_slots_view` | فوق 400 خانة: البطاقة = مستويات بيها أمر بالمنصة أو تنفيذ جزئي + أقرب 10 · الباقي عدّادات · `full=True` كلها |
| 18747 · 24840 | `_step_near` · `vbuyCost` (JS) | قوائم الشبكي العامة (ذاكرة) = الأقرب 40 · كلفة شراءات الذاكرة رقم واحد (`vbuy_usd`) |
| 563 | `_step_ri_snapshot` | صفوف 💠: اللي بيها قيمة + المستويات المهمة · `n_rows` · `full=True` كلها (كانت تنقطع عند أعلى 300) |
| 19013 · 21915 | `step_ladder_view` · `/api/step_ladder` | السلّم الكامل عند الطلب (كل الخانات · كل صفوف 💠) — قراءة بس · يرفض أي مجلد برّه اللوحة |
| 31559 · 31483 | `stPop` · `stRiRow` (JS) | ضغطة بيعة ⇐ «🛒 شراؤها الخاص» (المستوى · السعر · البعد · ينشر من أقرب W) + حصّالتها · ضغطة شراء ⇐ بيعاته الخاصة |
| 31572 · 31577 · 27818 | `stFull` · `stFullDraw` · `openLadder` (JS) | «🪜 السلم» للمتدرج = السلّم الكامل بالمستوى (كل جزء · منشور/بالطريق/ذاكرة · +x% فوق شرائه · 💠) · فلاتر |
| `main_step.py` 108 | `save_json` | F16: `json.dumps` (المشفّر السريع C) بدل `json.dump` — نفس البايتات · أسرع ~4× · الملف المؤقت والـfsync كما هي |
| 29258 | `openReinvestLadder` (JS) | «💠 سلّم الإعادة» صفحة وحدة · فوق/تحت/بيها إعادة · «⬇️ تحت السعر» · «💠 اللي بيها إعادة بس» · الأرقام الصغيرة · الصفوف كلها عند الطلب |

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
| 18438 · 18511 · 18522 · 18604 | `STEP_TAKER_FEE` · `_step_taken` · `step_plan` · `deploy_step` | الجدول بعمولة taker (الأسوأ) والسطر الخسران أحمر · 🪜 واحد لكل عملة · النشر يكتب `taker_rate` و💠 `reinvest` · `reinvest_pct` |
| 31485 · 31559 · 31630 | `stLad` · `stPop` · `stLadOld` (JS) | البطاقة بالطول: مسطرة السعر (خط لكل مستوى بعدّاده · خط لكل بيعة منشورة · لون لكل مستوى) · الضغطة ⇒ التفاصيل |
| 563 · 633 | `_step_ri_snapshot` · `reinvest_snapshot` | 💠 لقطة إعادة الاستثمار من الخانات: صف لكل خانة `kk = "j:k"` · `io` · التفكيك · `desync` |
| 18710 | `_step_slots_view` | الشراء = الأساس + النمو |
| 19182 | `control` (🪜 `reinvest`) | 🔄 تشغيل = الإعداد (بلا إعادة تشغيل) · إطفاء = الإعداد + `reinvest_release.flag` · 💉 ➖ ⚖️ = ملفات طلبات الشبكي |
| 6630 | `launch` | 🪜 ما يتغلّف أبداً بـ`reinvest.py` الشبكي |
| 4950 · 5102 · 5193 | `_bt_cum` · `_bt_ri_coin` · `_bt_detail` | المسار التجريبي: الربح = العادي + المعاد − المحرر · عملات 💠 · الإعادة تنتهي على رقم البطاقة |
| 29172 · 29023 · 29080 · 27796 · 31177 · 31181 | `openReinvestLadder` · `riInject` · `riWithdraw` · `askReinvest` · `stBody` · `stRiSync` (JS) | «🪜 المستوى · الجزء» بالسلّم والنوافذ · نص 🔄 للمتدرج · صندوق 💠 بالنشر |
| 1190 · 864 | `started_of` · `bot_snapshot` | ⏱️ تاريخ تشغيل ثابت لكل كرت (`Holy_BotMeta.json` · «acc:<id>» للمُراكِم) · المعدلات على مدة الربح |
| 28524 · 28528 · 30358 | `stAge` · `stAgeT` · `renderAccum` (JS) | «المدة · منذ MM-DD» بكل كرت + صف ⏱️ بالمُراكِم |
| 18921 · 18947 · 18991 · 28531 | `_arch_record` · `archive_view` · `delete_bot` · `openArchive` (JS) | 🗄️ الأرشيف: يتسجّل لحظة الحذف (`Holy_Archive.json`) · `/api/archive` · بلا مفاتيح |
| 24174 · 24177 | الأزرار | «🔗 الارتباط» (كان «👛 المحافظ») · «🗄️ الأرشيف» بين 🛡️ و📉 |
| 20062 | `app_widget_view` | 📱 الويدجت: ربح التداول (عادي + 💠) بكل الخانات |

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
| 35827 · 35842 | `_step_left_orders` · `delete_purge` | F8: 🪜 ما ينحذف إلا إذا تأكدت اللوحة ما بقى أمر له ببصمته — وإلا «⛔ لم يُحذف» وإعادة التشغيل تنطفي |
| 30861 · 30873 | `stPlanHtml` (JS) | الجدول بالطول: بيعة لكل سطر (رقمها · سعرها · بعدها عن الشراء · ربحها) — `tr[data-j][data-k]` |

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
| 18335 | `_step_layout` | `d1=None` جديد: `sp = bp·(1 + d1 + (k−1)·d)` · بلاه (أو d1 = d) = `bp·(1 + k·d)` بالبت · nan / inf ⇒ لا خانات |
| 18367 | `_step_args` | `step_first_pct` (فارغ = مسافة البيع) · يرفض الصفر والسالب و nan / inf |
| 18397 | `step_plan` | يرفض أي بيعة `sp·(1−f)² ≤ bp` (= شرط المحرك) · التداخل = d1 + (N−1)·d · `args.d1` |
| 18475 | `deploy_step` | يكتب `step_first` · تيليگرام «أول بيعة · بين البيعات» |
| 881 · 5189 · 7666 · 9829 · 18941 | `bot_snapshot` (`scfg.d1`) · `_bt_wallet_def` · `_gd_gather` (أكبر المسافتين) · `_pv_cfg_txt` · `control` (`clone_info.step_first_pct`) | العرض والحارس والاستنساخ |
| 28976 · 30834 · 30853 · 31132 | التفاصيل (صفّين) · النموذج (`st_d1` · `st_d`) · `stBody` · سطر البطاقة (JS) | «📈 مسافة أول بيعة» · «↔️ المسافة بين البيعات» |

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
| 18321 | `STEP_MIN_PART` … `STEP_WINDOW` | أقل بيعة 2$ · حد 1500 خانة · 20 بيعة للشراء · 8 على المنصة لكل جهة |
| 18327 · 18335 | `_step_round` · `_step_layout` | الخانات (مستوى · جزء) — **حرفياً** `step_layout` المحرك (v3615_test: 60 إعداد عشوائي) |
| 18367 · 18397 | `_step_args` · `step_plan` | 📋 الجدول قبل النشر (`/api/step_plan` — حساب بس): الربح الصافي للبيعة (متوسط مع خطوة الكمية) · الرفض · الملاحظات · المجاميع |
| 18475 | `deploy_step` | 🚀 النشر: نفس الرفض · سعر البداية ثابت بالإعداد · العملات الحرة تغطي المستويات فوق · المجلد `step_<coin>` |
| 18543 · 18563 | `step_audit` · `_step_merge_lv` | تدقيق الخانات والأوامر · أوامر المستوى المنفصلة سطر واحد بالبطاقة |
| 18930 | `control` | 🪜: يرفض 💠 (`reinvest` · `ri_*`) · ⚔️ (`guard`) · التعديل الحي · `clone_info` ⇐ نموذج المتدرج |
| 4206 · 5432 | `_BT_KINDS` · `_bt_dry_cfg` | 🧪 المسار التجريبي: النوع التاسع · الإعداد = `deploy_step` بالصندوق |
| 31031 · 32647 | `_GRIDS_B64` · `engine_for` | المحرك المدمج (`GRIDS_SRC` · `GRIDS_VERSION`) · `grid_step` ⇐ `main.py` بمجلده |
| 24369 | `updCard` (JS) | بلا شارة 🔄 ولا ⚔️ للمتدرج (والتفاصيل بلا زر الدرع) |
| 22693 | CSS | `.card.sk.k-step{--k-rgb:var(--cyan-rgb)}` — لون البطاقة بالأشكال |
| 30825 · 30861 | `openDeployStep` · `stPlanHtml` (JS) | النموذج + الجدول (صف لكل مستوى · بيعاته وربحها · الرفض بالأحمر · الملاحظات) · 🧪 `btFromForm('step')` |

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
| 30610 | `skOn` | `.skin > .skv > .skt · .skx · .skf` — الصندوق (أوامر الدوري · صندوق المعدل) بين الأرقام والأزرار للأبد |
| 30633 | `skinUpd` | يقسم الـHTML عند `sk-ft`/`ok-ft` ويكتب الجزء اللي تغيّر بس (`_skt._h` · `_skf._h`) ⇒ الصندوق ما ينعاد رسمه والسلايد يبقى · 30638: لما ينفتح من «⋯» يقيس |
| 22422 | CSS | `.skt,.skf{min-width:0}` — التدفق العادي (الهوامش تنهار مثل قبل ⇒ البطاقات الثانية نفسها بالبكسل) |
| 24455 · 24461 | `rcFit3` | صندوق أوامر الدوري = 3 أوامر بالضبط (أعلى الرابع − أعلى الأول) · ≤3 ⇒ بلا حد · `ResizeObserver` · بعد الخطوط · `_f3` = نفس الأوامر والعرض ⇒ ما يقرأ التخطيط |
| 24525 | `updRecCard` | لما تتغير الأوامر (`_k`) ⇒ `rcFit3` |

| أداة الفحص | الدور |
|---|---|
| `p3374/ui_3614.js` · `p3374/seed3614.py` | المتصفح: فوق الأزرار · 3 بالضبط (وبالخط الكبير) · السلايد بعد إعادة رسم كاملة · ⋯ · صندوق المعدل · البطاقات الثانية |
| `p3374/lay3614.sh` (`layout_dump.js` · `lay_cmp.py`) | كل البطاقات v3.36.13 مقابل v3.36.14 — نفس الأجزاء والمسافات والعرض |

## 🛠️🧩🃏🎨📱 v3.36.13 — تصليحات البينغ الثلاث · أوامر الدوري على الكروت الجديدة · كرت OKX · ألوان OKX · ويدجت التطبيق 1.9

> المحركات: ♾️ `main.py` `0dc81301` ⇐ `a3fd6840` · ➕ `main_plus.py` `8a725fe6` ⇐ `e92e07a5` · 🎚️ `main_range.py` `29fa858f` ⇐ `362b2969` · 💹 `vpath.py` `9bcd71b4` ⇐ `9149f232` · 🔁 `recur.py` `66a83db0` ⇐ `955f932f` · 📉 `dca.py` `c6ecaaee` ⇐ `08ce074c` · 📈 `dca_buy.py` `d60ed160` ⇐ `04445537` · `reinvest.py` نفسه — التفاصيل بـHANDOFF §٧ر١٠٠.

| السطر | الدالة | الدور |
|---|---|---|
| 19707 · 19710 · 19722 | `_WD_E` · `_wd_n` · `app_widget_view` | 📱 ملخص الويدجت (للعرض فقط): يعمل/الكل · ربح اليوم · هذا الشهر · الإجمالي · سطر لكل بوت (رمز · عملة · يعمل · اليوم · الإجمالي) — نفس أرقام الكروت |
| 20289 · 20425 | `do_GET` ⇒ `_app_get` · `/api/app/widget` | مفتاح هذا الموبايل بس (`X-Holy-Device` — بلاه 401 حتى مع جلسة متصفح) |
| 30609 | `skinUpd` | 🧩 `_skxo='*'` افتراضي للدوري ⇒ الدرج الفعلي `el._skxe` (`lots` / `avgbox` بالمعدل) ظاهر من البداية · «⋯ ⇐ 🧩 الأوامر المفتوحة» يخفيه/يرجعه |
| 30818 · 22422 · 27268 | `skO` · CSS `.ok-*` · `#skinRow` | 🃏 شكل OKX: رأس · ربح كبير · شبكة 2×3 · زر أبيض بصف كامل والباقي بإطار · القيم الطويلة تنزل سطر (ولا رقم مقصوص) |
| 23177 · 30531 · 20257 | `html[data-theme="okx"]` · `THEMES` · `LOGIN_PAGE` | 🎨 «OKX أسود» (#000 · #121212 · أبيض · #8c8c8c · أخضر #25a750 · أحمر #ef454a) — وصفحة الدخول |
| 29241 · 29321 | صف «🧩 ويدجت الشاشة الرئيسية» · `appPinWidget` (JS) | لوحة 📱: مضاف ✓ / «📌 أضفه» (`HolyApp.pinWidget()`) / الطريقة اليدوية · «بعد البصمة» إذا القفل شغّال |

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
| 10817 · 9911 · 10823 | `_prev_month` · `profit_view(…, end=)` · `report_html(days, end=)` | 📊 الشهر السابق كاملاً (آخر يوم + عدد أيامه) · «هذا الشهر»/«آخر 30 يوم» ما تغيّروا |
| 20362 · 20380 | `/api/profit?per=prev` · `/api/report.html?per=prev` | الخادم: `per` = `month` / `prev` / (30 يوم) |
| 23274 · 28554 | `#pcPer` · `pcQ`/`pcPerName`/`pcPerSet` (JS) | ثلاث أزرار متساوية (شبكة 3 أعمدة) · أسماء قصيرة ≤560px · بلا عنوان · `holy_pcper` يقبل `prev` |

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
| 4068 · 20628 | `va_w0_api` · `/api/va_w0` | 👛 قراءة بس: العملة الحرة بـOKX − اللي تحتاجه البوتات الثانية بنفس المفتاح والعملة ⇒ يأخذ/يشتري الباقي |
| 3955 · 3045 · 3054 | `deploy_va` · `_VA_SET` · `_va_p` | النشر: `first_src` · `wallet_q` · `hg_wallet` |
| 3165 · 3469 · 3691 · 3855 | `_va_gd_txt` · `_va_snapshot` · `_va_control` · `_va_msg` | الكرت/التفاصيل «أول طلب» و«👛 الشبكة من المحفظة» · ⚙️ `set_hg_wallet` · رسائل `w0`/`hg_wal` بالفصحى |
| 5156 | `_bt_wallet_def` | 🧪 محفظة الصندوق فيها عملات لخيارات 👛 |
| 24944 | `_vaW0…` (JS) | زرّين «🛒/👛 أول طلب» · القسمة قبل التشغيل + «✅ تأكيد» · `vd_hgw` · `vs_hgw` |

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
| 19219 · 19171 · 20269 · 29433 | `balances_once` · `ex_orders_view` · `/api/ex_orders` · `exOrdOpen` | 📋 أوامر المنصة بالتفصيل (`ent["ords"]` · لبوتها من بداية رقمها · قراءة بس) |
| 28406 · 28407 · 28408 | `pcQ` · `pcPerSet` · `pcPerName` | 📊 فترة التقرير «هذا الشهر» (`/api/profit?per=month` · `report.html?per=month`) / «آخر 30 يوم» (`holy_pcper`) |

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
| 5200 · 5214 · 5227 | `_bt_ri_nf` · `_bt_ri_held` · `_bt_cum` | 🧪 الشبكة بإعادة الاستثمار: الحصة العادية (دفتر المحرك × عامل الغلاف نفسه) + المعاد استثماره بالدرجات (الحصّالة + النمو × سعر الدرجة − المحقون) = ربح الدورات صافياً — يصعد بس |
| 5238 · 5260 · 5316 | `_bt_run` (`rnf` · `_pop_check` · آخر تسجيل) | 🎞️ العيّنات من `_bt_cum` · علامة لكل تسجيل بالدفتر (بعد كل بيعة يراقب الدفتر لحد ما يسجّلها) · آخر تسجيل بعد آخر نقطة علامته بالنهاية |
| 5332 · 5475 | `_bt_trade` · `_bt_detail` | «💰 ربح البيع والشراء» للشبكة بإعادة الاستثمار من `_bt_cum` · «📦 المفتوح» = الباقي (`od.q` · `od.pot`) · الإعادة نفسها بعلاماتها |
| 4092 · 3955 | `_va_control` (`va_hg_ri`) · `_va_snapshot` (`ri_now`/`rip_now`) | 💠 زر إعادة استثمار التعاوني: يكتب `set_hg_ri`/`set_hg_ri_pct` بس · الرسالة (من فترة الشبكة الجاية لو وحدة شغّالة) · الكرت: إعداد الفترة الشغّالة |
| 36515 · 36520 · 36542 | `vaHgRiChip` · `vaHgRi` · `vaHgRiPrev` | 🖥️ الشارة بصندوق الشبكة (القديم) وبالشكلين · النافذة (تشغيل/إيقاف · النسبة · ربح بيعة وحدة · متى يسري) |
| 41969 · 41970 · 37608 | `uiSkin` (`dash_skin`) · `setSkin` · ⚙️ `#skinRow` | 🃏 شكل البطاقات لهذا الجهاز: القديم (الافتراضي) · ج · ب |
| 42017 · 42025 · 42116 · 42135 · 42137 | `skOn` · `skOff` · `skinUpd` · `skinLockPaint` · `skAct` | الطبقة فوق البطاقة: تنقل الشارت/السلم/الأوامر وترجعها · ترسم بعد كل تحديث · 🔒 · كل زر يضغط زر البطاقة الأصلي · «⋯» · «🗂️ كل التفاصيل» |
| 42279 · 42307 · 42319 · 42339 | `skLadder` · `skVa` · `skRec` · `skAcc` | الرسومات: الأوامر الحية 4+4 + الشريط (والنطاق) · الهدف مقابل القيمة · حلقة الدوري + أوامره + المتوسط · المُراكِم |
| 42349 · 42432 · 42438 · 42447 | `skModel` · `skHead` · `skC` · `skB` | نموذج كل بطاقة من نصها نفسه (10 أنواع · التعاوني رسمتين جنب بعض) · القالبان ج وب |
| 35776 · 40506 · 41963 | `syncCards` · `renderAccum` · `cardLockPaint` | الربط: بعد `updCard` لكل بوت · بعد كل مُراكِم · القفل يلوّن 🔒 الشكل |
| 33293 · 33419 | CSS `.card.sk…` · `.sk-*` | الشكلان (ثيمات اللوحة · بلا تمرير جانبي) |

| المحرك (المصدر `p3368/eng_new/`) | البصمة | التغيير |
|---|---|---|
| ♾️ `main.py` · ➕ `main_plus.py` · 🎚️ `main_range.py` | `4195c621` · `232c41ff` · `08f5183f` | `place_limit_buy`: بعد «حارس الفجوة» — نزّل الشراء تحت `min_price` ⇒ `return False` (3 أسطر) |
| 🟢🔴 `recur.py` | `955f932f` | `_cl` بالثانية كاملة · `_ctl_fresh(state)` أول سطر بـ`run_cycle` |
| 💹 `vpath.py` (`p3368/vpath.py`) | `ecb011f2` | بس `_HG_MAIN_B64` = `main.py` الجديد |

## 💹🔒💠 v3.36.7 — فحص مسار القيمة الشامل (+ خللين بالمحرك) · قفل البطاقات (اختياري) · إعادة استثمار الجرد من النشر

| السطر | الاسم | الدور |
|---|---|---|
| 17323 · 17337 · 17399 | `deploy` (`_ri` · `cfg["reinvest"]`/`cfg["reinvest_pct"]`) | 💠 نسبة إعادة الاستثمار من نموذج النشر (0–100 · 100 افتراضياً · الرفض بالفصحى قبل المجلد) ⇒ الإعدادات ⇒ `launch()` يشغّل `reinvest.py` من أول لحظة · سطر تيليغرام ورسالة النشر · DEMO يتجاهلها |
| 28767 · 28773 | `control` (`clone_info`) | 📋 «انسخ الإعدادات» يحمل `reinvest`/`reinvest_pct` |
| 5627 · 5662 · 5969 | `bt_prep` · `_bt_dry_cfg` | 🧪 «💠 يعمل بإعادة الاستثمار X% من أول دورة» — الاختبار يبني إعداداته بـ`deploy()` نفسه ⇒ الصندوق يشغّل الغلاف بنفس النسبة |
| 41083 · 41091 · 41716 | `gridFormBody` · `nRiSync` · `#n_ri`/`#f_ri`/`#n_rip` | 🖥️ نموذج نشر الجرد (♾️ · ➕ · 🎚️): «💠 إعادة الاستثمار من البداية» + النسبة |
| 41957 · 42471 · 42482 · 42484 | `CLK` · `uiCardLock` (`dash_clock`) · `cardKey` · `cardLocked` · `cardLockPaint` · `cardLockDeco` · `cardLockFlip` · `cardLockAll` · `uiCardLockToggle` · التقاط `click` | 🔒 القفل لكل جهاز · زر 🔒 برأس كل بطاقة (`.lkwrap` مع الحالة) · النقرة داخل بطاقة مقفلة تنحجب قبل أزرارها (ولا طلب) · 🔒 يفتح هاي البطاقة دقيقة (كل استعمال يجدّد) · 🔓 يقفلها · كل ثانية يعيد الرسم |
| 35774 · 40427 · 37633 | `syncCards` · `renderAccum` · ⚙️ `bCLock` | `cardLockDeco` بعد بناء كل بطاقة (البوتات · المُراكِم) · «🔒 قفل البطاقات (لهذا الجهاز)» بـ«🛡️ الحماية والتشغيل» |
| 33285 · 33290 | `.lkbtn` · `.card.lk` · `.lkwrap` | الزر · أزرار البطاقة المقفلة باهتة · الحالة والقفل سوية لو التفّ الرأس |

| الاسم | سطر `p3367/vpath.py` | الدور |
|---|---|---|
| `_ctl_merge` · `_ctl_fresh` · `run_cycle` (أول سطر `_ctl_fresh(state)`) | 70 · 84 · 2458 · 2460 | 🔒 زر كتبته اللوحة بين قراءة الحالة من الملف وأول حفظ ما يضيع (الدمج يحتاج المفاتيح «مرئية» مرة — صارت تنقرا قبل أول حفظ) |
| `_cl` · `_place` · `_resolve_pending` | 330 · 338 · 374 | 🔒 رقم الأمر = البوت + النوع + **الثانية كاملة** + عدّاد (كانت «% 100000» تتكرر كل ~28 ساعة ⇒ الرد الضايع ينطابق على أمر قديم منفّذ وينحسب مرتين) |

## ♾️×💹 v3.36.6 — التعاوني: مسار القيمة تحت سعر التشغيل · الشبكة اللانهائية نفسها فوقه

| السطر | الاسم | الدور |
|---|---|---|
| 3432 · 3464 · 3474 · 3484 | `_VA_SET` (`hg_pct`/`hg_usd`/`hg_ri`/`hg_ri_pct`) · `_va_hg` · `_va_hg_nf` · `_va_hg_grid` | المفاتيح الحية · إعدادات التعاوني (الحماية + درجة + دولار — وإلا None = 🛡️ v3.36.5) · معامل الربح الصافي (`net_factor` نفسه) · أوامر الشبكة وذاكرتها من `grid/grid_state_<SYM>.json` (قراءة بس) |
| 3621 · 3821 | `va_plan` · `_va_plan_hg` | 📋 تحت سعر التشغيل جدول المسار نفسه بلا شبكة · فوقه سلّم الشبكة (سعر التشغيل × (1+الدرجة)ⁿ · كمية الدرجة · ربح الدورة الصافي) |
| 3856 · 4078 · 4242 · 4342 · 4508 | `_va_snapshot` · `_va_control` (`va_set`) · `_va_msg` · `deploy_va` · `va_plan_api` | الكرت (`hg`: on · ep · n · rel/ri · q · `c_live`/`cash` · `live` · `grid` · `last`/`hist`) · ⚙️ حقول الشبكة (`set_hg_*` · الدرجة/إعادة الاستثمار من الفترة الجاية) · ⏩ مرفوض أثناء الشبكة · الرسائل `hg_on`/`hg_sell`/`hg_off` · النشر + الرفض · جدول النشر |
| 3027 · 8978 · 46487 | `_rec_ledger_book` · `_gd_free_claims` · `delete_purge` | 📒 «♾️ مسار القيمة — ربح الشبكة #» · 🤝 العملة الحرة أثناء الفترة = الحيّة − المحجوزة ببيعات الشبكة · 🗑 ينتظر 75 دورة + يلغي أوامر الشبكة بمعرّفها من `grid/config_<SYM>.json` |
| 36245 · 36356 · 36410 · 36548 · 36574 · 36761 | `VA_HINT.grid` · `buildVaCard`/`updVaCard` (`.vatag.hgtag` · `.vahg`) · `vaSettings` (`#vs_hgp`/`#vs_hgu`/`#vs_hgr`/`#vs_hgrp`) · `vaDetails` · `vaFormBody` (`#vd_hgp`/`#vd_hgu`/`#vd_hgr`/`#vd_hgrp`) | 🖥️ العلامة «♾️×💹 تعاوني» · صندوق الشبكة · العملة والكلفة الحيّة · ⚙️ · ⚙ · 🚀 |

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
| 3432 · 3455 · 3493 · 3552 | `_VA_SET` (`guard_on`/`guard_pct`) · `_va_gd` · `_va_p0` · `_va_gd_txt` | المفاتيح الحية · الحماية تعمل؟ + البُعد (بالنسبة = `drop_pct` · بالوقت = `guard_pct` 0.5–50) · سعر البداية كما يقراه المحرك (`p0` · وإلا أول خطوة · وإلا السعر الآن) · سطر 🛡️ بالإعدادات |
| 3621 · 3679 | `va_plan` · `rebuys` | 📋 الجدول = المحرك: نفس الحالة (Q · C · المستوى · الهدف · n · التذاكر) ⇒ صفوف 🔁 إعادة الشراء بسعر كل تذكرة · صفوف 🛡️ المرفوضة · `rb_px` على البيع · `plan["guard"]` |
| 3856 · 4078 · 4242 · 4342 · 4508 | `_va_snapshot` · `_va_control` (`va_set`) · `_va_msg` · `deploy_va` · `va_plan_api` | الكرت (`guard_on` · `p0` · `above` · `rb`/`rb_n`/`rb_q` · `gd_skips` · `rb_why` · إرشاد `guard`) · ⚙️ المفتاح والبُعد · الرسائل (إعادة شراء · لا شراء فوق البداية · مؤجّلة + السبب · بيعة فوق البداية) · النشر · جدول النشر |
| 36245 · 36265 · 36312 · 36356 | `VA_HINT`/`VA_ACT` · `vaActTxt` · `vaRowAct` · `buildVaCard` | 🖥️ إرشاد 🛡️ · نص الحدث · صفوف «🔁 يعيد شراء»/🛡️ بالجدول · سطر 🛡️ بالكرت |
| 36548 · 36574 · 36747 · 36761 · 33108 | `vaSettings` · `vaDetails` · `vaGuardSync` · `vaFormBody` · `tr.rebuy`/`tr.guard`/`.vahint.guard` | ⚙️ `#vs_guard`/`#vs_gpct` · ⚙ التفاصيل · 🚀 `#vd_guard` + `#vd_gpct` (بالوقت بس) · الطلب · الأنماط |

| الاسم | سطر `p3365/vpath.py` | الدور |
|---|---|---|
| `_gd_on` · `_gd_dist` · `_p0` · `_above` | 579 · 583 · 590 · 599 | الحماية · البُعد · سعر البداية (+ البوتات القديمة: أول خطوة أو السعر الآن) · فوق البداية؟ (`px > p0·(1+1e-9)`) |
| `_rb_add` · `_rb_wait` · `_rb_tick` · `_rebuy` | 604 · 620 · 629 · 665 | تذكرة لكل بيعة فوق البداية (أوطى بمستوى · بس إذا فوق البداية) · التأجيل (60 ث · إشعار واحد لكل سبب) · فحص كل دورة بالوضعين (طافية/تحت البداية ⇒ تنمسح) · أمر الإعادة (أقصى أمر يقسّم · الميزانية · المكابح · الدولار · الغبار) |
| `_commit` · `do_step` · `settle` | 745 · 781 · 930 | `p0` بالخطوة الأولى · فرع الحماية قبل النطاق (يرفض الشراء فوق البداية — الهدف ما يتقدّم · بالنسبة المستوى ما ينحسب) · `rb` بالتسوية (بلا `_commit` · صف `rebuy`) · بيع الكل يمسح `p0` والتذاكر |

## 🧪 v3.36.0 — الاختبار على مسار تجريبي (محرك البوت نفسه بصندوق مغلق)

| السطر | الاسم | الدور |
|---|---|---|
| 4595 · 4645 · 4853 | `_bt_path` · `_BtEx` · `_BtClock` | المسار (يرجع لنفس البداية · تقلّب العملة) · المنصة التجريبية بقواعد OKX · الساعة الافتراضية (القفز لنقطة السعر الجاية · زمن الطلب) |
| 4955 · 5134 · 5149 | `_bt_fakes` · `_bt_seal` · `_bt_exec` | العالم المزيّف للمحرك (okx · requests · urllib · websocket · queue · socket · time · datetime · json) · العامل بلا شبكة · تشغيل المصدر كبرنامج رئيسي (وغلاف إعادة الاستثمار) |
| 5238 · 5441 · 5475 | `_bt_run` · `_bt_summary` · `_bt_detail` | مسار واحد بالمحرك المدمج (`engine_for`) · أرقامه (المحفظة · المحقق · العمولات · الهبوط · الرفض) · بيانات الإعادة |
| 5510 · 5546 · 5572 · 5969 | `_bt_spec` · `_bt_src` · `_bt_wallet_def` · `_bt_dry_cfg` | قواعد العملة (+ `spec.json`) · المصدر نموذج/بوت · المحفظة المقترحة · الإعدادات بالنشر الحقيقي على جذر مؤقت (داخل العامل) |
| 5627 · 5688 · 5875 · 5934 · 5949 · 6009 · 5803 | `bt_prep` · `bt_start` · `bt_status` · `bt_path` · `bt_stop` · `_bt_child` · `--holy-bt` | واجهات `/api/bt_*` · العمّال (أولوية منخفضة · اختبار وحد) · التقدّم والملخص · العامل نفسه · مدخله بنفس الملف |
| 36844 · 36850 · 36853 · 36894 · 36917 · 36949 · 41083 · 33139 | `btFromForm` · `btFromBot` · `btOpen` · `btGo` · `btResults` · `btPlayer` · `gridFormBody` · `.btov` | 🖥️ الأزرار · النافذة فوق النموذج · البدء · الملخص والأعمدة · الإعادة المتحرّكة · حقول نموذج الشبكة · الأنماط |

## 🗑 v3.35.2 — حذف بوت مسار القيمة يخيّرك (بيع العملات أو إبقاؤها)

| السطر | الاسم | الدور |
|---|---|---|
| 4003 · 4012 · 4025 | `_va_del_all` · `_va_del_set` · `_va_del_of` | ملف الحذف المعلّق `Holy_VaDelete.json` (المجلد + `bot_id`) · قراءة/كتابة ذرّية · `bot_id` غريب ينرمى |
| 4035 · 4047 · 4057 | `_va_del_abort` · `_va_del_do` · `_va_del_tick` | الإلغاء (يمسح `rq_exit` + تيليغرام) · الحذف `delete_purge` بخيط · المتابعة كل دورة: ينتظر البيع ⇐ يحذف / بقت عملات أو 15 دقيقة ⇐ يلغي |
| 4078 · 31056 | `_va_control` (`va_exit_delete`) · `notifier_loop` | يكتب `rq_exit` + المعلّق · يشغّل المتوقف للبيع بس · سطر واحد يستدعي `_va_del_tick` لبوتات مسار القيمة |
| 36487 · 36508 · 36509 · 40976 · 33120 | `vaDelete` · `vaDelSell` · `vaDelKeep` · `confirmPurge` · `.vadel` | 🖥️ النافذة بالأرقام والخيارين · 🗑 الدرج يحوّل بوت مسار القيمة لها · الأنماط |

## 👆 v3.35.1 — اضغط مستوى شراء ⇒ البيع من عنده · «لو بعت الكل هنا»

| السطر | الاسم | الدور |
|---|---|---|
| 3585 · 3621 · 4508 | `_va_sim_step` (`lot`) · `va_plan` (`at` ⇐ `up_at`/`at` · `res`/`want`) · `va_plan_api` (`dir` حي قراءة بس · `at`) | البيع بوحدة المنصة · جدول البيع من مستوى مختار · النتيجة لو بعت الكل |
| 36266 · 36312 · 36322 · 36327 | `vaPlanHTML` · `vaRowAct` · `vaPlanPut` · `vaPlanJump` | 🖥️ الجدولين + العمود + الملخص · تسميات «⏭️ يعبر»/«🔒» · يحفظ التمرير · ينزل لجدول البيع بعد الضغط |
| 36330 · 36336 · 36342 · 36809 · 33112 | `vaPlanPick` · `vaPlanLive` · `vaPlanLiveAt` · `vaPlanFetch` · `.vapltbl tr.pk` | الضغط/الرجوع · النافذة الحيّة (يعيد الحساب لما يتغيّر مركز البوت) · قبل التشغيل · الأنماط |

## 📉📈 v3.35.0 — مسار القيمة «بالنسبة» + 📋 الجدول

| السطر | الاسم | الدور |
|---|---|---|
| 3563 · 3568 | `_va_pm` · `_va_next_line` | البوت بالنسبة؟ · سطر «الخطوة القادمة» بالرسائل (موعد أو سعرا المستويين القادمين) |
| 3585 · 3621 | `_va_sim_step` · `va_plan` | 📋 خطوة المحرك حرفياً (العمولة · السنتات · أقصى أمر · الميزانية · أقل كمية · فوق الكلفة) · الجدول نزولاً لحد امتلاء الميزانية وصعوداً — قبل التشغيل أو من حالة البوت |
| 4508 · 32369 · 3856 | `va_plan_api` · `/api/va_plan` · `_va_snapshot` | جدول النشر (حساب بس) · الكرت: `plan` · `trigger` · `drop_pct`/`rise_pct` · `anchor`/`lvl` · إرشاد «wait» |
| 36241 · 36730 · 36809 | `VA_DEFP`/`VAP_HELP` · `vaTrig` · `vaPlanFetch` | 🖥️ الإعدادات المقاسة بالنسبة · اختيار «بالنسبة/بالوقت» · الجدول يتبع الحقول |
| 36266 · 36348 · 33098 | `vaPlanHTML` · `vaPlanModal` · `.vaplan` | رسم الجدول (ملخص + نزول + صعود) · نافذة «📋 جدول» الحيّة · الأنماط |

## 🛤️ v3.34.0 — بوت «مسار القيمة» (Value Averaging)

| السطر | الاسم | الدور |
|---|---|---|
| 2854 · 2941 | سطر `rec_va` بـ`_BOT_KINDS` · `_REC_USD` | 📐 النوع الجديد (عائلة `rec` · ربح دولار · `VA_SRC`) · الأنواع الدولارية بعائلة الدوري — الدفاتر والخسائر والرقابة تقرا منها |
| 3437 · 3441 · 3513 · 3524 | `_is_va` · `_va_p` · `_va_pos` · `_va_next_tgt` | التعرّف على البوت · الإعداد الحي (`set_*`) وإلا الإنشاء (= `P` بالمحرك) · الكمية/الكلفة من `lots[P]` · الهدف القادم |
| 3531 · 3856 | `_va_cfg_txt` · `_va_snapshot` | ⚙️ سطر الإعدادات بالفصحى (التقارير والكرت) · بيانات الكرت (الهدف · القيمة · الفرق · النطاق · ماذا سيفعل · المحقق/غير المحقق · الميزانية · الخطوات · العمولات) |
| 4078 · 4242 · 4342 | `_va_control` · `_va_msg` · `deploy_va` | ⏸/▶️ · ⚙️ (تحقق) · ⏩ · ✋ (البوت حي) · رسائل تيليغرام/🔔 بالفصحى · النشر (تحقق كامل · مجلد `va_<العملة>`) |
| 3108 · 3211 · 3316 · 23059 | `_rec_snapshot` · `_rec_control` · `_rec_msg` · `_gd_rec_scan` | توجيه أول سطر لدوال مسار القيمة · 🛡️ الرقابة (العنوان · الميزانية من `_va_p`) |
| 46684 · 45423 · 46682 · 32632 | `engine_for` · `_VA_B64`/`VA_SRC` · `VA_VERSION` · `/api/deploy_va` | المحرك المدمج `vpath.py` (بصمة `9149f232` — v3.36.11 💹: 👛 من المحفظة + ⚡) · نقطة النشر |
| 36239 · 36256 · 36356 · 36410 | `VA_DEF` · `vaChart` · `buildVaCard` · `updVaCard` | 🖥️ الإعدادات الافتراضية المقاسة · رسم الهدف مقابل القيمة + خط التصحيح · الكرت |
| 36510 · 36548 · 36603 · 36771 · 33079 | `vaExit` · `vaSettings` · `openDeployVa`/`vaMode` · `vaPreview` · `.card.va` | ✋ بيع الكل (النتيجة المتوقعة) · ⚙️ الإعدادات الحية · 🚀 النشر بالوضعين · المعاينة · الأنماط |

## 🏦🗞️📖 v3.33.0 — مؤشرات المحترفين · الاقتصاد والأخبار · 🌋 · الدليل بالفصحى

| السطر | الاسم | الدور |
|---|---|---|
| 16791 · 16835 · 16861 · 16888 | `PRO_FILE` · `_pro_ls` · `_pro_tk` · `_pro_pc` | 🏦 `Holy_Pro.json` · ⚖️ اللونغ/الشورت · 🐂 الشراء العدواني (عقود) · 🎲 بوت/كول — OKX العام كل 6 س |
| 16913 · 16949 | `_pro_dv` · `_pro_mv` | 🌡️ DVOL من Deribit (صفحات منذ 2021 · كل ساعة) · 🔗 MVRV من CoinMetrics (لكل عملة · «na» أسبوع) |
| 17009 · 17250 · 17280 | `_pro_*_sig` · `_pro_grade` · `_pro_volx` | الإشارات من التاريخ اللي قبل اليوم بس · 🎯 الصدق مقابل الصدفة (`_fc_grade`) · حجم الحركة بعد علامة (×) |
| 17318 · 17348 | `_pro_coin` · `_pro_rows` | 🪙 شارات العملة ⚖️🐂🔗 · صفوف كتلة «المحترفون» + 🧭 التمركز |
| 17600 · 17798 | `_pro_cal` · `_cal_row` · `_cal_name` | 📅 ForexFactory (أمريكي عالي التأثير · يتراكم) · يوم ساخن · أسماء عربية · تقلب أيام الأحداث |
| 17833 · 17884 · 17941 · 17989 · 18008 | `_dta_read` · `_pro_vix`/`_pro_us10`/`_pro_epu` · `_dxy_of`/`_pro_dxy` · `_pro_gpr` · `_pro_tone` | قارئ Stata 118/119 · CBOE/الخزانة/EPU (CSV) · DXY بمعادلة ICE من أسعار المركزي الأوروبي · GPR · GDELT |
| 18037 · 18082 · 18126 | `_mac_sig` · `_mac_rows` · `_pro_move` | 🗞️ إشارات الاقتصاد + 🧭 مزاج المخاطرة · 🌋 الحركة القادمة (العلامات المقيسة بس) |
| 18145 · 18195 · 18246 | `pro_tick` · `_pro_build`/`pro_view` · `_pro_rel` · `pro_loop` | كل مصدر بوقته · من المحفوظ · 🎯 بـ`fc_fetch` كل نص ساعة · حلقة مستقلة (ما تأخر 📊) |
| 18309 · 18554 · 18561 | `_GUIDE_SECS` · `_GUIDE` · `guide_audit` · `guide_view` | 📖 الأقسام والمداخل (38 · بالقياس) · التدقيق · `/api/guide` |
| 37748 · 37760 · 37774 · 37742 | `indPro`/`indBlk` · `indP`/`indPDet` · `openGuide`/`gdRender` · `numIso` | 🖥️ الكتلتان (تنطوي · تنحفظ) · شارات وتفاصيل العملة · نافذة الدليل · الأرقام معزولة بالنص العربي |

## 🌐🧲📐 v3.32.0 — مؤشرات السوق · التجميع والتصريف · القوة مقابل البيتكوين · قاعدة البوتات

| السطر | الاسم | الدور |
|---|---|---|
| 2825 · 2837 · 2861 | `_BOOKS` · `_BOT_KINDS` · `_kinds` | 📐 قاعدة البوتات: الدفاتر (محطات الطريق) · سطر لكل نوع (عملة الربح · العائلة · ملف الحالة · المحرك · الطريق) · القوائم منه |
| 2868 · 2889 · 2938 | `kind_route` · `kinds_audit` · `_REC_T`/`_NONGRID`/`_LOSS_T` | الطريق بكلام · الرقابة «📐 قاعدة البوتات» (أول قسم بـ`link_audit` 6577) · القوائم المنشتقة |
| 16426 · 16441 · 16462 · 16498 | `MKT_FILE` · `_mkt_stable` · `_mkt_cb` · `_mkt_cg` | 🌐 `Holy_Market.json` · 💵 DefiLlama (6 س) · 🇺🇸 كوينبيس ÷ OKX × USDT (5 د + إغلاقات يومية) · 🌐 CoinGecko (15 د + لقطة يومية) |
| 16529 · 16592 · 16616 | `_mkt_build` · `mkt_tick` · `_mkt_rel` | الصفوف + 🧭 الجو العام · ويّا حلقة المؤشرات · 🎯 صدق 💵/🇺🇸 على البيتكوين بعد 7 أيام (بـ`fc_fetch`) |
| 16663 · 16724 | `_xc_ad` · `_xc_ad_at` · `_xc_rs_at` · `xc_coin` | 🧲 A/D + OBV مقابل السعر (20 يوم) · 💪 العملة ÷ BTC (7/30 + متوسط 20) · صدق 14 يوم — بـ`fc_coin` (`out["x"]`) |
| 37734 · 37793 | `indMkt` · `indX` · `indXDet` | 🖥️ نافذة 📊: كتلة 🌐 تحت الخوف والطمع · شارات 🧲/💪 · «➕ مؤشرات إضافية» |

## 🔔💰 v3.31.1 — مركز الإشعارات الشراء/البيع بس · محفظتي بالموبايل مرتّبة

| السطر | الاسم | الدور |
|---|---|---|
| 6992 · 6994 | `_FEED_SKIP` · `feed_all` | 🔔 أسطر سجل البوت اللي ما تطلع إشعار: عبور/حجز الإيقاف · **`[انتظار مؤقت]`** (تبقى بسجل البوت 📜) |
| 42573 · 42578 · 42583 | `fxChip` · `fxRow` · `openWalletView` | 💰 صف العملة شبكة `.fxr` (الحاسوب سطر · الموبايل سطرين) · الصفر رمادي |
| 34351 | CSS `.fxr` | الأعمدة: `i n q p c v` · ≤ 600px `"i n p v" "i q q c"` · `.nofx` (USDT) · ≤ 380px |

## 🔔📊 v3.31.0 — إشعارات الأسعار لحالها · تنبيهات المؤشرات لحالها (قبل الحركة) · التطبيق 1.8

| السطر | الاسم | الدور |
|---|---|---|
| 22971 | `pxa_tick` | 🔔 حركة السعر بس (انشال منها «📊 صعود/نزول قوي») |
| — | `INA_FILE` · `INA_SENS` · `ina_cfg` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: `Holy_IndAlerts.json` · الحساسيات (هادئة · متوسطة · حساسة) · وين توصل · الحد اليومي |
| 22952 | `_ina_sq` | ⚡ الانضغاط على شموع الساعة (قراءة 📊) — `_ina_rel` و`_ina_levels` أُزيلتا v3.36.68 · ⚡ الانضغاط على شموع الساعة المسكّرة · 📏 الصدق مقابل الصدفة · 🧱 أقرب دعم/مقاومة |
| — | `ina_tick` · `_ina_send` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: 🔄 الانقلاب · ⚡ الانضغاط · 🧱 القرب ⇒ رسالة لحالها (نوع `ind` · `go=ind`) |
| — | `ina_set` · `ina_test` · `ina_view` · `ina_set`/`ina_test` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: الإعدادات والتجربة واللوحة |
| 15879 | `indic_loop` | يحدّث المؤشرات كل 5 دقائق بس إذا هي شغّالة (v3.36.68: بلا التنبيهات القديمة) |
| — | `inaPanel` | 🗑️ أُزيلت v3.36.68 (🎯 الإشارات بدلها) · كانت: القسم الثاني بـ⚙️ «📈 شريط الأسعار» |
| 47057 | `APP_APK_CODE` · `APP_APK_NAME` | التطبيق 1.8 (code 9) |
| 39180 | `pcKpi` | 📊 لوحة التقارير: `data-x` لخانة «🪙 تداول العملات الإجمالي» بالموبايل · الاسم المختصر ≥ 1280px (CSS `.pc-kpi.stats`) |

## 🖨️ v3.30.0 — التقرير المصوّر من جديد · 🪙 ربح تداول العملات · 💵 المُراكِمات يوم بيوم · 📆 الشهري × أيام الشهر

| السطر | الاسم | الدور |
|---|---|---|
| 13721 | `COINTR_FILE` · `ACCPL_FILE` · `_CT_T` | `Holy_CoinTrade.json` (تداول العملات) · `Holy_AccProfit.json` (ربح المُراكِمات) · DCA البيعي والدوري البيعي |
| 13731 · 13746 · 13781 | `_ct_events` · `_ct_backfill` · `coin_trade_tick` | كل دورة (المحرر + المعاد) بيومها · أول مرة الباقي من دفتر العملات · يشتغل ويّا `coin_ledger_tick` (نفس القفل) |
| 13858 · 13903 | `coin_trade_period` · `coin_trade_all` | لكل عملة · لكل بوت · لكل يوم — للشريط واللوحة والتقرير و`/api/ctrade` |
| 13908 · 13978 | `acc_pl_tick` · `acc_pl_period` | ربح بيع المُراكِمات بيومه (ويّا المنتهي) — يشتغل بحلقة الدفاتر وقبل «إنهاء» المُراكِم |
| 15098 · 15180 | `trade_book` · `trade_stats` | 📆 الشهري × أيام الشهر · `mtd` هذا الشهر · `months` كل شهر |
| 12476 | `profit_view(…, start_hint)` | التقرير يبدي من أول يوم بيه أي ربح · `tot.ctrade` للوحة 📊 |
| 12883 · 12905 · 13005 | `_rep_src_donut` · `_rep_map_svg` · `report_html` | 🍩 المصادر · 🗺️ لقطة الخريطة · التقرير كله |
| 32064 · 34499 · 35838 · 39180 | `/api/ctrade` · `#stCtD`/`#stCtA` · `ctModal` · `pcKpi` | الخانتين (12 خانة · 6 بالصف) · نافذة كل بوت · لوحة 📊 |

## 🔮 v3.29.0 — التوقعات من الصفر: نفس مؤشرات 📊 على شموع أطول + شارة صدقها · 🔮 بالشريط الأول فوق 📊

| السطر | الاسم | الدور |
|---|---|---|
| 18586 | `FC` · `FC_H` · `FC_TFS` · `FC_TRD` · `FC_BT` · `FC_WARM` · `FC_VER` · `_FC_X` | المدايات (يوم ← 4H · أسبوع ← 1D · شهر ← 3D · 3 أشهر ← 1W) · شموع الاتجاه · حدود فحص الماضي · نسخة الحساب · الإضافات |
| 18791 · 18848 | `_fc_cache` · `fc_candles` · `fc_candles4` · `_fc_group` | شموع اليوم (5.5 سنين) و4 ساعات (250 يوم) — التاريخ مرة وبعدها الجديد · 3 أيام وأسبوع (الاثنين) من اليومي |
| 18879 · 18908 · 18933 · 18942 | `_fc_lcf` · `_fc_lc` · `_fc_nw` · `_fc_sq` | 🧠 Lorentzian · 〰️ Nadaraya-Watson (ما يعيد الرسم) · ⚡ الانضغاط |
| 18954 · 18976 | `_fc_pack` · `_fc_read` | حزمة سلاسل لمدى واحد (📊 `_i2_series` + الاتجاه + الإضافات) · القراءة عند شمعة = 📊 `_i2_signals` + الإضافات (نفسها للحاضر والماضي) |
| 19017 · 19028 · 19046 | `_fc_vote` · `_fc_grade` · `_fc_bt` | 🗳️ «X من N» · 🎯 الشارة مقابل الصدفة (فترات مستقلة) · فحص الماضي المحفوظ (يكمّل من آخر شمعة) |
| 19100 · 19118 · 19145 | `_fc_rq` · `_fc_rcal` · `_fc_levels` | 📏 النطاق (تعيير نص · فحص نص) · 🧱 الدعم والمقاومة |
| 19159 · 19179 · 19210 | `_fc_fng` · `_fc_fund` · `_fc_track` | 😨 الخوف والطمع (12 ساعة) · 💸 التمويل (8 ساعات · 3 أشهر) · 📒 السجل الحي |
| 19242 · 19313 · 19366 · 19390 · 31955 | `fc_coin` · `fc_fetch` · `fc_api` · `fc_loop` · `/api/forecast` | عملة وحدة (4 مدايات) · كل العملات (النافذة تتعبّى وحدة وحدة) · كل نص ساعة (يبدي بعد 90 ث) |
| 34543 · 37961 · 37966 · 37999 | `#fcBtn` بالشريط الأول · `fcAlign` · `openFc` · `fcRender` | الزر فوق 📊 بنفس العرض · النافذة المختصرة (4 سطور) · التفاصيل مدى مدى |

## 🧮 v3.28.1 — خطأ الرقابة «💰 دفتر الربح» (تقريب نصيب المُراكِمات)

| السطر | الاسم | الدور |
|---|---|---|
| 2621 · 2668 | `accum_tick` | نصيب كل مُراكِم من ربح محفظته = `round(ربح × % ÷ 100, 6)` — كل واحد لحاله (ما تغيّر) |
| 14969 · 15014 | `profit_audit` · `_rt` | 🧮 «بوتات = صناديق» لكل محفظة ويوم: سماحية 1e-6 + نص مليون لكل نصيب مُراكِم · سطر التفصيل يبيّن الفرق |

## 🔮 v3.28.0 — التوقعات: يوم · أسبوع · شهر · 3 أشهر (TradingView · أحداث سابقة · الصدق · بلا إشعارات)

> ⚠️ هذا المحرك انشال كله بـv3.29.0 (TradingView · أشبه الأيام · `_fc_features` · `_fc_predict` · `_fc_eval` …) — شوف قسم 🔮 v3.29.0 فوق. الأسطر القديمة بـ`git show 2f447f8:MAP.md`.

## 🔐 v3.27.0 — الخريطة · ⛶ · البصمة تفتح اللوحة · التطبيق 1.7 · ويندوز 1.2

| السطر | الاسم | الدور |
|---|---|---|
| 39809 · 39907 | `openFlow` · `flHL` | الخريطة تنفتح من جديد والماوس على مربع قبل البيانات ⇒ بلا «reading 'lines'» |
| 34491 · 38277 · 38280 | زر `#bFs` · `fsOk` · `fsSync` · `fsToggle` | ⛶ شاشة كاملة بالحاسوب بس · 🗗/Esc يرجّع |
| 27163 · 27166 · 27190 · 27204 | `_BIO_TRY` · `app_bio_set` · `app_bio_reset_all` · `app_bio_check` | مفتاح البصمة لكل موبايل (sha256 بس) · يتمسح مع تغيير كلمة السر · الفحص |
| 32159 · 32711 | `/api/app/bio_unlock` (قبل كلمة السر · 6/10 دقائق) · `/api/app/bio` (enroll/off · بجلسة) | البصمة ⇒ نفس جلسة كلمة السر |
| 31505 · 38273 | صفحة كلمة السر `bio()` · `appBioSync` | التطبيق: زر البصمة يطلب وحده · الربط/الفك وحده حسب القفل |
| 39725 · 47054 · 47057 | `openWinPanel` · `WIN_EXE_*` · `APP_APK_*` | ويندوز 1.2 (code 3 · نافذة عادية) · التطبيق 1.7 (code 8) |

## 🔔 v3.26.9 — النزول البطيء · بعد إعادة التشغيل · رسم أخف · 🎮 · الكروت «C» · التطبيق 1.6

| السطر | الاسم | الدور |
|---|---|---|
| 22914 · 22921 · 22971 | `PXA_SENS` (h4/k4) · `PXA_COOL4` · `pxa_tick` | نافذة «خلال 4 ساعات» + تبريدها · أي إشعار بالاتجاه يسكّتها 4 ساعات |
| 22946 · 23746 | `pxa_seed` · `ticker_loop` | بعد إعادة التشغيل: سجل الدقائق من شموع OKX العامة (مرة لكل عملة) |
| 38223 · 38257 | `Tape` · `glide`/`halt`/`cover` | الحركة الثابتة على كرت الشاشة (Web Animations) · جافاسكربت بس للسحب/التوقف/60·30 |
| 38283 · 38288 · 38286 · 38289 | `coverSync` · `coverWatch` · `scrollWatch` · `pulseBeat` | نافذة/صفحة فوق اللوحة ⇒ الحركة توقف · التمرير يوقف الكرات · نقطة «مباشر» مع كل تحديث |
| 41767 · 41774 · 41776 | `gpuInfo` · `hzProbe` · `gpuFill` | ⚙️ «الفريمات»: 🎮 كرت الشاشة أو المعالج + سرعة الشاشة (ويندوز: وين ترفعها) |
| 33243 · 35748 · 35757 | CSS «C» · `rowsFit` · `icFor` | الأيقونة بدائرة · الأرقام 14px · 2 بالصف · المربع الوحيد ياخذ السطر |
| 47057 | `APP_APK_*` | التطبيق 1.6 (code 7 · نغمة «قطرة») |

## 📈 v3.26.8 — الأسعار بلا وميض · الكروت بنمط واحد · الفريمات · التطبيق 1.5

| السطر | الاسم | الدور |
|---|---|---|
| 35181 · 35205 | `updCard` · سعر الكرت | لون بس لما يتغيّر الاتجاه · السعر ينكتب مرة لكل تغيّر (بلا `priceFlash` ولا `offsetWidth` ولا `spring`) |
| 38293 · 38313 · 38318 · 38322 | `LIVE` · `livePx` · `liveFlush` · `tkWrite` | السعر اللحظي ينحفظ ⇒ دفعة ≤4/ث على إطار ⇒ كاتب واحد يغيّر بس اللي تغيّر · لمحة لون ≤ مرة/1.5 ث · عرض ثابت |
| 38223 · 38251 · 33974 | `Tape` · `measure` · CSS | العرض ينقاس بـ`ResizeObserver` (مو كل إطار) · `fpsSkip` · `contain` على الشريط · لمحة اللون بانتقال |
| 33230 · 35748 | CSS الكروت · `rowsFit` | نفس الخلفية/الحافة/الشارة (`.ctag`)/المربّعات/الحشوة لكل الأنواع · القيمة الطويلة تاخذ السطر |
| 39540 · 41752 · 41765 · 41785 | `appStat` · `uiFps` · `setFps` · `fpsSkip` | ⚙️ «الفريمات» 240/120/60/30 (افتراضي 120) · بالتطبيق `HolyApp.setFps` · 60/30 تخفف حركات اللوحة |
| 39639 · 47057 | سطر 🔐 بـ📱 · `APP_APK_*` | `HolyApp.setLock` · التطبيق 1.5 (code 6) |

## ✨ v3.26.7 — 🔔 الإشعارات بـ⚙️ · الضغط يفتح التطبيق · فحص تيليغرام انشال · لمعة الشعار · التطبيق 1.4

| السطر | الاسم | الدور |
|---|---|---|
| 46813 | `books_audit` | انشال منه «تقرير تيليغرام = لوحة التقارير» (إنذار كاذب: يوم مقابل أسبوع بعد 62 يوم) |
| 29755 · 22925 · 32329 | `app_feed_push(text, go, kind)` · `_pxa_send` · `pxa_get` | إشعار السعر للتطبيق `k=price` بلا `go` (الضغط يفتح التطبيق) · قراءة اللوحة |
| 37801 · 37806 · 37807 · 38125 | `pxaPanel` · `pxaRender` · `pxaLoad` · `openTicker` | لوحة 🔔 بـ⚙️ «📈 شريط الأسعار» (`#tk_pxa`) |
| 31308 · 31383 · 32931 | `brand_word_svg(glint)` · `brand_fill` · CSS | الكتابة + نسخة متوهّجة بقناع متحرك (`…Lg/Lm/Lf` · `data-glint`) · `--glint` حسب `html[data-mood]` |
| 37721 · 37718 · 37707 | `glintInit` · `glintRun` · `indBtnSync` | يسلّح الحركة ويشغلها كل 7 ث (توقف: مخفي/خفيف/تقليل الحركة) · مزاج السوق من ملخص المؤشرات |
| 47057 | `APP_APK_CODE/NAME/B64` | التطبيق 1.4 (code 5) |

## 🔔 v3.26.6 — «📊 المؤشرات» بالشريط الثاني · «الخوف والطمع» جوّا النافذة · إشعارات الأسعار

| السطر | الاسم | الدور |
|---|---|---|
| 22914 · 22924 | `PXA_SENS` · `pxa_cfg` | الحساسيات الثلاث (15 د · ساعة · × ATR · درجة 24 ساعة) · الإعداد من app_cfg (`pxa_on` · `pxa_sens` · `pxa_ch` · `pxa_ind` · `pxa_cap`) |
| 22936 · 22971 | `_pxa_ago` · `pxa_tick` | السعر قبل N ثانية من عيّنات الدقيقة · الجولة: ساعة/ربع (تبريد 90 د · الضعف 1.8×) · درجات 24 ساعة · المؤشرات (6 س) · الحد اليومي · السجل |
| 22925 | `_pxa_send` | رسالة وحدة للجولة ⇒ تيليغرام (plain) · التطبيق (`go=ind`) · 🔔 المركز · يحترم الكتم |
| 22918 · 22933 · 22934 | `pxa_set` · `pxa_test` · `pxa_view` | أفعال `/api/control` (تشغيل/إطفاء · الحساسية · القناة · المؤشرات) · 🧪 التجربة · العرض للنافذة |
| 23746 · 29755 · 15852 · 16386 | `ticker_loop` · `app_feed_push` · `indic_view` · `ind2_view` | الحلقة تشتغل لو الشريط أو الإشعارات شغّالة · `go` للتطبيق · `sum` للزر · `pxa` بالنافذة |
| 34544 · 37707 · 37726 · 37801 · 37806 · 37807 · 39565 | الزر · `indBtnSync` · `indFng` · `indAl` · `pxaSet` · `pxaTest` · `holyGoNow` | الزر أول عنصر بالشريط الثاني (⬆️/⬇️) · بطاقة «الخوف والطمع» فوق · لوحة 🔔 · ضغطة إشعار الموبايل ⇒ 📊 |

## 📊 v3.26.5 — «المؤشرات» (زر فوق «الخوف والطمع» · 10 مؤشرات · الدقة المقاسة)

| السطر | الاسم | الدور |
|---|---|---|
| 15902 | `_IND2_K` | العشرة: المفتاح · الاسم · الأيقونة · الوزن الأساسي · شنو يفحص بسطر |
| 15955 · 16006 · 16035 · 16049 | `_i2_series` · `_i2_vp` · `_i2_avwap` · `_i2_pivots` | السلاسل (ATR · RSI · MACD · ADX ±DI · Supertrend · CMF) · Volume Profile · Anchored VWAP · قمم/قيعان |
| 16060 · 16180 · 16192 | `_i2_signals` · `_i2_verdict` · `_i2_backtest` | إشارة كل مؤشر (−1..+1 + سطر) — نفس الدالة للحاضر والماضي · الحكم · دقّة كل مؤشر والأوزان (أول 60%) ودقّة المعدل (آخر 40%) |
| 16235 · 16248 · 16262 | `_i2_candles` · `_i2_taker` · `_i2_book` | OKX العام: شموع · حجم الشراء/البيع · دفتر الأوامر ±1% |
| 16276 · 16325 · 16365 · 15879 | `ind2_coin` · `_i2_track` · `ind2_fetch` · `indic_loop` | عملة وحدة · الدقّة الحيّة (`Holy_Indic.json`) · كل عملات الشريط · بالحلقة كل 5 دقائق |
| 16386 · 16408 · 31959 | `ind2_view` · `ind2_api` · `/api/indicators` | العرض (لو ما انحسب ⇒ يبدي بالخلفية) |
| 34543 · 37707 · 37810 · 37817 | الزر · `indBtnSync` · `openInd` · `indRender` | الزر فوق «الخوف والطمع» (عرضه = عرضه) · النافذة · البطاقات والتفاصيل والدعم/المقاومة |

## 🔗 v3.26.4 — كل الأنواع بـ«سجل أرباح اليوم» · 🔗 الترابط بالرقابة · قاعدة الترابط

| السطر | الاسم | الدور |
|---|---|---|
| 15402 · 15403 | `_BOT_KINDS` · `_key_type` | سجل الأنواع السبعة (اسم · أيقونة · دولار/عملة · مصدر الصفقات · وحدة العدّ) — **نوع جديد ينضاف هنا (قاعدة الترابط)** · نوع بوت من مفتاح الدفتر (حي/محذوف) |
| 15420 | `bot_day_events` | كل صفقة لبوت بيوم من نفس مصدر رقمه (الجرد: 🔴 × المعامل · 💠 · ⚡ — DCA والدوري: `cycles_log`) |
| 15499 · 15570 · 23779 | `trade_log` · `released_log` · `_today_parts` | السطور لكل الأنواع · `bots` (رقم كل بوت وسطوره · `gone` · `orphan` · `diff`) · `coin_bots`/`coin_rows` · المحرر: نوع كل سطر · المتوقّع للمُراكِم اللي يبدي بيوم جاي 0 · `day_full` من محرّك 🔄 |
| 11623 · 11854 · 11872 · 11556 · 31961 · 46940 | `link_audit` · `_gd_link_scan` · `link_now` | الأقسام السبعة (الأنواع · سجل اليوم · التداول · المحرر · الدفتر ⇄ البوتات · العملات · الدفاتر) · بجولة `guard_scan` · ❌ ⇒ `_gd_event(kind="link")` وينحلّ لحاله · `/api/link_audit` · `LINK_AUDIT.md` بالتقرير التشخيصي |
| 38067 · 38069 · 38081 | `dlFlt` · `dlRows` · `dlRender` | نافذة «🧾 سجل أرباح اليوم» — قوائم `.dl-*` (عمودين ≥700px) · فلتر لكل بوت · سطر «✅ مجموع صفقات كل بوت = رقمه» |
| 38530 · 38474 | قسم 🔗 بنافذة الرقابة · `linkNow` | «🔗 الترابط والحسابات» (`details.lk-sec` لكل قسم · الغلط مفتوح) · زر «🔄 افحص الترابط هسه» |

## 🗺️ v3.26.3 — «📥 الربح المحرر» = «محرر اليوم» · 💵 المبالغ جنب النسب · 📜 «السجل» بكل الكروت

| السطر | الاسم | الدور |
|---|---|---|
| 14682 · 14746 · 14826 · 14860 | `flow_view` | `ltd` = سطور الدفتر لليوم لكل محفظة · `wday = day_profit_w(...)` · `rel` = `today` · `wait` (من الدفتر) · `src` (منين إجا · 🗑️ `gone`) · `split[].usd` · `rest_usd` · بالرجوع: `today_all` · `today_untag` |
| 6727 · 32050 | `acc_log` · `/api/acc_log` | سجل المُراكِم (قراءة بس): `days`/`dpct` · `buys` (+`hid`) · `sells` · `moves` · `wlog` · `cout` · تنبيهات `journal_query(bot=…, lv="warn")` |
| 39853 · 39865 · 39966 | `flRel` · `flRender` · `flInfo` | 💵 `.fl-am` جنب كل نسبة · «🗑️ منه … من بوت انحذف اليوم» · الشريط من `today_all` · النافذة: «📋 منين إجا» + «📊 التوزيع» بعمود المبلغ |
| 36237 · 37109 · 40373 | `recHist` ⇒ `botHist` · `accLog` | نافذة السجل لكل الأنواع (`BT_LBL`) · نافذة سجل المُراكِم (لون لكل نوع) |
| 35162 · 37262 | الأزرار | الشبكة `.cbtns2` (`hist` · `.ri` ⇒ 3+3) · DCA `.dcaopts.x3` (`dhist`) · المُراكِم `alog` |

## 🔢 v3.26.2 — أرقام الأوامر مثل ما تقراها OKX (الدوري · DCA · المُراكِم) · كسر خروج الدوري

| السطر | الاسم | الدور |
|---|---|---|
| 2281 · 2290 | `_acc_fmt_qty` (+ هامش ضجيج) · `_okx_num` | كمية المُراكِم على خطوة العملة ⇒ نص خانات عادية (مو «3e-05») |
| 2353 · 2459 | `acc_sell_now` · `acc_buy_now` | `sz` = `_okx_num(…)` |
| 45244 · 43985 · 44176 | `_REC_B64` · `_DCA_B64` · `_DCAB_B64` | المحركات المدمجة الجديدة — مصادرها بالـDevKit: `recur/recur.py` · `p3262/patch_engines.py` |

**بالمحركات (أسطر ملفاتها):** `recur.py` — `_num` 215 · `_spec_retry` 235 · `_place` 337 (الرفض نفسه مرة كل 10 دقائق) · `close_step` 798 (`hold` دقيقة · `_close_dust` · رفض الكمية بعد بيع جزء ⇒ يكمل) · `_SIZE_REJ`/`DUST_USD` 889 · `_close_dust` 893 — `dca.py` · `dca_buy.py` — `_num` 216 · `_spec_retry` 236 (بأول حلقة `run_cycle`) · كل `place_order` بـ`_num`.

## 💻 v3.26.1 — ويندوز 1.1 (إشعارات) · أندرويد 1.3 · البطاقات (المُراكِمات · الترتيب المحفوظ)

| السطر | الاسم | الدور |
|---|---|---|
| 31423 · 31438 | `win_exe_for(url, tok)` · `win_pair(ip)` | الفتحة `عنوان \0 مفتاح \0` · كل تنزيل = حاسوب مربوط (`app_pair` · `win-…` · المهملة: 7 أيام · آخر 2) |
| 31840 | `/app/holy.exe` | جلسة ⇒ `win_pair` · البرنامج بمفتاحه ⇒ نفس المفتاح · السجل «🔔 انربط» (بلا المفتاح) |
| 30405 | `app_pair` · `app_dev_watch` | «💻 حاسوب انربط» · حاسوب ساكت ⇒ سطر هادئ |
| 35758 · 35313 · 35309 | `syncCards` (العدّاد «N بوت · M مُراكِم») · `applyFilter` (يحفظ) · استرجاع `dash_sort`/`dash_q` | 💾 الترتيب بالجهاز · البحث بالجلسة |
| 40380 | `renderAccum` · `ACC_N` | بلا الملاحظة السمائية · البحث/الترتيب على بطاقات المُراكِم (ورا البوتات) |
| 39605 | `appRender` (🙈 `HolyApp.watchSettings` · `watchHidden`) | نافذة أندرويد — الحواسيب تبين بقائمة الأجهزة بلا تحذير «ساكت» |
| 39725 · 39753 | `openWinPanel` · `winUnpair` · `IN_WIN` (`?go=`) | نافذة ويندوز: الحواسيب المربوطة · فصل · 🧪 |
| 39554 | `holyGoNow` (`app` · `win`) | روابط مباشرة لنافذتي التطبيقات |
| 47054 | `WIN_EXE_CODE` 2 · `WIN_EXE_NAME` 1.1 · `WIN_EXE_B64` · `APP_APK_*` (4 · 1.3) · `BRAND_ICO_B64` (كلاسيكي) | المدمج — المصادر بالـDevKit: `win/` · `android/` · `brand/` |

## 🎨 v3.26.0 — الهوية · انميشن البداية · حركة التحميل · برنامج ويندوز · الأوامر مرة وحدة

| السطر | الاسم | الدور |
|---|---|---|
| 29243 | `ex_open_counts` (+ `balances_once`: `oid_b`/`oid_s` · `overview`: `ex_b`/`ex_s`) | «الأوامر المنشورة»: اتحاد أرقام أوامر OKX للبوتات الموجودة — كل أمر مرة وحدة |
| 31308 · 31331 · 31342 | `BRAND_WORD` · `BRAND_MARK` · `_brand_shadow` · `brand_word_svg` · `brand_mark_svg` · `brand_tile_svg` | الكتابة الرفيعة (خطوط · خيال طويل بقناع) · الشعار (ساقين · جسمين · صاعد — كل خط باسمه للحركة) · اللوح المحفور |
| 31383 · 31546 | `brand_fill` · `_login_page` · `_page_cache` | يبدّل `__BRAND_*__` بالصفحة والدخول (مرة لكل نسخة) |
| 31359 · 31369 · 31895 | `brand_favicon_svg` · `brand_ico` (`BRAND_ICO_B64`) · `/favicon.svg` · `/favicon.ico` | أيقونة التبويب/النافذة (بلا دخول) |
| 31496 | `#splash` (+ CSS `spDraw` · `spWipe` · `spOut`) | انميشن البداية — مرة بالجلسة · ما يمنع الضغط |
| 34882 | `busySet` · `api(path, body, quiet)` · `LDR()` · `dlFile` | ⏳ الشعار يتحرك بأي تحميل > 0.18 ث (`html.busy`) · التحديث الدوري ساكت |
| 39433 | `brandWordCanvas` (`BRAND_WORD_JS`) | الكتابة على بطاقة الأرباح (كانفس) |
| 31401 · 31415 · 31423 · 31840 | `win_exe` · `win_url_ok` · `win_exe_for` · `/app/holy.exe?u=` · `/api/app/info` (`win`) | 💻 برنامج ويندوز: يكتب العنوان بالفتحة (`WIN_URL_TAG`) وينزّله (جلسة اللوحة) |
| 39725 | `openWinPanel` · `winDownload` · `IN_WIN` (`?holyapp=win`) | نافذة ⚙️ ⇐ 💻 برنامج ويندوز |
| 47053 | `BRAND_ICO_B64` · `WIN_EXE_CODE` · `WIN_EXE_NAME` · `WIN_EXE_B64` · `APP_APK_*` (1.2) | المدمج — مصادرها بالـDevKit: `brand/` · `win/` · `android/` |

## 🤝 v3.25.5 — الرصيد الحر · رفض الخروج · تنبيه الإنشاء · اليوم الخسران

| السطر | الاسم | الدور |
|---|---|---|
| 8978 | `_gd_free_claims` · `_FREE_T` | اللي يحتاجه كل بوت **حر** بالمحفظة {عملة: كمية} (الدوري · DCA · بيعات الشبكة الافتراضية) — الرقابة وتنبيه الإنشاء |
| 23193 | `_gd_cover_scan` (بعد `_gd_rec_scan` بـ`guard_scan`) | لكل محفظة × عملة: المطلوب حر ≤ `availBal` · قراءتين · `cov:<محفظة>:<عملة>` · يكتب فحص «💰» بكرت الدوري |
| 23158 | `_gd_rec_scan` (`xfail`) | سطر «❌ … بالمحفظة للخروج» بآخر 20 دقيقة ⇒ 🔴 تنبيه |
| 9042 · 32034 · 38356 | `coin_users` · `/api/coin_users` · `shareCheck` | تنبيه نماذج الإنشاء (الشبكة · DCA · الدوري · المُراكِم) |
| 14944 | `_loss_day` (داخل `profit_audit`) | دليل خسارة بيوم المحفظة ⇒ الفرق موضّح مو ❌ |

## 📉 v3.25.4 — تبويب الخسائر (يحسب بس) · 🔢 علامات «انسلّم»

| السطر | الاسم | الدور |
|---|---|---|
| 6139 | `LOSS_FILE` (`Holy_Losses.json`) · `LOSS_SRC` · `_loss_load` | السجل: `since` · `items` · `done` (كل خروج انقرا) · `lots` (لقطة أوامر الدوري) |
| 6152 | `_loss_split` | خروج يدوي لأكثر من أمر بالدوري ⇒ نتيجة كل أمر من نفس التنفيذ |
| 6192 | `loss_tick` | يقرا الخسائر الجديدة (DCA · الدوري · بيع المُراكِم) — قراءة بس · `ledger_loop` + `delete_bot` |
| 6344 · 32043 | `loss_view` · `/api/losses` | لكل محفظة ($ + عملات + ≈$ + منين) · القائمة بالفلاتر |
| 46845 | `_loss_audit` (داخل `books_audit`) | كل خروج بخسارة انقرا · ولا خسارة مكررة |
| 34535 · 38416 | زر `bLoss` · `openLosses` · `lossRender` · `lossSet` | الصفحة (بين الرقابة والإعدادات) |
| 6411 · 13634 · 14171 | `accum_coin_handoff` (`live_h`) · `coin_ledger_tick` (`live_g`) · `profit_tick` (`cseen`) | علامات «انسلّم»: اللي لسه بسجلات البوتات ما ينمسح |

## 🔧 v3.25.3 — إصلاحات DCA (اللوحة) · 🧹 كسور الدوري

| السطر | الاسم | الدور |
|---|---|---|
| 3663 · 3630 · 20487 | `_ENG_SCRIPTS` · `_is_eng_cmd` · `bot_pids` · `kill_external` · `kill_all_bot_procs` | كل محركات البوتات (+ `dca.py`) عمليات بوت — مقصورة على مجلدات البوتات |
| 8105 · 8132 | `DCA_TG_FILE` · `_dca_tg_get` · `_dca_tg_set` · `_dca_finish_scan` · `notifier_loop` | مؤشرات إشعار DCA محفوظة (`c|<مجلد>` آخر دورة · `f|<مجلد>` آخر دورة انتهت) |
| 1000 | `bot_snapshot.rate_daily` | DCA: `total_coin_profit` ÷ الأيام |
| 8855 · 8799 | `_gd_rungs(st, is_dca, buy)` · `_GD_RX_DCA_FILL` · `_gd_apply` (`t_prev`) | الرقابة: درجات DCA الشرائي شراء · تنفيذاته · إغلاق الدورة مو «✂️» |
| 46364 | `start_all_bots(user)` | الزر يمسح «آخر دورة» · الإقلاع يترك المنتهي واقف |
| 3191 | `_rec_snapshot.dust` + `recDetails` | 🧹 كسور تنتظر الخروج الجاي (المحرك: `close["D"]` · `cycles_log[].dust_in`) |

## 🛡️ v3.25.2 — الرقابة على البوت الدوري · 📱 التطبيق 1.1 (الإشعارات والتطبيق مسكّر)

| السطر | الاسم | الدور |
|---|---|---|
| 23059 | `_gd_rec_scan` · `GUARD_REC_GRACE` · `GUARD_REC_PEND` | فحص كل بوت دوري بكل جولة (قراءة فقط): الحسابات · الدفاتر · أمر معلّق · الموعد · حد الأمان · أمر قاعد بالمنصة · العمولة · رفض الخروج (`xfail`) · (تغطية المحفظة انتقلت لـ`_gd_cover_scan` على الرصيد الحر v3.25.5) — أحداث `rec:*` · سجلات (انحلّت · تغيّر حالة · ملخص يومي) · `g["rec"]` |
| 11510 | `guard_scan` (+) | ينادي `_gd_rec_scan` بعد `_gd_trade_scan` |
| 11892 · 12092 | `guard_view` · `guard_report_lines` (+ `rec`) | نافذة الرقابة · التقرير التشخيصي: قسم «🔁 البوتات الدورية — فحص كل جولة» |
| 38541 | `guardRender` (قسم `RC`) | الواجهة: كل بوت دوري وفحوصه ✅/❌ |
| 12138 · 12165 | `app_dev_watch` · `APP_SILENT_SEC` (من `guard_loop`) | 📱 موبايل مربوط سكت 30 دقيقة ⇒ سطر بالسجلات · رجع ⇒ سطر |
| 39623 | `appRender` (صف «🚀 والتطبيق مسكّر») | صحة المراقب (آخر سحب) · نوع الموبايل · زر `HolyApp.bgSettings()` · «⚠️ ساكت» بالأجهزة |
| 47052 | `APP_APK_CODE` = 2 · `APP_APK_NAME` = 1.1 | التطبيق المدمج — المصدر بالـDevKit ⇐ `android/` (`Feed` · `Keep` · `KeepJob` · `Oem`) |

## 🔁 v3.25.1 — الدوري: البيعي بالدولار · 📏 النطاق · 💸 العمولات · الخريطة/الإشعارات ⇐ الكرت · التقرير المطبوع

| السطر | الاسم | الدور |
|---|---|---|
| 3094 | `_rec_range` | 📏 النطاق (أدنى، أعلى): الحالة (من الكرت) وإلا الإنشاء · 0 = بلا حد — نفس قاعدة المحرك `_range` |
| 3108 | `_rec_snapshot` (+) | `lo` · `hi` · `in_range` · `fees` · `fee_usd` · `fee_other` · `fee_rate` (%) · `amt_usd` · `unsure` (🔒 أمر ينتظر التأكيد) · المستثمر بالدولار للبيعي الجديد |
| 3211 | `_rec_control` (+ `rec_range`) | يكتب `lo`/`hi` حقول تحكم (يتحقق: أرقام · أدنى < أعلى) — مسموح والبوت طافي |
| 3316 · 12331 | `_rec_msg` · `_pv_cfg_txt` | رسالة تخطّي النطاق · سطر «💸 العمولة» · وحدة المستثمر/الحد · الإعدادات بالدولار والنطاق |
| 24625 | `deploy_rec` (+) | `lo`/`hi` (أدنى ≥ أعلى ⇒ رفض) · `amt_usd: True` · حد OKX بالطرفين (المبلغ ÷ السعر) · رسالة الحد بالدولار |
| 6994 | `feed_all` | كل إشعار بوت يحمل `dir` ⇒ الجرس يفتح الكرت |
| 13005 | `report_html` | 🖨️ قسم «البوتات الدورية (الآن)» · تسميات «بوت بالدولار/ربحت البوتات/حصة كل بوت» |
| 45420 | `REC_SRC` (v3.25.1) | المحرك: `_place`/`_resolve_pending` (مرة وحدة بالضبط) · `_fee_net`/`_fee_book`/`_fee_rate` · `_amt_usd` · `_range` — المصدر بالـDevKit ⇐ `recur/recur.py` |
| 36012 | `recAmt` · `recEx` · `recRng` | مبلغ الأمر بوحدته ($ للبيعي الجديد) · المستثمر/الحد بوحدته · نص النطاق |
| 36098 · 36223 | `updRecCard` (+ صف النطاق والعمولات) · `recRange` | الكرت · نافذة تعديل النطاق |
| 37199 | `recPreview` · `recFormBody` · `openDeployRec` | حقلين النطاق · البيعي بالدولار · تحذير أدنى ≥ أعلى |
| 39953 · 39966 | `flRec` · `flInfo` | 🗺️ حالة البوت الدوري الكاملة بنافذة الخريطة + «🤖 افتح الكرت» (`holyGo('bot:'+key)`) لأي بوت |
| 35093 · 39551 | `renderNotif` · `holyGo` | 🔔 إشعار البوت (`.nitem.ngo`) ينضغط ⇒ كرت البوت يومض |

## 🔁 v3.25.0 — البوت الدوري (اللوحة) · مصدر المحرك بالـDevKit ⇐ `recur/recur.py`

| السطر | الاسم | الدور |
|---|---|---|
| 2820 | `_REC_T` · `_NONGRID` · `_is_rec` | الأنواع `rec_buy`/`rec_sell` · «بلا سلّم شبكة» (DCA + الدوري) — ولا تدقيق سلّم ولا غلاف إعادة استثمار الشبكة |
| 2965 · 2973 | `_rec_held` · `_rec_rs` · `_rec_ri_pct` | 💠 المعاد استثماره داخل البوت (الحصّالة + حصّته بالأوامر) · لقطة بشكل `_ri_state_of` للتقارير والخريطة |
| 2987 · 3014 | `_rec_handoffs_of` · `_rec_coin_events` | العملة المحرّرة ⇒ المُراكِم/المحفظة (موجب بس) · أحداث دفتر العملات (بند «rec» — الخسارة تنقص) |
| 3027 | `_rec_ledger_book` (من `ledger_tick`) | الدفتر اليومي: محرر كل صفقة شرائي + دولار السحب · `rec_tr` = تداول اليوم (n محرر · r معاد استثماره · c صفقات) · `rec_seen` |
| 12405 | `_pv_per_rows` (فرع `rec_tr`) | محرّك الأيام: الدوري ربح تداوله من دفتره (السحب بالمحرر بس) |
| 3108 | `_rec_snapshot` | بيانات الكرت (`b.rec`): كل أمر بهدفه و«لو طلع هسه» · المعدل · المستثمر/الحد · 💠 · الموعد الجاي · آخر الأحداث |
| 3211 | `_rec_control` (من `control` — أفعال `rec_*`) | `rec_sell` · `rec_withdraw` · `rec_now` (البوت شغّال بس) · `rec_pause/resume` · `rec_ri` — حقول تحكم بس (`save_state_keys`) |
| 3316 · 3382 | `_rec_msg` · `_rec_notify` (من `notifier_loop`) | تيليغرام لكل حدث (أمر · خروج · تخطّي · سحب) مرة وحدة — `Holy_RecNotify.json` |
| 6107 | `_rec_audit` (من `books_audit`) | هوية إعادة الاستثمار · الربح = المحرر + المعاد استثماره · الدفتر مقابل البوت |
| 24625 | `deploy_rec` · `/api/deploy_rec` | النشر والتحقق (هدف ≥ 0.2% · حد الأمان · الساعة · حد OKX) · `bot_id` = معادلة المحرك |
| 45420 · 46684 | `REC_SRC` · `REC_VERSION` · `engine_for` | المحرك المدمج ⇒ `recur.py` بمجلد البوت |
| 36019 · 36098 | `buildRecCard` · `updRecCard` · `recLotRow` | الكرت (قائمة الأوامر أو المعدل) |
| 36170 · 36186 | `recSell` · `recWithdraw` · `recRi` · `recNow` · `recPause` · `recPower` · `recHist` | أزرار الكرت ونوافذها (الخسارة تأكيد أحمر · ⏹ يطلب تأكيد) |
| 37145 · 37199 · 37116 | `openDeployRec` · `recPreview` · `recDetails` | نافذة النشر وملخصها · التفاصيل |

## 📱 v3.24.0 — تطبيق أندرويد (اللوحة) · المصدر نفسه بالـDevKit ⇐ `android/`

| السطر | الاسم | الدور |
|---|---|---|
| 29755 · 29730 · 29714 | `app_feed_push` · `_app_short` · `_app_go` | كل إشعار تيليغرام ⇒ مختصر للموبايل (بس لو في جهاز · بلا تكرار 3 ساعات) · النوع والربح ووين يفتح |
| 30393 | `app_feed_wait` | السحب الطويل (≤ 55 ثانية) — يرجع لحظة ما يجي إشعار |
| 27128 · 27147 | `app_pair` · `app_dev_auth` · `app_unpair` · `app_devices` | ربط الموبايل (مفتاح · sha256 بس) · المفتاح يفتح الإشعارات والتنزيل فقط |
| 31815 · 32707 | `Handler._app_get` · `/api/app/pair` · `/api/app/devices` | `/api/app/feed` · `/api/app/info` · `/app/holy.apk` (قبل حارس الدخول) · الربط والقائمة والتجريبي (بالدخول) |
| 30530 · 47054 | `app_apk` · `APP_APK_CODE/NAME/B64` | الـAPK الموقّع المدمج (يتحدّث بـ`android/tools/embed_apk.py`) |
| 39601 | `openAppPanel` · `appRender` | ⚙️ ⇐ 📱: بالمتصفح زر التنزيل والخطوات · داخل التطبيق حالته وأزراره · الأجهزة المربوطة |
| 39551 · 39572 | `holyGo` · `holyBack` | الإشعار انضغط ⇒ مكانه · زر الرجوع يسكّر اللي فوق |
| 39542 · 39586 | `holySave` · `holyCopy` · `appAuto` | الحفظ/النسخ عبر التطبيق لو موجود · الربط وحده أول دخول |

## 🖼️ v3.23.3 — بطاقة الأرباح (صورة بس لما تطلبها)

| السطر | الاسم | الدور |
|---|---|---|
| 29636 · 32738 | `tg_photo` · `/api/card_tg` | صورة لتيليغرام (sendPhoto multipart · حتى لو مكتوم) · يقبل PNG ≤ 8MB · ما تنكتب بالسجلات |
| 39370 · 39385 | `cardOpen` · `cardRender` | النافذة (الفترة · الاختيارات · المعاينة) · يجيب `/api/profit` (و`/api/flow` لو الصندوق مختار) |
| 39402 | `cardModel` | النصوص والأرقام (نفس المصادر) · 🔒 وضع المشاركة · عزل الأرقام بالنص العربي |
| 39443 | `cardDraw` | الرسم على canvas (1080 عرض) · الخلفية بالطول النهائي |
| 39522 | `cardTg` · `cardSave` · `cardShare` | تيليغرام · حفظ PNG · مشاركة الموبايل |

## 📱 v3.23.2 — خانات الأرباح بالموبايل: عمودين بلا سحب · شريط بسطر واحد (الواجهة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 33944 | CSS `@media (max-width:760px)` للـ`.stats` | عمودين · `order` (كل خانة يمّ إجماليها) · شريط 32 بكسل · `data-s` بـ`::before` · بلا `.spk` · ≤ 380: `data-x` |
| 34495 | `#stats` | الأسماء المختصرة `data-s` (وللعملات `data-x`) |
| 39180 | `pcKpi` | خانات التقارير بنفس الشكل · `c(…, sh)` الاسم المختصر |

## 📤 v3.23.1 — زر «للصندوق النهائي» بالكرت (دولار أو عملة) · 🗺️ كل محفظة بإطار معزول (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 6607 · 6572 | `acc_coin_out` · `acc_withdraw` | 🪙 جزء/كل المخزون ⇒ `cout` (الكلفة بنسبتها · `_ri_left_w`) · 💵 المتراكم ⇒ `wlog` (رسائل بلا «طرح») |
| 14171 · 14682 | `profit_tick` · `flow_view` | `cout` ⇒ عملات النهائي (`co|aid|عملة` · `coseen`) · خط `apc|aid` · `cout` بكل مُراكِم |
| 32536 | `/api/accum` coin_out | 📤 العملة من المخزون |
| 39864 | `flRender` | إطار لكل محفظة (`fl-lane`): بوتاتها ⇒ 📥 ⇒ مُراكِماتها ⇒ 💰 |
| 40380 · 40677 · 40692 · 40697 | `renderAccum` · `accToFinal` · `accFinAll` · `accFinGo` | زر الكرت `afin` · نافذة القسمين · «الكل» يعبّي · التأكيد والتنفيذ |

## 📥 v3.23.0 — صندوق الربح المحرر ⇒ المُراكِمات / 💰 الصندوق النهائي · بلا مُراكِم مباشر · البيع و🛑 الإنهاء للنهائي · العملات تتخصّص (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 14171 | `profit_tick` | لكل محفظة ويوم: مُراكِم يشمل اليوم ⇒ نهاية اليوم (أنصبة `days[d]` بالعجز — ما ينقص ولا يزيد · ينتظر لحاق `accum_tick`) والباقي `up|k` · ماكو ⇒ مباشر `ul|k` (حتى اليوم) · خسارة نفس اليوم تنقص · بيع المُراكِم `s|aid` (`sseen` · `s_from`) · `ghost` |
| 14027 · 14156 | `_pf_lo` · `_pf_ghost_add` | أقدم يوم بنافذة اللحاق · أنصبة مُراكِم انتهى/انتقل تبقى على محفظته |
| 14426 · 14487 | `profit_close_acc` · `profit_move_acc` | 🛑 الإنهاء: يقيّد أول · المخزون ⇒ عملات النهائي `xc|` · المتراكم + قيد الشراء ⇒ `x|` · `_ri_left_w` · `_closed` · `xseen` · النقل: `ghost` للقديمة |
| 14098 | `_pf_log` | `merge`: الربح المباشر سطر واحد لكل بوت ويوم (`x` = عدد الدفعات) |
| 14500 | `profit_op` | `assign` (📁 تخصيص/↩ رجوع عملة لصندوق) · صرف عملة صندوق (`ccy`) · حذف الصندوق يرجّع عملاته · التصفير يشمل عملات الصناديق |
| 14682 | `flow_view` | لكل محفظة `rel` (mode eod/live · today · wait · split · rest) · `mode` · `act_pct` · الخطوط `ur|k` · `ra|w|aid` · `rp|w` · `ap|aid` · مصادر النهائي `src` · `closed` · `coins_all` |
| 14969 · 46813 | `profit_audit` · `books_audit` | لكل محفظة ويوم بالسنت (حتى `ghost`) · عملات الصناديق · نصيب المُراكِم بربح محفظته |
| 32390 · 32472 · 32555 | `/api/accum` save · end/delete · preview | البداية: محفظة مباشرة ⇒ باچر · النقل ⇒ `profit_move_acc` · 🛑 ⇒ `profit_close_acc` · preview: `live` لكل محفظة |
| 39843 · 39853 · 39864 | `flProfit` · `flRel` · `flRender` | 💰 الصندوق النهائي (عملات كل صندوق) · 📥 الربح المحرر · طبقة المحرر بين البوتات والمُراكِمات |
| 39912 · 39966 | `flAnimate` · `flInfo` | فقاعة دخل بلا خط على النهائي · تفاصيل المحرر |
| 40004 · 40040 · 40048 | `pfOpen` · `pfSpend` · `pfAssign` | نافذة النهائي (مصادر · عملات غير مخصّصة/مخصّصة · منتهية) · صرف عملة صندوق · 📁 تخصيص/↩ رجوع |
| 40832 · 40549 | `accDel` · `accWalInfo` | 🛑 إنهاء بتأكيد يعدّد العملة والدولار · ملاحظة «يبدي باچر» |

## 👛 v3.22.9 — المُراكِم لكل محفظة (حساب مستقل) · اختيار المحفظة قبل النشر (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 2138 · 2164 · 2180 · 2190 | `acc_wallets` · `acc_wid` · `acc_wids` · `_acc_keys_for` · `_acc_migrate` | المحافظ المتاحة (محفوظة + حسابات البوتات · بصمة `_gd_wid`) · محفظة المُراكِم · مفاتيحها بس · القديم ⇒ محفظة الشراء القديمة |
| 2104 · 2116 · 2124 | `_live_wmap` · `_led_wid` · `day_profit_w` | بوت ⇒ محفظة · سطر الدفتر ⇒ محفظة (`w` المحفوظ أو البوت الحي) · ربح محفظة ليوم |
| 8283 | `ledger_tick` | يوسم كل سطر بمحفظة بوته (`w`) |
| 2621 | `accum_tick` | النسبة من `day_profit_w(يوم، محفظته)` · يرحّل القديم أول |
| 6388 · 6411 | `_ri_eligible` · `accum_coin_handoff` | العملة لمُراكِم نفس العملة ونفس المحفظة · الباقي `_ri_left_w[wid]` |
| 8879 · 9076 · 23315 | `_gd_wallets` · `_gd_gather` · `_gd_acc_scan` | كل محفظة عليها مُراكِم تنراقب ويّا مُراكِماتها · النسب لكل محفظة (`by_wallet`) |
| 6679 · 15570 | `acc_alloc_summary` · `released_log` | 📊 لكل محفظة (`wallets[]`) · المتوقّع من ربح محفظته |
| 32390 · 32555 | `/api/accum` save · preview · toggle | المحفظة إلزامية · ≤ 100% لكل محفظة (وللعملة) · نقل بيه رصيد ⇒ `need_move_ok` · preview: `wallets[]` (ربح أمس · النسب) · `acc_w` |
| 28894 | `wallet_op` upd | ✏️ مفتاح جديد ⇒ مُراكِماتها ودفتر ربحها ينتقلون ويّاه |
| 40549 · 40567 · 40809 · 40608 | `accWalInfo` · `accEdit` · `accSave` · `accAlloc` | خانة 👛 + أرقام المحفظة المختارة · الحفظ ويّا `wid` + تأكيد النقل · 📊 قسم لكل محفظة |

## 🗺️ v3.22.8 — خريطة الأرباح المباشرة · 💰 صناديق الربح لكل محفظة (اللوحة بس · مراقبة — التوزيعات ولا سطر)

| السطر | الاسم | الدور |
|---|---|---|
| 14021 | `PROFIT_FILE` · `_PF_LOCK` | `Holy_Profit.json`: `since` · `W[wid]` (free · env · coins · in/out/reset) · `edges` (مجاميع الخطوط) · `ub` (المقيّد لكل بوت/يوم) · `wmap` · علامات |
| 14171 | `profit_tick` | يقيّد: 💵 الباقي بعد المُراكِمات لكل يوم وزّعه المُراكِم · 🪙 `_ri_left_log` · 💸 `wlog` — مرة وحدة · لحاق 9 أيام · أول تشغيل من اليوم |
| 14062 · 14048 · 14124 | `_pf_hid_map` · `_pf_wallets` · `_pf_add_usd` | تسليم ⇐ بوت (الحالة + دفتر العملات) · بوت ⇐ محفظة (`_gd_wallets`) · التقسيم على الصناديق بالضبط |
| 14500 · 14664 | `profit_op` · `_pf_amt` | env_add · env_edit · env_del · spend · resplit · reset (دفتر للعرض) |
| 14682 | `flow_view` | لقطة الخريطة: محافظ ⇐ بوتات (اليوم · ينتظر · 💠 · 🪙) · مُراكِمات (🚦) · خطوط من الإعدادات (نسبة صفر = ماكو) بمجاميعها · ربح كل محفظة |
| 14969 · 46813 | `profit_audit` ⇐ `books_audit` | كل يوم = ربح البوتات − نصيب المُراكِمات · الرصيد = داخل − مصروف − مصفّر |
| 31220 · 6549 | `ledger_loop` · `accum_loop` | + `profit_tick` (كل 30 ثانية · وبعد جولة نص الليل) |
| 32052 · 32753 | `GET /api/flow` · `POST /api/pfbox` | الخريطة (تشغّل `profit_tick` كل ≥5 ثواني) · أوامر الصناديق |
| 34631 | `#page_flow` | الصفحة (زر «🗺️ الخريطة» يمّ «📜 السجلات») · `#flSvg` (الخطوط) · `#flSvgP` (النقاط · `#flLbl` النسب) · `#flFx` (الفقاعات) · `#flBody` |
| 39809 · 39813 · 39864 · 39890 | `openFlow` · `loadFlow` · `flRender` · `flDraw` | كل 4 ثواني · `flBot` · `flAcc` · `flProfit` · `flPort` (💵 32% · 🪙 68% · 💸 الوسط) · `flHL` |
| 39912 · 39935 | `flAnimate` · `flSpawn` · `flStep` · `flBub` · `flPulse` | فرق مجموع الخط بين لقطتين ⇒ نقطة تمشي بالمبلغ · ربح البوت/💠/🛒 فقاعة |
| 40004 | `pfOpen` · `pfEnv` · `pfSpend` · `pfDel` · `pfAct` · `flInfo` | نافذة الصناديق · تفاصيل المربع |

## 🔑 v3.22.7 — 50119 بالمُراكِم والرقابة · الطلبات الموقّعة عالمية بس · الكل/اطرح · 🔁 · 👛 فحص وتحديث المفاتيح · 🔒 api/sec (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 29012 · 29109 | `_OKX_SIGNED_HOSTS` · `_OKX_SIG_OK` · `_okx_hosts_ordered` | الموقّع على `www`/`aws` بس — `app.okx.com` (أمريكي) للعام بس عند الضرورة · مفضّل خاص بالموقّع |
| 29027 | `_http_json` | `once=True` (أوامر): محاولة وحدة — ما يعيد الإرسال بـurllib |
| 29089 · 29117 · 29136 | `_okx_post` · `_okx_get` · `_okx_get_on` | POST: 50119 صريح ⇒ المضيف الثاني مرة وحدة · GET: 50119 ⇒ يسأل الثاني · طلب على مضيف محدّد (للفحص) |
| 29145 | `key_test` | 🔑 فحص مفتاح (قراءة بس): المضيفين · uid · الصلاحيات · IP · USDT · تحذيرات (14 يوم · سحب · قراءة بس) |
| 29193 · 29214 · 29230 | `_OKX_AUTH_HINT` · `okx_code` · `okx_errmsg` · `_scope_err` | شرح 10 أكواد رفض بالعربي + الحل · أرصدة المحافظ/البوتات بالشرح |
| 2532 · 2546 · 2433 | `_okx_no_order` · `_acc_settle` · `acc_settle_sell` | البصمة تنمسح بس على 51603 (مو موجود صراحةً) — رفض مفتاح/عطل ⇒ ينتظر |
| 2459 · 2353 | `acc_buy_now` · `acc_sell_now` | رسالة الرفض باسم المحفظة (`okx_errmsg(r, who)`) |
| 2621 | `accum_tick` | `only=` (🔁 لمُراكِم واحد) · فشل ⇒ `buy_err` + تيليغرام مرة باليوم (`err_tg_day`) · نجاح/قيد فارغ ⇒ تنمسح |
| 6572 | `acc_withdraw` | `"all"` = المتراكم بالضبط · فرق ≤ نص سنت = الكل · سجل |
| 6797 | `acc_snapshot` | + `buy_err` · `inflight` للكرت |
| 8937 · 11510 | `_gd_errtxt` · `guard_scan` · `_GD_KEY_TG` | الرقابة: رفض المفتاح بالشرح · سجل + تيليغرام كل 6 ساعات لكل محفظة |
| 28868 · 28894 | `settings_payload` · `wallet_op` | شارة محفظة المُراكِم (`acc`) · `acc_bot` · `upd` بمكانه + فحص قبل الحفظ (والإضافة كمان) |
| 32500 · 32542 | `/api/accum` `buy_now` · `retry` | الشراء اليدوي تحت `_ACC_IO` ويسوّي الأمر السابق أول · 🔁 = `accum_tick(allow_buy=True, only=id)` |
| 32588 · 32755 | `/api/okx_check` · `/api/wallet_test` | فحص OKX + المحافظ · فحص محفظة وحدة + نفس حساب أي بوت (uid) |
| 255 · 307 | `_JR_SECRET_EXACT` · `journal_scrub_once` | 🔒 `api`/`sec` تنحجب بالسجلات والتقرير التشخيصي · تنظيف السجلات القديمة مرة وحدة (`Holy_Journal/_scrubbed_v3227`) |
| 40417 | كرت المُراكِم `aretry` | زر 🔁 (فشل الشراء الآلي والمبلغ قيد الشراء) |
| 40677 · 40686 · 40800 | `accWithdraw` · `accWithdrawAll` · `accRetry` | «الكل» يعبّي `#ac_w` (`data-all`) · «اطرح للمحفظة» يأكد وينقل (all ⇒ `amount:"all"`) · 🔁 يأكد ويشتري |
| 40064 · 40073 · 40093 · 40841 | `openWallets` · `testWallet` · `updWallet` · `okxCheck` | 👛 🪙 · 🔑 فحص · ✏️ تحديث · 🔍 بالمحافظ |

## 📒 v3.22.6 — حسابات منتج · 📜 السجلات المفصّلة · 📦 التقرير التشخيصي (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 49 | `BOOKS_SINCE` | `Holy_BooksSince.json` — أول يوم بالدفاتر بعد «بداية جديدة» |
| 363 · 403 · 462 | `journal` · `journal_ingest_bots` · `journal_query` | 📜 السجلات: كتابة سطر (ملف لكل يوم · 7 أيام · بلا أسرار `_jr_clean`) · سطور سجلات البوتات مرة وحدة (`_cursor.json`) · الفلترة (الفئات · المستوى · البوت · النص · الفترة · `before/after`) |
| 8243 · 8269 · 8283 | `_hist_window` · `_book_split` · `ledger_tick` | ربح الفترة اللي ما انشافت (عبرت منتصف الليل) ⇒ على أيامه من سجل الصفقات · دورة DCA الشرائي بيومها · قيد بالسجلات لكل ربح |
| 2621 | `accum_tick` | ياخذ فرق ربح يوم زاد بعدين — بنفس النسبة (`dpct`) |
| 12379 · 12396 | `_ri_keyset` · `_pv_per_rows` | بوت بلا إعادة استثمار ⇒ التداول = الدفتر بالضبط (العدد من الأرشيف) |
| 15043 | `alltime_view` | العملات الإجمالي من دفتر العملات بس |
| 28285 · 28316 | `_books_since` · `books_fresh_start` | «📒 بداية جديدة للحسابات» من اليوم (الزرّين) · `_BOOKS_LOCK` يقفل الدفاتر الثلاثة |
| 31220 | `ledger_loop` | + `journal_ingest_bots` كل 30 ثانية + أخطاء الحلقة بالسجلات |
| 32054 | `/api/journal` | GET للسجلات |
| 46813 · 46912 | `books_audit` · `diag_bundle` | 🧮 تدقيق الحسابات · الحزمة: `README_DIAG.md` · `ACCOUNTING_AUDIT.md` · الدفاتر · `numbers/` · `journal/` |
| 34611 · 39107 · 39112 | `#page_logs` · `openLogs` · `loadLogs` | صفحة السجلات (`lgRender` · `lgToggle` · `lgCsv`) · زر «📜 السجلات» يمّ «📊 التقارير» |

**الأوامر (POST):** `_do_POST_inner` يعلّم الطلب (`self._jpost`) و`_json` يكتبه بالسجلات ويّا نتيجته — كل زر بالواجهة ينسجّل لحاله.

## 🕺 v3.22.5 — رجل العصا (الواجهة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 37615 | `openSettings` | قسم «🕺 التسلية» · زر `bStk` ⇒ `STK.toggle()` (`localStorage: dash_stick`) |
| 42560 | `tick` | ربح جديد ⇒ `STK.cheer()` (ويّا نغمة الربح) |
| 42616 | `STK` | الوحدة كلها: المنصّات (`SEL` · `plats` · `seen` · `cross`) · المخ (`next` · `hopT` · `climbT` · `hitT`) · الحالات (`step`) · الوضعيات (`target` · `local` · `place`) · الرسم (`draw` · مسح المنطقة المتغيّرة) · الكرة (`ballStep`) · الضرب والشقوق (`hit` — رسم + `el.animate` بس) · المسك (`hitFig` · `pDown/pMove/pUp` · `eat` · `noSel` · `tStart`) · `start/stop` |
| 43045 | الإقلاع | `STK.boot()` بعد `tick();schedPoll();applyTheme()` |

**قواعد:** لوحة الرسم `pointer-events:none` z-index 70 (تحت الصفحات 80 والنوافذ 120) · ينمسك من خطوطه بس · ولا class/style يتغيّر على عناصر اللوحة. المصدر المقروء `stick.js` بالأدوات ويرجع للوحة بـ`reembed.py`.

## 🖥️ v3.22.4 — الكروت تبين بالحاسوب: خانات أقصر · بلا صف «وُزّع» · الشريط العلوي يمشي (الواجهة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 33926 | `.stats` · `.st` (CSS) | الخانة 48 بكسل (حشو 5/12 · الاسم 11 · الرقم 18 · المسافة 6) |
| 34225 | `header` · `#mbar` (CSS) | الشريط العلوي `position:relative` بكل الشاشات (كان `sticky`) · الشريط الرفيع بالحاسوب هم بعد ما يطلع الشريط (`body.pastTop`) |
| 34545 | `#mbar` (HTML) | النبض · 🔄 `mTrade` (جديد) · 💵 `mTotal` · 📅 `mToday` · 🛡️ `mGuard` |
| 35861 | `updTop` | انشال بناء `#hbar` (وُزّع · الرصيد · الرفض · الخلل) · زر 🛡️ الرقابة يعدّ `health_bad` + `audit_bad` ويّا تنبيهات الرقابة · `mTrade` |
| 40567 · 40608 | `accEdit` · `accAlloc` | رابط «📊 التوزيع» بنافذة المُراكِم ⇒ نافذة المحاسبة (كان بابها شارة «وُزّع») |

## 📚 v3.22.3 — رياضيات الأرباح: محرّك أيام واحد · الشهري طويل المدى · أفضل يوم واحد · الإجماليات من الدفتر · الموبايل بالعرض (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 12376 · 12379 | `_RI_LEGACY_K` · `_pv_per_rows` | **المحرّك الوحيد للأيام** — لكل بوت ولكل يوم (n · r · c · lv · المصدر): يوم بيه بيعات ⇒ n+r بيوم البيعة · قبل أرشيف البوت ⇒ الدفتر · DCA شرائي ⇒ الدفتر · `legacy` ⇒ صف 💠 «غير موزّع» (قبل v3.11) |
| 12456 | `_arc_live` | الأرشيف + سجل الصفقات الحي (دمج بالأكبر بلا كتابة) ⇒ بيعة اليوم تبين فوراً |
| 12476 | `profit_view` | لوحة التقارير — على المحرّك · `tick=` · صف «غير موزّع» · المحذوف السالب ينعرض (مجموع الصفوف = الإجمالي) |
| 13544 | `trade_period` | تقارير تيليغرام والشريط اليوم — **على المحرّك نفسه** (كان قاعدة ثانية للبوت بلا إعادة استثمار) · نفس المفاتيح |
| 15043 | `alltime_view` | المحرر والتداول الإجمالي من `trade_book` · 💠 داخل الأوامر/للمُراكِم والعملات مثل قبل · `cards` |
| 15095 · 15098 | `_TB_CACHE` · `trade_book` | الإجماليات (مجموع كل الأيام · مجموع الدفتر) · متوسط اليوم (آخر 30) · الشهري (كل التاريخ ÷ أيامه × 30) · أفضل يوم (كل التاريخ) — كاش 60 ثانية |
| 15180 | `trade_stats` | من `trade_book` (`avg` · `month` · `span` · `span_all` · `best`) |
| 15204 | `trade_now` | + `cards` |
| 33943 | CSS الموبايل | `.stats` صفّين × خمسة بعرض 136 بكسل · تنسحب داخل الشريط · حافة تتلاشى · الاسم سطرين |
| 35861 | `updTop` | الإجمالي من `trade.trade_all` · تلميحات الإجماليات والشهري والمتوسط وأفضل يوم |
| 39180 | `pcKpi` | الشهري وأفضل يوم من `DATA.stats` (نفس الشريط) · الإجمالي من `trade.trade_all` |

**القاعدة:** أي رقم ربح جديد ⇒ من `_pv_per_rows` (أو `trade_book`/`profit_view`/`trade_period` اللي فوقه) — ولا حساب أيام ثاني. الفحص: `d16_math.py` (30 فحص مقابل حساب مستقل).

## 📊 v3.22.2 — الأرباح: عشر خانات · الإجماليات ما تنقص بالحذف · الربح المحرّر بالعملات · بوتين بنفس العملة يتميّزون (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 48 · 49 | `GONE` · `COIN_LEDGER` | `Holy_Gone.json` (أرقام المحذوف) · `Holy_CoinLedger.json` (العملات المحرّرة) |
| 6917 · 6955 | `overview` | `total_profit` من `alltime_view` (ويّا المحذوف) · `today_profit` من الدفتر (`day_profit`) · `coins_today` · `coins_all` · `stats` |
| 12476 | `profit_view` | DCA الشرائي بوت حي (كان «محذوف») · الأسماء: العملة · النوع (· المجلد لو نفس النوع) · عدد الدورات من الدفتر · `tot.coins` للفترة |
| 13630 | `_PV_TYPE_ALL` | لانهائية · مدى · بلس · DCA شرائي · DCA بيعي |
| 13634 · 13699 | `coin_ledger_tick` · `coins_period` | 🪙 ربح DCA البيعي (`cycles_log`) + عملة إعادة الاستثمار (طابور التسليم) — كل حدث مرة بمعرّفه · بيومه · يبقى بعد الحذف |
| 15043 · 15090 | `alltime_view` · `_tp_alltime` | الإجماليات = الحي + المحذوف (المحرر · 💠 داخل الأوامر · 💠 للمُراكِم · العملات) |
| 15180 | `trade_stats` | (v3.22.3: صار من `trade_book` — شوف فوق) |
| 15188 | `_bot_label` | اسم البوت بالتقرير (النوع · محذوف؟) |
| 15204 | `trade_now` | + `rel_all` · `trade_all` · `coins_all` |
| 15227 | `build_report` | كل بوت بسطره لو العملة بيها أكثر من بوت (بيعات/دورات) · قسم «🪙 الربح المحرّر بالعملات» · إجمالي العملات |
| 25285 · 28216 | `_gone_archive` · `delete_bot` | لحظة الحذف: يلحّق الدفترين والأرشيف ثم يحفظ أرقام البوت الكلية |
| 31220 | `ledger_loop` | + `coin_ledger_tick` كل 30 ثانية |
| 33926 | `.stats` · `.st` (CSS) | خمسة × اثنين متساوية (الموبايل: v3.22.3 صفّين بالعرض — شوف فوق) |
| 34495 | `#stats` (HTML) | العشر خانات (بدل البطاقات الخمس + أوامر المنصة) |
| 35816 · 35819 · 35827 | `fmtCoin` · `rotSet`/`rotDraw` · `coinsModal` | تقليب خانات العملات كل ~3 ثواني · نافذة العملات |
| 35861 | `updTop` | يعبّي الخانات · شيلت رقاقة 🪙 DCA (صارت بخانتي العملات) |
| 39180 | `pcKpi` | نفس العشر خانات بالتقارير (الفترة فوق · الإجمالي تحت) |

## 🏁 v3.22.1 — DCA: آخر دورة · الجدولين الصافيين · رسم الكرت · طريق الربح (ح٤ ح٥ ح٦ ح٧)

**اللوحة:**

| السطر | الاسم | الدور |
|---|---|---|
| 44 | `APP_VERSION` | 3.22.1 |
| 1060 | `DCA_FEE_MAKER` · `DCA_FEE_TAKER` | 0.08% · 0.1% — للجدولين |
| 1182 · 1190 | `_dca_tp` · `_dca_live` | ح٥/ح٦: كل مستوى بالدورة: الحالة (done/part/live/mem/trail) · البعد عن السعر · المتوسط/الخروج/الربح الصافي لو وصله |
| 1323 | `_dca_snapshot` | + `rows` · `stop_after` · `tgt_prof` (ربح صافي لو خرج بالهدف الآن) · `dust` |
| 2797 · 6411 | `_dca_handoffs_of` · `accum_coin_handoff` | ح٧: ربح البيعي (عملة) من `cycles_log` ⇒ نفس تسليم عملة الجرد (نسبة العملة · نفس المحفظة · الباقي للمحفظة) · رسالة «ربح DCA محرَّر» |
| 6917 | `overview` | دولار الشرائي داخل «الربح المحرر» و«اليوم» · رقاقة 🪙 DCA للبيعي بس |
| 8132 | `_dca_finish_scan` | ح٤: `finished` ⇒ `stop_bot` (يطفّي الحارس) + تيليگرام/🔔 مرة وحدة (من حلقة الحارس) |
| 8283 | `ledger_tick` | ح٧: الشرائي من `cycles_log` ⇒ الدفتر اليومي (كل دورة مرة · `dca_seen`) |
| 24031 | `compute_dca_table` | ح٥: صافي بعد العمولة · المسافتين · القيمة · المجموع · رأس المال · التغطية وتحذيرها · الدرع يغيّر العمولة |
| 28465 | `control` (`start`) | يمسح `stop_after_cycle` قبل الإطلاق |
| 28625 | `control` (`last_on`/`last_off`) | ح٤: حقل `stop_after_cycle` بـ`save_state_keys` |
| 33486 · 33490 | `.dcaopts` · `.dcalast` · `.dcaviz` (CSS) | صف الدرع + آخر دورة · صندوق الرسم |
| 37255 · 37262 | كرت DCA (`viz` · `dlast`) | الرسم بدل الشريط · زر «🏁 آخر دورة ويخرج» |
| 37364 | `updDcaCard` | `dcaViz` · نص زر آخر دورة · «🏁» بسطر الحالة · `finished` |
| 37382 | `dcaViz` (JS) | ح٦: سلم عمودي SVG — المستويات بحالتها · المتوسط · الخروج ومنطقته · الآن · قمة/قاع الدرع · أسماء بلا تراكب |
| 37416 | `dcaLast` (JS) | نافذة تأكيد/إلغاء آخر دورة |
| 37457 | `dcaTable` (JS) | ح٥: جدول الدورة الحي (كان فارغ) |
| 41103 | `dcaPreview` (JS) | ح٥: جدول الخطة الصافي + الخلاصة + التحذيرات |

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
| 1323 | `_dca_snapshot` | أمان المجمّع بعدد مستوياته (`ns`) · `total_net` (القديم ينقدّر بالآخذ) · ربح «لو أغلقت الآن» صافي بعد العمولتين · `trail_on`/`trail_pct`/`trail_peak`/`trail_tp` |
| 24559 | `deploy_dca` | `trail_on` · `trail_pct` (0.05–5 · افتراضي 0.3) بالإعدادات |
| 28615 | `control` (`buy_now`) | مسموح بمرحلة الإغلاق كمان (`buying`) |
| 28734 | `control` (`trail_on`/`trail_off`) | الدرع من الكرت — `save_state_keys` بحقل `trail_on` بس |
| 31088 | `notifier_loop` (DCA) | رسالة الدورة: الشرائي بالدولار (اشترى/كلّف/باعها) · الإشارة الحقيقية · «صافي بعد العمولة» · «إغلاق يدوي» |
| 33496 | `.dcashield` (CSS) | زر الدرع (مطفي · `.on` أخضر) |
| 37262 · 37280 | كرت DCA (`dtrail`) | زر الدرع تحت زر الإغلاق ⇒ `dcaShield` |
| 37371 | `updDcaCard` (`trk`) | سطر الحالة: «🛡️ يتتبّع القمة/القاع X» · «🎯 يتتبّع … للشراء/للبيع» · نص الزر وحالته |
| 37422 | `dcaShield` (JS) | نافذة تأكيد التشغيل/الإطفاء بالشرح ⇒ `ctl(dir,'trail_on'/'trail_off')` |
| 37419 | `dcaBuyNow` (JS) | الوصف بالصافي (`total_net`) |
| 37299 · 37449 | `dcaLadderInline` · `dcaLadder` | المخزون بالدرع: «🛡️ بالذاكرة — الدرع يتتبّعها» |
| 41023 · 41100 | `openDeployDca` · `dcaFormBody` | مربّع «🛡️ درع الحركة القوية» + خانة النسبة (تظهر لما ينختار) |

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
| 116 | `save_state_keys` | 🔐 ب٢٨: حقول التحكم بس على أحدث نسخة من ملف الحالة — بصمة الملف قبل القراءة = بعد الكتابة المؤقتة ⇒ استبدال · تغيّرت ⇒ إعادة (20) · الأخيرة بأقصر نافذة (قراءة ⇒ استبدال ⇒ fsync) |
| 7990 | `stop_bot` | `status` بـ`save_state_keys` (الملف ما موجود ⇒ مثل قبل) |
| 28621 · 28750 | `control` (DCA: `buy_now` · `pause`/`resume`) | الحقل بس (`manual_buy_now` · `paused`) — المحرك DCA نفسه ما انلمس |
| 28781 | `control` (`_cpx`) | سعر السوق: `PX` ⇐ `current_price` بملف الحالة |
| 28788 | `control` (`pause_buy`/`pause_sell`) | ب٢٧: الحد = سعر السوق لحظة الضغط (نفس زر الكرت) · بلا سعر ⇒ العلم القديم (المحرك يثبّته) |
| 28822 | `control` (`accum_*` بسعر) | ب٢٥: الأرضية ≤ max(السوق، الأرضية الحالية) · السقف ≥ min(السوق، السقف الحالي) · بالجهة الغلط ⇒ تتثبّت + «⚠️» برسالة الرد · بلا سعر ⇒ رفض |
| 28861 | `control` (الحفظ) | ب٢٨: `save_state_keys` بحقلي الحد والعلم بس (كان `save_json_atomic` للملف كله) |
| 6990 · 7004 | `_FEED_SKIP` · `feed_all` | ب٣٠: سطرا المحرك «انحسبت بالخفاء» و«] حُجز مستوى» ما يطلعون بمركز 🔔 (يبقون بسجل البوت) — إشعار العبور يطلع مرة وحدة من اللوحة |
| 30914 · 30921 | `_accx_snap` (`cb` · `cs`) | مجموع العملة المقطوعة (شراء · بيع) لنافذة التأكيد |
| 35938 | `accumPrompt` (JS) | حد فعّال ⇒ `resumeConfirm` · إيقاف بانتظار البوت ⇒ إلغاؤه · غير فعّال ⇒ نافذة الحد معبّاة بسعر السوق كامل · الحد بالجهة الغلط ⇒ الخادم يثبّته ويرجّع التحذير |
| 35970 | `resumeConfirm` (JS) | ب٢٦: كم درجة · كم عملة · تدفع/تستلم بالسوق · بأسعار الدرجات · التوفير/الزيادة · عمولة آخذ · دولارك الحر يغطي كم · المحفوظ يرجع بمكانه |
| 38996 | `gridDetails` (`gd_pb`/`gd_ps`) | ب٢٧: نفس زرّي الكرت (`accumPrompt`) |
| 39054 | `fillDrawer` (`d_ab`/`d_as`) | نفس الشي (كود ميت — احتياط) |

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
| 34493 | الهوية (HTML) | «⚡ The Holy Dashboard» + الإصدار + `#pulse` — مثل قبل v3.21.8 (بلا شعار · بلا Sora) |
| 33918 | `.hrow` (CSS grid) | 🔔 يمين · الهوية بالوسط · ▶️ ⏹️ يسار · بطاقات الأرباح سطر تحت |
| 34539 | `.navhint.l` · `.navhint.r` (HTML) | سهمين SVG · `aria-hidden` |
| 33904 | `.navhint` (CSS) | شفاف · `pointer-events:none` · يبين بـ`.navwrap.hint.ml/.mr` · `show` = 0.45 + حركة 3 مرات (`navHL`/`navHR`) |
| 42603 | `navSync` (JS) | الباقي بكل جهة (RTL) ⇒ `ml`/`mr` |
| 42610 | المؤقّت (JS) | بعد ثانيتين: `hint` ثم `show` (يتأخر) |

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
| 30887 | `_accx_afford` | نفس حساب المحرك: K من N · `q_av` = الدولار الحر بعملة التسعير |
| 30905 · 30925 · 28843 | `_accx_snap` (`ab`/`qa`/`qn`) · `_accx_msg` · `control` (الاستئناف) | الكرت · الإشعار · رسالة الزر |
| 29319 | `balances_once` | + عملة التسعير (`q_av`) |
| 35920 | `accChipsOf` (JS) | شارة «💵 يغطي K/N» |
| 34493 · 33904 | الهوية + `.hrow` (CSS grid) | 🔔 يمين · الهوية بالوسط · ▶️ ⏹️ يسار — (v3.21.9: الهوية رجعت مثل قبل · Sora انشال ⇐ فوق) |
| 42603 | `navSync` · `.navwrap` (CSS) | (v3.21.9: الأسهم والخط انشالوا ⇐ تلميح `.navhint` فوق) |

---

## 🎨 v3.21.7 — واجهة (اللوحة بس)

| السطر | الاسم | الدور |
|---|---|---|
| 29392 | `STABLE_CCY` · `_WREF` · `WFX` · `BFX` | العملات المستقرة (بلا أثر) · مرجع اليوم بالذاكرة · أثر كل محفظة · حسابات البوتات |
| 29399 | `_px_ref` · `_px_ref_save` | سعر أول اليوم لكل عملة ⇒ `Holy_PxRefW.json` |
| 29436 | `_fx_coin` | أثر عملة = الكلي × (السعر − المرجع) |
| 29451 | `_bot_fx` | حسابات بوتات مو مضافة كمحفظة — عملة كل حساب مرة وحدة |
| 29319 | `balances_once` | رصيد البوت يتصفّر قبل القراءة + `base_eq` · المحافظ: `tot`/`lock`/`fx`/`pct` + `WFX` |
| 28868 | `settings_payload` | + `fx` لكل محفظة · `bot_fx` · `fx_day` |
| 42573 | `fxChip` · `fxRow` · `openWalletView` (JS) | محفظتي: شارة أثر السعر · صف العملة (الكلي · 🔒 المحجوز · النسبة · الأثر) · قسم حسابات البوتات |
| 37626 | `openSettings` (JS) | قسم «🔔 التنبيهات والصوت»: `sMute` · `sSound` |
| 42603 | `navSync` · `navNudge` (JS) | صف الأزرار: `#navwrap.ml/.mr` (حافة باهتة + سهم) · تلميحة أول مرة (`nav_peek`) |
| 35083 | `toggleNotif` (JS) | درج الإشعارات + `#npScrim` + سحب لليمين يسكّر · Esc |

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
| 9897 | `GUARD_QA_GAP` · `GUARD_QA_CENT` · `_QA_LIM_AR` | فجوة يوم ⇒ خط أساس · أصغر فرق يبلّغ (سنت) · أسباب التأجيل بالعربي |
| 9905 | `_gd_qa_f` | رقم آمن (فاضي ⇒ 0 · مو رقم ⇒ nan حتى ينكشف تالف) |
| 9915 | `_gd_qa_bot` | لقطة كميات بوت من ملف حالته: الحيّة بنوعها · ذاكرة مشتراة/مخزون · بصمة المخزون · الكسر · حقن · رأس مال · تسليمات · مخزون المجمّع · مشاكل السجلات |
| 10398 | `_gd_qa_event` | حدث مرة لكل حالة · «علمت» يسكّته لحد تغيّر >25% |
| 10417 | `_gd_qa_keep` | فحص مؤجّل ⇒ الحدث المفتوح يبقى |
| 10423 | `_gd_qty_audit` | الفحوص الأربعة لكل محفظة × عملة شبكة (منطق خالص على لقطات الجولة) |
| 10784 | `GUARD_QA_SAMPLE` · `_QA_SEEN` · `_QA_SEEN_LOCK` | المراقب: كل 20 ثانية · أوامر البيع بنوعها (بالذاكرة) |
| 10789 | `_gd_qa_sample` | يلمح `limit_sells` لكل بوت شبكة (ملف الحالة بس) |
| 10820 | `qa_sample_loop` | حلقته (تبدي بعد 15 ثانية) |
| 10831 | `guard_qa_lines` | قسم التقرير التشخيصي |
| 9223 | `_gd_gather` ⇒ `qa_bots` · `qa_seen` | الجمع: ختم الملف قبل القراءة + اللقطة + نسخة المراقب |
| 9421 | `_gd_gather` (٧) | ختم الملفات بعد الرصيد والأوامر (تغيّر ⇒ تأجيل) |
| 9477 · 9556 | `_gd_apply` | تعليق باللقطة بس: `bot_fills` (رقم · جهة · كمية · عمولة بالعملة) · `ev_q` (مجموع الأدلة لكل عملة) — ولا سلوك تغيّر |
| 11510 | `guard_scan` | يستدعي التدقيق بعد مراقبة التداول (خطأ ⇒ سطر بالسجل، الجولة تكمل) |
| 11946 | `guard_view` ⇒ `qa` | للنافذة |
| 12067 | `guard_selfcheck` | ثوابته: خط الأساس رقم · ولا عدّاد سالب |
| 12092 | `guard_report_lines` | يضيف قسم التدقيق |
| 46912 | `diag_bundle` | `qty_audit.json` |
| 46611 | `main` | يشغّل `qa_sample_loop` ويّا الرقابة |
| 38574 | `guardRender` (JS) | قسم «🧮 تدقيق الكميات»: صف لكل عملة · فروق الحجم · مشاكل السجلات |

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
| 89 | `_dir_sync` | 🔌 fsync للمجلد بعد `os.replace` (ويندوز: يتجاوز) |
| 103 | `save_json_atomic` | مؤقت + fsync + استبدال + تثبيت المجلد |
| 1015 | `bot_snapshot` ⇒ `accx` | لقطة الكرت: عدّاد الإيقاف |
| 30905 | `_accx_snap` | `nb`/`ub` شراء مقطوع + مبلغه · `ns`/`us` بيع · `kb`/`ks` كل المحفوظ (يرجع بأماكنه) |
| 28837 | `control` (الاستئناف) | «N بأمر واحد (≈ X$) · M ترجع أوامر بأماكنها» |
| 35900 | `accLbls` (JS) | اسما زري الكرت (نفس الحساب بالتحديث وبعد الضغط) |
| 35903 | `accBtnSync` (JS) | يبدّل الاسم فوراً بعد الضغط |
| 35920 | `accChipsOf` (JS) | الشارة: وقت الإيقاف المقطوع بس · بلا إيقاف (حجوزات المدى) مثل قبل |
| 35938 | `accumPrompt` (JS) | إيقاف (نافذة الحد) / استئناف فوري · تحديث محلي فوري |
| 33072 | أزرار كرت الجرد | `accumPrompt(botOf(b.dir)||b, …)` — الحالة الحالية |
| 34269 · 34273 | أزرار كرت DCA | الشراء الفوري/الجدول/السلم بالأرقام الحالية · ⏸/▶️ بالحالة الحالية ويتبدّل فوراً |
| 38949 | `gridDetails` (JS) | «▶️ استئناف (N)» · «▶️ إلغاء الإيقاف» للإيقاف المعلّق |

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
| 30802 | `_ACCX` · `_ACCX_FILE_KEY` · `DASH_EVENTS` | الدرجات المبلّغة لكل بوت/جهة (بملف `Holy_Notify.json` مفتاح `__accx__`) · أحداث اللوحة لمركز 🔔 |
| 30807 | `_px_s` | سعر للعرض بأرقامه المعنوية (الرخيصة ما تصير 0.0000) |
| 30821 | `_accx_ok` | نفس قيود المحرك وقت الاستئناف: الشراء فوق أدنى سعر · النطاق داخل حدّيه |
| 30873 | `_accx_levels` | المقطوع بس من المخزن (شراء ≥ السعر · بيع ≤ السعر) |
| 30925 | `_accx_msg` | (رسالة تيليگرام، سطر 🔔): العدد · المعدل الموزون · الكمية والمبلغ · لو تستأنف هسه · العمولة |
| 28622 · 28751 | `_accx_state` · `_accx_save` | تحميل كسول من الملف · حفظ بس لو تغيّر (والبوتات المحذوفة تنشال) |
| 30995 | `_accx_tick` | مرة وحدة لكل درجة بكل إيقاف · تنتسى الدرجة اللي طلعت من المخزن · الإيقاف يخلص/الحد يتغيّر ⇒ يبدي من جديد |
| 31049 | `_dash_event` | يضيف لـ`DASH_EVENTS` (آخر 40) |
| 31056 | `notifier_loop` | ينادي `_accx_tick` لكل بوت جرد (بدل «📦 مخزن الشراء — المخزون») · `_accx_save` بآخر كل دورة |
| 6994 | `feed_all` | يضم `DASH_EVENTS` لمركز الإشعارات الداخلي |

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

**اللوحة:** `control` (س24712) — `pause_buy`/`pause_sell` = إيقاف بس · `accum_buy`/`accum_sell` بلا سعر = استئناف بس، بسعر = تفعيل/تحديث الحد ·
الواجهة: `accumPrompt` (س34950) · أزرار الكرت (س34058) · `gridDetails` (س38184).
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

**الواجهة (`HTML_PAGE` س31743):** `:root` متغيّرات الألوان (`--X-rgb` + المشتقة) · `html[data-theme="…"]` (س32690) · `html.lite` (س32741) ·
سكربت الثيم قبل الرسم بأول `<head>` · دوال: `uiTheme` · `applyTheme` · `setTheme` · `tvTheme`/`tvBg` · `uiLite`/`uiLiteToggle` · `pollMs`/`setPoll` · `schedPoll` · `wsCoins` (س39913) · `pcPal` (س38117) ·
الإعدادات: «🎨 المظهر» + «⚡ الخفة والأداء» داخل `openSettings` (س35174).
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
| 15714 | `diag_bundle` | 📦 حزمة تشخيص: تقرير md + json + بيانات كل بوت — **قراءة فقط**. |
| 8718 | `do_GET` |  |

**المسارات:** `GET /api/profit?days=N` (1-365) ⇒ `profit_view` · `GET /api/report.html?days=N` ⇒ `report_html` (مرفق) — بـ`do_GET` ورا الجلسة والـPIN.
**الواجهة (`HTML_PAGE` س31743):** لوحة `#pcPanel` بصفحة التقارير · `loadProfit` (س38127) · `pcKpi` · `pcBars` · `pcTipShow/Hide` · `pcDonut` · `pcTable` · `pcTblToggle` ·
`dlFile` (س38200: تنزيل بالـfetch ويّا الجلسة والـPIN — md · zip · التقرير المصوّر) · `drawSpark` (يقبل `{d,v}`). **كل أصناف الچارت `pc-*`** (صنف `.seg` عام قديم يخرّب SVG).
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

## كل دوال اللوحة (759)
| السطر | الدالة | الوصف |
|---|---|---|
| 21 | `_pick_python` | يختار مفسّر بايثون عنده مكتبة okx فعلاً — يحل مشكلة تعدد نسخ بايثون |
| 61 | `load_json` | ⚡ قراءة مُخزَّنة مؤقتاً: تُعاد من الذاكرة ما دام الملف لم يتغيّر (نفس mtime والحجم). |
| 89 | `_dir_sync` | 🔌 v3.21.2: يثبّت الاستبدال (os.replace) بالقرص — بدونه يبقى بذاكرة النظام لثواني، وانقطاع كهرباء خلا |
| 103 | `save_json_atomic` |  |
| 116 | `save_state_keys` | 🔐 v3.21.10 (ب٢٨): اللوحة تكتب **حقول التحكم بس** على أحدث نسخة من ملف حالة البوت. |
| 122 | `_read` |  |
| 126 | `_done` |  |
| 183 | `read_retry` |  |
| 191 | `app_cfg` |  |
| 194 | `save_app_cfg` |  |
| 204 | `dash_cfg` |  |
| 213 | `log_event` | 📝 سطر حدث للوحة — يطبع على stdout ويكتب بملف دوّار. |
| 292 | `_jr_clean` | 🔒 ولا مفتاح/كلمة سر/توكن يدخل السجل. |
| 307 | `journal_scrub_once` | 🔒 v3.22.7: مرة وحدة — يحجب مفاتيح محافظ انكتبت بسجلات v3.22.6 (إضافة محفظة كانت تسجّل api/sec كما هي |
| 344 | `_jr_prune` |  |
| 363 | `journal` | 📜 سطر بالسجلات المفصّلة: {t · c (الفئة) · lv (info/ok/warn/err) · bot · sym · m (الرسالة) · d (التفا |
| 390 | `_jr_kind` | سطر سجل بوت ⇒ (الفئة، المستوى). |
| 403 | `journal_ingest_bots` | 🤖 سطور سجلات البوتات الجديدة ⇒ السجلات (كل سطر مرة وحدة — المؤشر بملف حتى بعد إعادة التشغيل). |
| 462 | `journal_query` | 🔎 فلترة السجلات (الأحدث أولاً): الفئات · تنبيهات وأخطاء بس · بوت · نص · من/إلى يوم · أقدم من لحظة (ل |
| 525 | `bot_dirs` |  |
| 536 | `paths_of` |  |
| 545 | `is_alive` |  |
| 568 | `_eng_old` |  |
| 578 | `_pv_sig` | 🔎 سعر للعرض: فوق الواحد 6 خانات (مثل قبل) · تحته 10 أرقام معنوية (العملات الرخيصة ما تصير 0.0). |
| 583 | `pack_levels` |  |
| 596 | `_rung_key` | رقم الدرجة بالسلّم — نفس حساب المحرك (rung_n). |
| 607 | `_inj_pending` | هل بيه طلب حقن لسه ما التقطه البوت؟ |
| 615 | `_step_ri_snapshot` | 🪜💠 لقطة إعادة الاستثمار للشبكي المتدرج — نفس شكل reinvest_snapshot (البطاقة · السلّم · الأزرار) لكن  |
| 690 | `reinvest_snapshot` | 🔄 المتراكم داخل الأوامر: دولار (شراء معلّق) وعملة (ماسك عملة). |
| 825 | `okx_fee_rate` | 🧾 معدّل العمولة الفعلي لهذا الحساب وهذا الزوج — من OKX مباشرة. |
| 863 | `eng_script_of` |  |
| 869 | `_cycle_step` | 📐 v3.36.3: ربح الدورة الواحدة كنسبة من سعر الشراء — الشبكة: خطوتها · البلس: بُعد الشراء (buy_offset) |
| 883 | `net_factor` | 📉 معامل تحويل ربح المحرك لربح صافي. |
| 911 | `wallet_id` | 🔑 رقم المحفظة: البوتات اللي تستعمل نفس مفاتيح OKX تتقاسم نفس الرصيد. |
| 921 | `bot_snapshot` |  |
| 1068 | `_plus_rows_ok` | ⚡ DCA+: صفوف السلّم الحر سليمة؟ ⇒ (صفوف نظيفة، "") أو (None، السبب) — نفس قواعد المحرك (plus_rows_ok |
| 1091 | `_plus_tp_n` | ⚡ DCA+: هدف الصف n (كسر عشري) — لا ينزل تحت 0.20% مثل المحرك |
| 1099 | `_plus_locked` | أوامر هذه الدورة اللي نفّذت (لا تتحرك) |
| 1113 | `_plus_table` | ⚡ DCA+: جدول المعاينة من صفوف المالك — لكل صف: لو وصل السعر لهالأمر ورجع لخروجه (صافي بعد العمولة كا |
| 1160 | `candles_view` | 📈 v3.36.57: شموع السعر لرسم DCA+ (بيانات OKX العامة · بلا مفاتيح · ذاكرة 60 ثانية) |
| 1182 | `_dca_tp` | هدف الربح الفعلي بالمحرك: ما ينزل تحت 0.20% (حماية العمولات) |
| 1190 | `_dca_live` | 📋 v3.22.1 (ح٥/ح٦): كل مستوى بالدورة الحالية — حالته (✅ نفّذ · 🟢 بالمنصة · 📦 مخزون/🛡️ درع · ◐ جزئي)، |
| 1323 | `_dca_snapshot` | بيانات كرت DCA: المتوسط، الهدف، تقدّم الدورة، الربح اللحظي لو اشترى الآن |
| 1404 | `_safe` | 🛡️ درع: أي خلل بدوال الإضافات لا يكسر اللوحة — ترجع قيمة افتراضية |
| 1416 | `bot_meta` |  |
| 1422 | `first_seen_of` | ⏱️ أقدم ظهور حقيقي للبوت — يُثبَّت مرة ويبقى رغم تقليم ملف السجل |
| 1450 | `started_of` | ⏱️ v3.36.18 (طلب المالك): تاريخ تشغيل الكرت — ينحفظ مرة وحدة أول ما تشوفه اللوحة (لحظة النشر للجديد) |
| 1473 | `_parse_ts` |  |
| 1479 | `health_of` | 🩺 صحة الأوامر: كم رُفض مؤخراً · آخر نجاح · آخر خطأ (مُخزَّن مؤقتاً للخفة) |
| 1516 | `error_digest` | 📋 تصنيف الأخطاء: نوع الخطأ + عدده + آخر ظهور |
| 1524 | `_error_digest_inner` |  |
| 1541 | `ladder_audit` | 🪜 تدقيق السلّم: انتظام الدرجات · فجوات · تكرار · تداخل |
| 1586 | `coverage_of` | 💰 تغطية رأس المال: كم USDT وكم عملة يحتاج السلّم كاملاً |
| 1620 | `_redact` | 🔒 يحجب كل المفاتيح الحساسة قبل التصدير |
| 1635 | `export_md` | 📄 تقرير تشخيصي كامل بصيغة Markdown — بلا أي مفاتيح |
| 2081 | `acc_cfgs` | قائمة المراكمات من الإعدادات |
| 2085 | `acc_state` |  |
| 2088 | `_acc_save` |  |
| 2092 | `_acc_keys` | مفاتيح API: من أول محفظة، وإلا من أول بوت حقيقي |
| 2104 | `_live_wmap` | {مفتاح الدفتر (مجلد البوت): wid} للبوتات الحقيقية الحية (wid = بصمة المفتاح — ولا حرف منه) |
| 2116 | `_led_wid` | 👛 محفظة سطر بالدفتر: الوسم المحفوظ `w` (يبقى بعد حذف البوت) وإلا محفظة البوت الحي |
| 2124 | `day_profit_w` | 💰 ربح بوتات محفظة وحدة ليوم — نفس `day_profit` بس مقصور على المحفظة (المُراكِم ياخذ نسبته من هذا) |
| 2138 | `acc_wallets` | 👛 المحافظ اللي ينفتح عليها مُراكِم: كل مفتاح OKX حقيقي (المحافظ المحفوظة + مفاتيح البوتات) — |
| 2164 | `acc_wid` | 👛 محفظة المُراكِم (`wid` بإعداداته) — مُراكِم قديم بلا محفظة ⇒ محفظة الشراء القديمة (أول محفظة/أول ب |
| 2176 | `acc_wids` |  |
| 2180 | `_acc_keys_for` | 🔑 مفاتيح محفظة المُراكِم نفسها — ولا مرة مفاتيح محفظة ثانية (لو محفظته انحذفت ⇒ بلا مفاتيح، ما يشتري |
| 2190 | `_acc_migrate` | 👛 مُراكِم قديم (قبل v3.22.9) بلا محفظة ⇒ نثبّته على المحفظة اللي كان يشتري بيها فعلاً — مرة وحدة، بل |
| 2216 | `_acc_price` | السعر: ذاكرة اللوحة ← OKX (عدة مضيفات) ← حالة بوت يتداول نفس العملة |
| 2253 | `day_profit` | 💰 مجموع ربح كل بوتات الجرد ليوم محدد (بالدولار) — من السجل |
| 2264 | `_acc_spec` | 📏 مواصفة العملة (حد أدنى · وحدة الكمية) — لازمة حتى لا يُرفض البيع |
| 2281 | `_acc_fmt_qty` | يقرّب الكمية لأسفل لوحدة العملة |
| 2290 | `_okx_num` | 🔢 v3.26.2: الرقم مثل ما تقراه OKX — خانات عادية على خطوة العملة (مو «3e-05» ولا 2.2415850000000002 — |
| 2305 | `_acc_fill` | 📐 يستخرج التنفيذ الحقيقي من رد OKX — بعد خصم الرسوم. |
| 2332 | `acc_sell_preview` | 💰 كم الربح لو بعت الآن؟ (قبل التنفيذ) |
| 2353 | `acc_sell_now` | 💰 بيع سوقي للعملة المجمّعة — مع تأكيد التنفيذ من المنصة |
| 2400 | `_acc_apply_sell` | يسجّل بيعاً مؤكّداً: يخصم الكمية والتكلفة، ويصفّر المعدل لو بيع الكل |
| 2433 | `acc_settle_sell` | 🛡️ تسوية أمر بيع ضاع رده |
| 2459 | `acc_buy_now` | 🛒 ينفّذ شراءً سوقياً بمبلغ USDT — يرجع (نجح، رسالة) |
| 2532 | `_okx_no_order` | 🔑 v3.22.7: رد استعلام الأمر — True لو صالح للحكم: الأمر موجود (code 0 + بيانات) أو OKX يقول صراحةً « |
| 2546 | `_acc_settle` | 🛡️ يسوّي أمراً سابقاً ضاع رده — يرجع True لو ما زال معلّقاً (فامنع شراءً جديداً) |
| 2594 | `acc_in_window` | هل نحن داخل نافذة الشراء التلقائي؟ |
| 2602 | `_acc_move_to_reserve` | 📦 ينقل «قيد الشراء» كاملاً للمتراكم فوراً — مهما كان المبلغ |
| 2621 | `accum_tick` | ⏰ يوزّع ربح الأيام المنتهية، ويشتري فقط إذا سُمح (داخل النافذة). |
| 2777 | `_ri_handoffs_of` | 🪙 كل تسليمات بوت: الطابور الجديد + الخانة القديمة — بلا تكرار بالمعرّف. |
| 2788 | `_ri_pending_handoffs` | 🪙 تسليمات عملة **فعلاً ما وصلت**: مو مسجّلة بدفتر المُراكِم (`_ri_seen`) — ومضى عليها ≥ grace ثانية. |
| 2797 | `_dca_handoffs_of` | 🪙 v3.22.1 (ح٧): ربح DCA البيعي (عملة صافية بعد العمولة) لكل دورة = «ربح محرَّر عملة» ⇒ نفس طريق عملة |
| 2861 | `_kinds` | 📐 أنواع البوتات من الجدول: حسب عملة الربح · العائلة (وحدة أو أكثر) · دفتر بطريقها |
| 2868 | `kind_route` | 📐 طريق ربح النوع بكلام — من الجدول نفسه (نفس اللي تمشي عليه الدفاتر) |
| 2889 | `kinds_audit` | 📐 الرقابة: الجدول كامل؟ طريق كل نوع يوافق عملته؟ الكود يقرا نفس الجدول؟ ⇒ [(العنوان, صح؟, التفاصيل)] |
| 2965 | `_rec_held` | 💠 الربح المعاد استثماره اللي لسه داخل البوت: الحصّالة + حصته بالأوامر المفتوحة (الشرائي دولار · البي |
| 2973 | `_rec_rs` | 💠 لقطة إعادة استثمار الدوري (نفس شكل `_ri_state_of`): usd=True ⇒ الشرائي بس (الرقم دولار) |
| 2987 | `_rec_handoffs_of` | 🪙 العملة المحرَّرة من الدوري ⇒ نفس طريق عملة DCA البيعي (للمُراكِم بنسبة العملة إذا مفتوح على نفس ال |
| 3014 | `_rec_coin_events` | 🪙 أحداث دفتر العملات (مراقبة): كل صفقة بيعي بجزئها المحرر (الخسارة تنقص — مثل DCA البيعي) + عملة كل  |
| 3027 | `_rec_ledger_book` | 💵 الدفتر اليومي للدوري — كل حدث مرة وحدة بمعرّفه وبيومه الحقيقي (حتى لو اللوحة كانت طافية وقته): |
| 3094 | `_rec_range` | 📏 نطاق الأوامر الدورية (أدنى، أعلى): من الكرت (الحالة) وإلا من الإنشاء · صفر = بلا حد — نفس المحرك |
| 3108 | `_rec_snapshot` | 🔁 بيانات كرت الدوري: كل أمر مفتوح بحسبته (الهدف · لو طلع هسه) أو المعدل · المستثمر وحد الأمان · 💠 دا |
| 3211 | `_rec_control` | 🔁 أزرار الدوري — اللوحة تكتب **حقل طلب بس** بملف الحالة والمحرك ينفّذ (ولا أمر يطلع من اللوحة نفسها) |
| 3220 | `put` |  |
| 3316 | `_rec_msg` | 📨 نص تيليغرام لحدث واحد — قصير وواضح (والتطبيق ياخذ منه «ربح الصفقة») |
| 3382 | `_rec_notify` | 📨 إشعار الدوري من أحداث حالته: كل حدث مرة وحدة (المؤشر محفوظ بملف) · أول مرة يشوف البوت ⇒ آخر 10 دقا |
| 3437 | `_is_va` |  |
| 3441 | `_va_p` | إعداد البوت كما يقرؤه المحرك: من الكرت («set_*» بالحالة) وإلا من الإنشاء |
| 3455 | `_va_gd` | 🛡️ v3.36.5: (الحماية تعمل؟ مسافة إعادة الشراء ككسر) — نفس المحرك: بالنسبة = نسبة النزول · بالوقت = ن |
| 3464 | `_va_hg` | ♾️×💹 v3.36.6: إعدادات التعاوني (الحماية + الشبكة فوق سعر التشغيل) — (درجة %، دولار الأمر، إعادة الاس |
| 3474 | `_va_hg_nf` | 📉 معامل ربح الشبكة الصافي (نفس `net_factor` لبوت الإنفنتي) — g ككسر |
| 3484 | `_va_hg_grid` | أوامر الشبكة الحية وذاكرتها من ملف حالتها بمجلدها (قراءة فقط) — للكرت |
| 3493 | `_va_p0` | سعر البداية كما يقرؤه المحرك: المحفوظ · وإلا سعر أول خطوة بسجلها · وإلا السعر الآن (بوت جديد أو قديم |
| 3513 | `_va_pos` | (العملة التي يحملها البوت، كلفتها بالدولار) |
| 3524 | `_va_next_tgt` | هدف الخطوة القادمة — نفس معادلة المحرك |
| 3531 | `_va_cfg_txt` | ⚙️ إعدادات بوت مسار القيمة بسطر واحد (للتقرير والكرت) |
| 3552 | `_va_gd_txt` |  |
| 3563 | `_va_pm` | 📉📈 v3.35.0: البوت يخطو بالنسبة (نزول X% / صعود Y% عن آخر خطوة) بدل الوقت |
| 3568 | `_va_next_line` | سطر «الخطوة القادمة» للرسائل: موعد (بالوقت) أو سعرا المستويين القادمين (بالنسبة) |
| 3585 | `_va_sim_step` | خطوة واحدة بنفس قواعد المحرك بالضبط ⇒ (الفعل، دولار الأمر، عملة الأمر، الكمية بعده، الكلفة بعده، ربح |
| 3621 | `va_plan` | 📋 v3.35.0: جدول مسار القيمة — نفس خطوات المحرك بالضبط على مسار أسعار محدد: |
| 3821 | `_va_plan_hg` | 📋 ♾️×💹 التعاوني: تحت سعر التشغيل جدول المسار نفسه بالحرف (المحرك هناك مسار عادي) · فوقه سلّم الشبكة  |
| 3856 | `_va_snapshot` | 💹 بيانات كرت مسار القيمة: الهدف القادم مقابل قيمة العملة الآن · ماذا سيفعل · الكلفة والميزانية · الم |
| 4003 | `_va_del_all` | 🗑 v3.35.2: «بع العملات ثم احذف» المعلّقة {مجلد البوت: {ts, bot_id, sym}} — بملف اللوحة (المحرك لا يك |
| 4012 | `_va_del_set` |  |
| 4025 | `_va_del_of` | الطلب المعلّق لهذا البوت بالذات (نفس المجلد **ونفس المعرّف** — بوت جديد بنفس اسم المجلد لا يُحذف بال |
| 4035 | `_va_del_abort` | البيع لم يكتمل ⇒ لا حذف: الطلب يُلغى (ولا يبقى «بيع الكل» معلّقاً يتنفّذ لاحقاً بالغلط) · إشعار واضح |
| 4047 | `_va_del_do` |  |
| 4057 | `_va_del_tick` | 🗑 من حلقة الإشعارات (كل بضع ثوانٍ): بعد ما يحسم المحرك «بيع الكل» يُحذف البوت — أو يُلغى الحذف لو بق |
| 4078 | `_va_control` | 💹 أزرار مسار القيمة — اللوحة تكتب حقل طلب فقط بملف الحالة والمحرك ينفّذ |
| 4242 | `_va_msg` | 📨 نص تيليغرام لحدث واحد من مسار القيمة — بالفصحى (والتطبيق يأخذ منه «ربح الصفقة») |
| 4342 | `deploy_va` | 💹 v3.34.0: ينشئ بوت «مسار القيمة». الإعدادات كلها تتغيّر لاحقاً من الكرت (⚙️) — إلا العملة والمحفظة  |
| 4452 | `va_w0_api` | 👛 v3.36.11 — قبل التشغيل بـ«أول طلب من المحفظة»: كم عملة حرة بمحفظتك (رصيد OKX الحر − ما تحتاجه بوتا |
| 4508 | `va_plan_api` | 📋 v3.35.0: جدول ما قبل التشغيل — نفس قراءة إعدادات النشر (بلا مفاتيح ولا كتابة) ⇒ va_plan عند السعر  |
| 4595 | `_bt_path` | مسار عشوائي واقعي من N+1 نقطة ينتهي عند سعر بدايته بالضبط: مشي عشوائي للوغاريتم السعر بتقلّب يتنقّل  |
| 4955 | `_bt_fakes` | الوحدات التي يأخذها المحرك بدل الحقيقية — داخل المحرك فقط |
| 5149 | `_bt_exec` | يشغّل مصدر المحرك كبرنامج رئيسي في مجلده — مثل التشغيل الحقيقي تماماً — مع العالم المزيّف · |
| 5238 | `_bt_run` | محرك واحد على مسار واحد ⇒ الصفقات · المحفظة على طول المسار · ربح دفتر المحرك نفسه · النتيجة (بداية = |
| 5332 | `_bt_trade` | 💰 ربح البيع والشراء للصفقات المكتملة — صافي العمولة المدفوعة فعلاً — و📦 المفتوح عند النهاية بسعر الب |
| 5441 | `_bt_summary` | أرقام المسار الواحد — كلها من المنصة التجريبية (المحفظة) ودفتر المحرك نفسه |
| 5627 | `bt_prep` | 🧪 ما تحتاجه النافذة قبل البدء: السعر الحالي · قواعد العملة · محفظة مقترحة · تقلّب العملة |
| 5688 | `bt_start` | ▶️ يبدأ الاختبار: عمليات منفصلة بأولوية منخفضة · اختبار واحد في المرة · لا مفاتيح في ملف المهمة |
| 5753 | `_bt_hist` | 📈 شموع OKX الحقيقية المسكّرة بين t0 و t1 (الأقدم أول) — من التخزين المحلي أولاً، والناقص صفحة صفحة ل |
| 5790 | `_bt_ohlc` | 🕯️ كل شمعة ⇒ 4 نقاط: الفتح ← الأدنى ← الأعلى ← الإغلاق (الصاعدة) أو الفتح ← الأعلى ← الأدنى ← الإغلا |
| 5798 | `_bt_spawn` |  |
| 5808 | `_bt_real_prep` | 📈 بالخلفية: لكل مسار فترته من الماضي (1 = الأخيرة · 2 = التي قبلها …) ⇒ px_n.json ⇒ ثم العمّال |
| 5875 | `bt_status` |  |
| 5934 | `bt_path` |  |
| 5949 | `bt_stop` |  |
| 5969 | `_bt_dry_cfg` | الإعدادات كما يكتبها النشر الحقيقي بالحرف: دالة النشر نفسها على جذر مؤقت — بلا مفاتيح ولا تشغيل ولا  |
| 6009 | `_bt_child` | عامل الاختبار: بلا شبكة · أولوية منخفضة · يكتب كل مسار حين ينتهي (s_n ملخص · p_n تفاصيل) |
| 6107 | `_rec_audit` | 🧮 تدقيق الدوري (قراءة فقط): هوية إعادة الاستثمار (كل اللي انعاد استثماره = بالحصّالة + بالأوامر + ان |
| 6147 | `_loss_load` |  |
| 6152 | `_loss_split` | 🔁 خروج «كل أمر على حدا» شمل أكثر من أمر (بيع يدوي للكل/لأوامر مختارة): نتيجة كل أمر لحاله من نفس الت |
| 6186 | `_loss_fmt` |  |
| 6192 | `loss_tick` | 📉 v3.25.4: يقرا الخسائر الجديدة من سجلات البوتات والمُراكِمات (قراءة بس — ولا شي يتحرك ولا يتغيّر بب |
| 6344 | `loss_view` | 📉 صفحة الخسائر: لكل محفظة مجموعها (دولار + كل عملة + ما يقابلها بالدولار وقتها) ومنين جت · والقائمة  |
| 6388 | `_ri_eligible` | (مُراكِمات مؤهلة، سبب الانتظار) — نفس العملة · مفعّل · نسبة عملة > 0 · **نفس المحفظة**. |
| 6411 | `accum_coin_handoff` | 🪙 يستلم العملة المحرَّرة من إعادة الاستثمار ويوزّعها مباشرة على المُراكِم — خلال ثوانٍ. |
| 6513 | `handoff_loop` | 🪙 يلحق تسليمات العملة خلال ثوانٍ من الإطفاء أو التفكيك — بدل انتظار جولة نص الليل. |
| 6528 | `_acc_last_run` |  |
| 6531 | `_acc_mark_run` |  |
| 6537 | `_acc_has_pending` | هل في رصيد متراكم ينتظر شراءً؟ |
| 6549 | `accum_loop` | ⏰ الجولة الرئيسية: مرة واحدة بعد منتصف الليل (نهاية اليوم). |
| 6572 | `acc_withdraw` | 📤 يحوّل مبلغاً من الرصيد المتراكم للصندوق النهائي — يصير دولار حر بحسابك، لا يُشترى به. |
| 6607 | `acc_coin_out` | 📤 v3.23.1: جزء من مخزون المُراكِم (أو كله) ⇒ 🪙 الصندوق النهائي كعملة — ما تنباع ولا تتحرك بالمنصة. |
| 6658 | `_acc_locked` |  |
| 6659 | `_w` |  |
| 6679 | `acc_alloc_summary` | 📊 محاسبة أرباح أمس — 👛 لكل محفظة لحالها (v3.22.9): ربح بوتاتها · وُزّع لمُراكِماتها · غير مخصّص (يمن |
| 6727 | `acc_log` | 📜 v3.26.3: سجل المُراكِم — من سجلاته المحفوظة بحالته (نصيب كل يوم · شراء · عملة استلمها · بيع · نقل  |
| 6797 | `acc_snapshot` | 📇 بيانات بطاقات المُراكِم للوحة |
| 6854 | `global_daily` |  |
| 6868 | `_bot_trade_all` | 📈 v3.36.33: ربح التداول لكل بوت بكل أيامه (عادي + 💠 — نفس `trade_period` للويدجت والتقارير والأرشيف) |
| 6892 | `_rate_fix` | 📈 v3.36.33 (المالك 13-11): معدل الربح لكل بطاقة من تداولها هي ÷ أيام تشغيلها — بدل عدّاد الربح (يبقى |
| 6917 | `overview` |  |
| 6981 | `history_of` |  |
| 6994 | `feed_all` | يدمج آخر الأحداث عبر كل البوتات، مرتّبة بالأحدث — لمركز الإشعارات الداخلي |
| 7018 | `_add` |  |
| 7039 | `series_of` |  |
| 7053 | `write_cfg_keys` |  |
| 7061 | `_tail_reason` | يستخرج سبب موت البوت من ذيل سجله (آخر سطر خطأ مفهوم) |
| 7086 | `_pip` | 🧰 تشغيل pip — أوبنتو 24.04 يرفض التنصيب بلا --break-system-packages (PEP 668). |
| 7103 | `libs_status` | 📋 حالة كل مكتبة: منصّبة؟ بأي نسخة؟ تستورد فعلاً؟ |
| 7128 | `libs_action` | 🔧 install = الناقص فقط · repair = إعادة تنصيب بنفس النسخة · upgrade = الأحدث. |
| 7164 | `PKGS_NAMES` |  |
| 7167 | `_drop_reinvest` | 📄 ينزّل reinvest.py بمجلد البوت جاهزاً — **مطفي** حتى يشغّله الزبون. |
| 7666 | `demo_runner_src` | 🧪 مصدر holy_demo.py: منصة الصندوق المغلق نفسها (_BtEx · _bt_route · _bt_fakes — نفس المصدر، مو نسخة) |
| 7724 | `_one_write` | 🔒 v3.36.62: مشغّل «نسخة وحدة» بمجلد البوت (يُكتب من جديد بكل إقلاع) |
| 7738 | `_one_held` | 🔒 v3.36.62: نسخة من المحرك تمسك قفل المجلد الآن؟ (نطلّ على القفل بلحظة ونتركه — يشتغل على ويندوز ولي |
| 7772 | `_one_pid` |  |
| 7803 | `deploy_demo` | 🧪 v3.36.46: بوت ديمو بالمحرك الحقيقي نفسه — الإعداد = إعداد النشر الحقيقي بالحرف (دالة النشر نفسها ب |
| 7864 | `_demo_bal` | 🧪 أرصدة بطاقة الديمو وأوامرها المفتوحة — من محفظته الوهمية (نفس حقول BAL) |
| 7887 | `_demo_cfg_child` | عملية منفصلة بلا شبكة: إعداد النشر الحقيقي بالحرف (دالة النشر نفسها على جذر مؤقت) |
| 7899 | `launch` | 🔒 v3.36.62: إطلاق واحد بنفس اللحظة لكل مجلد · بوت تشغّله هذي اللوحة ما ينطلق مرة ثانية · كل بوت عبر  |
| 7910 | `_launch_do` |  |
| 7990 | `stop_bot` |  |
| 8014 | `bot_pids` | 🔎 عمليات المحرك لهذا المجلد — المطابقة بـ/proc/<pid>/cwd مو بسطر الأمر. |
| 8051 | `_is_eng_cmd` | سطر أمر عملية = محرك بوت؟ (المطابقة دائماً مقصورة على مجلدات البوتات — cwd أو مسار الجذر) |
| 8057 | `kill_bot_pids` | 🛑 إنهاء لطيف ثم قسري — ويرجّع عدد اللي ماتوا. |
| 8084 | `kill_external` |  |
| 8110 | `_dca_tg_get` |  |
| 8118 | `_dca_tg_set` |  |
| 8132 | `_dca_finish_scan` | 🏁 v3.22.1 (ح٤): بوت DCA خلّص «آخر دورة» (phase=finished) ⇒ توقفه اللوحة وتطفّي الحارس (ما يرجّعه) وت |
| 8165 | `watchdog_loop` |  |
| 8209 | `startup_bat` |  |
| 8216 | `boot_enabled` |  |
| 8220 | `boot_toggle` |  |
| 8243 | `_hist_window` | 📒 v3.22.6: أوزان الربح لكل يوم من سجل صفقات البوت بين لحظتين (t0, t1] — بيع عادي · لحاق · تحرير إعاد |
| 8269 | `_book_split` | يقيّد المبلغ بالدفتر اليومي: على أيامه حسب الأوزان (المجموع بالضبط = المبلغ) — أو كله اليوم لو ماكو  |
| 8283 | `ledger_tick` |  |
| 8393 | `_ri_stat` | لقطة رقمية لإعادة الاستثمار ببوت واحد — كلها بالدولار عند سعر الدرجة. |
| 8423 | `daily_earn_map` | 📅 ربح كل يوم من **سجل صفقات المحرك** — المصدر الحي. |
| 8467 | `position_of` | 💼 المركز الكامل لبوت واحد — **كل سنت محسوب من الحالة**. |
| 8568 | `_gd_empty` |  |
| 8573 | `_gd_migrate` | 🔧 ترحيل ملف v3.9 (مفتاحه رمز الزوج) إلى v2 (مفتاحه المحفظة + العملة). |
| 8620 | `_gd_load` | 📂 يقرا ملف الرقابة. ملف تالف ⇒ نسخة احتياطية قبل أي كتابة (ولا تسوية تنمحي). |
| 8642 | `_gd_save` |  |
| 8654 | `_gd_wid` | 🔑 معرّف محفظة ثابت عبر الإقلاعات — بصمة من المفتاح، ولا حرف منه يُخزَّن. |
| 8660 | `_gd_wallet` |  |
| 8671 | `_gd_coin` |  |
| 8680 | `_gd_hist` | 📜 سطر بسجل التسويات — منو ومتى وليش وبكم. |
| 8708 | `_gd_book_hist` | 🧾 قيد تلقائي **واحد لكل يوم** (مو لكل فحص): مطابقة الدفتر بتنفيذات المنصة. |
| 8731 | `_gd_event` | 🗒️ حدث بخط الزمن — نفس المفتاح وهو مفتوح ⇒ يتحدّث بدل ما يتكرر. |
| 8757 | `_gd_resolve` | ✅ حدث مفتوح زالت أسبابه ⇒ «انحلّ» (يبقى بالسجل). |
| 8770 | `_gd_md` | نص آمن لـMarkdown تيليغرام — الرموز الخاصة تكسر الرسالة فتضيع. |
| 8775 | `_gd_bot_ids` | 🆔 بادئات clOrdId المحتملة للبوت — نفس معادلة المحرك بالضبط (بلا لمسه). |
| 8806 | `_gd_hist_scan` | 📜 من سجل صفقات البوت: آخر تنفيذ (وقته وسعره) · آخر دورة · رفض حديث. |
| 8855 | `_gd_rungs` | 🪜 كل أسعار الدرجات الموجودة بحالة البوت (حي + ذاكرة + مخزن) لكل جهة. DCA الشرائي: درجاته أوامر شراء  |
| 8879 | `_gd_wallets` | 👛 المحافظ المراقَبة: كل محفظة عليها بوت حقيقي، ومحفظة المُراكِم (أول محفظة بالإعدادات). |
| 8910 | `_gd_wlabel` | 🏷️ اسم المحفظة للعرض — رقمها بالواجهة + اسمها + عملات بوتاتها (بلا أي مفتاح). |
| 8937 | `_gd_errtxt` |  |
| 8949 | `_gd_pages` | 📄 صفحات OKX (100 لكل صفحة). يرجع (البنود، مكتملة؟) — و(None, False) لو فشلت الأولى. |
| 8978 | `_gd_free_claims` | 🤝 v3.25.5: اللي يحتاجه البوت **حر** بالمحفظة (مو داخل أمر بالمنصة) — {عملة: كمية}: |
| 9042 | `coin_users` | ⚠️ v3.25.5: قبل الإنشاء — مين يستعمل نفس العملة بنفس المحفظة (بوتات + مُراكِمات) وشكد ماسك حر. قراءة |
| 9076 | `_gd_gather` | 📡 لقطة محفظة: حالات البوتات ثم أدلة المنصة ثم الرصيد ثم الأوامر المفتوحة. |
| 9432 | `_gd_side_ar` |  |
| 9436 | `_gd_apply` | 🧮 يدمج لقطة محفظة بملف الرقابة — منطق خالص بلا شبكة (يُختبر لوحده). |
| 9814 | `_gd_is_open` |  |
| 9819 | `_gd_alerts` | 🚨 التنبيهات المفتوحة (شارة القائمة): فروق عملات مؤكدة + أحداث حمراء/برتقالية. |
| 9839 | `_gd_outbox` | 📨 الرسائل المستحقة — كل حالة مرة وحدة (محفوظة بالملف، ما تنعاد بإعادة التشغيل). |
| 9905 | `_gd_qa_f` | رقم آمن: فاضي ⇒ 0 · مو رقم ⇒ nan (حتى ينكشف كسجل تالف بدل ما ينبلع). |
| 9915 | `_gd_qa_bot` | 🧮 لقطة كميات بوت شبكة من ملف حالته — منطق خالص (يُختبر لوحده · بلا شبكة). |
| 10017 | `_gd_qa_event` | 🗒️ حدث تدقيق: مرة لكل حالة — «علمت» عليه يسكّته لحد ما يتغيّر الرقم جوهرياً (>25%). |
| 10036 | `_gd_qa_keep` | أثناء التأجيل (فحص ما يقارن) الحدث المفتوح يبقى مثل ما هو — ما ينحل بلا دليل. |
| 10042 | `_gd_qty_audit` | 🧮 تدقيق الكميات الدوري — منطق خالص على لقطات جولة الرقابة (بلا شبكة · بلا كتابة بملفات البوتات). |
| 10404 | `_gd_qa_sample` | 👀 يلمح أوامر البيع الحيّة لكل بوت شبكة (مشترى/مخزون) — قراءة ملف الحالة فقط، بلا شبكة ولا كتابة. |
| 10435 | `qa_sample_loop` | 👀 حلقة اللمح — خفيفة (ملفات محلية)، وأي خطأ ما يوقفها. |
| 10446 | `guard_qa_lines` | 📄 قسم «تدقيق الكميات» بالتقرير التشخيصي. |
| 10542 | `_cw_low` | ① رسالة واحدة للمحفظة حين لا يكفي الدولار الحر **غير المحجوز** أمر الشراء — ⏳ v3.36.58: دولار DCA ال |
| 10608 | `_tp_rej_line` | سطر شراء رفضته المنصة لنفاد الدولار؟ (🪜 «⚠️ [رفض أمر شراء] …: Order failed. Insufficient USDT» · ♾️  |
| 10618 | `_tp_rej_usd` |  |
| 10627 | `_tp_rej` | ⏳ v3.36.61: المنصة نفسها رفضت أمر شراء لهذا البوت لأن الدولار لا يكفي — بعد `since` (غلقه أو فتحه ال |
| 10653 | `_tp_kind` |  |
| 10657 | `_tp_stored` | ⏳ المحفوظ خلف الأرضية [(سعر، كمية)] من الأعلى — ♾️ ➕ 🎚️ مخزن الإيقاف · 🪜 الخانات اللي قطعها السعر +  |
| 10671 | `_tp_split` | ⏳ v3.36.74 (المالك: «العدد يلحق السعر»): المحفوظ قسمان — الفايتة فوق السعر الآن (تُشترى بأمر واحد بس |
| 10678 | `_tp_cover` | كم مستوى من البداية يغطيه الدولار (سعر الشراء ≤ السعر × 1.005 ولا فوق المستوى · هامش 0.2%) — المستوي |
| 10696 | `_tp_gap_top` | ⏳ مكان الغلق = بداية الفجوة (كأنه مغلق من قبل): فوق أعلى مستوى شراء يريده البوت ولا أمر حي له — المح |
| 10773 | `_tp_live_under` | دولار أوامر الشراء الحية تحت الحد (تنسحب للمخزن ⇒ دولارها يتحرر — ملك مخزن هذا البوت) |
| 10797 | `_tp_close` | ⏳ يغلق المؤقت من بداية الفجوة — الأرضية بالمحرك = الأعلى من (أرضيتك · المؤقت) · حقول التحكم فقط |
| 10824 | `_tp_sync` | 🚰 الأرضية بالمحرك = الأعلى من الحنفيتين — تغيّرت من مكان ثاني ⇒ فوق المؤقت = حنفيتك · تحته = المؤقت  |
| 10840 | `_tp_rec` |  |
| 10848 | `_tp_own_floor` | 🚰 أرضيتك أنت (حنفيتك) — للكرت وأزراره · بلا مؤقت = أرضية المحرك |
| 10854 | `_tp_temp_floor` |  |
| 10859 | `_tp_silent` | 📦 أسطر عبور الدرجات تسكت للبوت اللي يحبسه المؤقت وحده (ما ينادي) |
| 10865 | `_tp_budget` | الدولار الحر غير المحجوز لهذا البوت = المتاح − المحجوز لـ DCA البيعي − ما حرّرته أوامر البوتات المغل |
| 10880 | `_tp_owner` | 🚰 حنفيتان على أنبوب واحد: إيقافك (⏸) والمؤقت (⏳) — الشراء يمشي بس لما الثنتان مفتوحتان · ولا وحدة تف |
| 10922 | `_tp_open` | 🔓 يفتح المؤقت لبوت واحد بقرار المالك: يشتري من البداية ما يغطيه الدولار غير المحجوز (+ دولار مخزنه ه |
| 10975 | `_cash_watch` | ⏳ v3.36.58 — وقف الشراء المؤقت لبوتات الشبكة (♾️ ➕ 🎚️ 🪜): الدولار الحر غير المحجوز لا يكفي أمر البوت |
| 11099 | `_cw_release_all` | ⏳ v3.36.58: وقف الشراء المؤقت يُفتح بقرار المالك فقط — إيقاف الرقابة أو إطفاء المفتاح لا يفتح شيئاً  |
| 11104 | `_cw_card` | ③ شارة الكرت: ⏳ بالمؤقت {tp, temp, own, n (المحفوظ), k (يغطيه الدولار)} · أو ينتظر دولاراً بلا غلق { |
| 11121 | `guard_scan` | 🛡️ فحص كامل لكل المحافظ. الشبكة خارج قفل الملف، والدمج تحت القفل. |
| 11234 | `link_audit` | 🔗 v3.26.4: يكشف أي رقم ما انربط — لكل بوت حي ومحذوف · لكل نوع · اليوم + الدفاتر كلها (قراءة بس · ولا |
| 11465 | `_gd_link_scan` | 🛡️🔗 كل جولة رقابة: الترابط ⇒ g["link"] (للنافذة) · كل ❌ ⇒ حدث مفتوح (تيليغرام مرة) · ينحلّ لحاله لما |
| 11483 | `link_now` | 🔄 «افحص الترابط هسه» من نافذة الرقابة |
| 11494 | `guard_alerts` | 🚨 للشارة بالقائمة — نفس المفتاح القديم `guard` باللقطة المجمّعة. |
| 11501 | `guard_view` | 🖥️ كل ما تحتاجه نافذة الرقابة — بلا أي مفتاح أو سر. |
| 11560 | `guard_ack` | ✅ قرار المستخدم على تنبيه — كله يُسجَّل بمنو ومتى وليش. |
| 11642 | `guard_cfg` | ⚙️ مفاتيح الرقابة: التصحيح التلقائي · الإيقاف المؤقت · 💵 إيقاف الشراء تلقائياً حين ينفد الدولار (v3. |
| 11672 | `guard_selfcheck` | 🩺 ثوابت الرقابة: التسوية = مجموع سجلها · ولا خانة مستحيلة. |
| 11697 | `guard_report_lines` | 📄 قسم الرقابة بالتقرير التشخيصي. |
| 11743 | `app_dev_watch` | 📱 v3.25.2: موبايل مربوط سكت أكثر من 30 دقيقة ⇒ سطر بالسجلات (مرة) · رجع ⇒ سطر «رجع اتصل». الإشعارات  |
| 11770 | `guard_loop` | 🛡️ يفحص كل 10 دقائق. أول فحص بعد دقيقة (حتى تحمّل الأسعار والأرصدة). |
| 11785 | `selfcheck` | 🩺 فحص ذاتي — يمسك أي تناقض بالأرقام قبل ما يكلّفك فلوس. |
| 11844 | `reconcile` | 🧾 مطابقة شاملة — كل دولار وكل عملة، بكل الحالات. |
| 11936 | `_pv_cfg_txt` | ⚙️ إعدادات بوت الجرد بسطر واحد (للتقرير). |
| 11974 | `_pv_num` |  |
| 11984 | `_ri_keyset` | 📒 v3.22.6: البوتات اللي بيها إعادة استثمار (أرشيفها بيه 💠 · أو حالتها مستعملة · أو المحذوف كان عنده  |
| 12001 | `_pv_per_rows` | 📚 v3.22.3: محرّك الأيام الوحيد — لكل بوت ولكل يوم (مباشر n · معاد r · بيعات c · الدفتر lv · المصدر). |
| 12061 | `_arc_live` | 💠 الأرشيف لكل بوت + آخر البيعات من سجل صفقات البوتات الحية (دمج بالأكبر — نفس قاعدة `reinvest_tick`  |
| 12081 | `profit_view` | 📊 ربح التداول **بيوم ما انكسب** (مو يوم ما انحرر) — لكل بوت جرد ولكل يوم. |
| 12145 | `_sym` |  |
| 12218 | `_bkey` |  |
| 12289 | `_rep_step` |  |
| 12297 | `_rep_rtop` | مستطيل رأسه مدوّر 4px وقاعدته مربعة (نهاية البيانات بس). |
| 12304 | `_rep_bars_svg` | 📊 أعمدة ربح التداول (مباشر تحت · معاد استثماره فوق) — SVG ثابت بلا جافاسكربت (يطبع مضبوط). |
| 12351 | `_rep_arc` |  |
| 12361 | `_rep_segs` | شرائح الدائري: أكبر 5 بوتات (كل واحد بلونه الثابت) + «غيرها» رمادي — ≤ 6 شرائح. |
| 12372 | `_rep_donut_svg` |  |
| 12484 | `_rep_src_of` |  |
| 12488 | `_rep_src_donut` | 🍩 منين جا ربح الدولار: شريحة لكل مصدر (الجرد · DCA الشرائي · الدوري الشرائي · المُراكِمات) — الخسارة |
| 12510 | `_rep_map_svg` | 🗺️ لقطة الخريطة (ثابتة — تنطبع): لكل محفظة البوتات ⇒ 📥 الربح المحرر ⇒ المُراكِمات و💰 الصندوق النهائي |
| 12610 | `_prev_month` | 📅 v3.36.12: الشهر السابق — (آخر يوم بيه كتاريخ · عدد أيامه) |
| 12616 | `report_html` | 🖨️ التقرير المصوّر (v3.30.0 — من جديد) — ملف HTML واحد مستقل: الچارتات والخريطة مرسومة بداخله (بلا إ |
| 12966 | `reinvest_tick` | 💠 أرشيف يومي **لكل بوت**: الحصة العادية · المعاد استثماره · عدد البيعات — ويعيش للأبد. |
| 13030 | `_tp_cnt` | عدد بالعربي الصحيح: بيعة وحدة · بيعتين · 5 بيعات · 12 بيعة. |
| 13040 | `_tp_wd` |  |
| 13047 | `_tp_md` | نص متغيّر داخل رسالة Markdown — نهرّب علاماتها حتى ما ترفضها تيليغرام. |
| 13055 | `_hist_day_parts` | 📜 من سجل صفقات بوت واحد، لكل يوم: {n: الحصة العادية × المعامل · r: المعاد استثماره · c: البيعات}. |
| 13103 | `_ri_state_of` | 💠 لقطة إعادة الاستثمار من ملف حالة: الربح اللي لسه داخل الأوامر · المسلَّم للمُراكِم · النسبة. |
| 13133 | `_tp_bots` | بوتات الدولار (جرد بأنواعه) — نفس اللي يدخل السجل اليومي: بلا ديمو وبلا DCA وبلا الدوري (دفاترهم من  |
| 13144 | `trade_period` | 🧮 ربح التداول لفترة (تواريخ شاملة) — لكل عملة ولكل يوم: بدون · 💠 · المحرر · البيعات. |
| 13234 | `coin_ledger_tick` | 🪙 v3.22.2: «الربح المحرّر بالعملات» — مراقبة بس (ما يدخل أي حساب ثاني): |
| 13299 | `coins_period` | 🪙 الربح المحرّر بالعملات لفترة (تواريخ شاملة): {العملة: {"dca", "ri", "rec", "t"}} — من دفتر العملات |
| 13327 | `_ct_day` |  |
| 13331 | `_ct_events` | (المعرّف، المحرر q، المعاد استثماره qr، الوقت) لكل دورة — نفس اللي يقراه سجل ربح اليوم (`bot_day_eve |
| 13346 | `_ct_backfill` | أول مرة بس: اللي بدفتر العملات وما لگيناه بسجلات البوتات الحية (بوت محذوف · دورات أقدم من سجل البوت) |
| 13381 | `coin_trade_tick` | 🪙 v3.30.0: دفتر «ربح تداول العملات» — كل دورة مرة وحدة بمعرّفها وبيومها الحقيقي (حتى لو اللوحة كانت  |
| 13448 | `_ct_name` |  |
| 13458 | `coin_trade_period` | 🪙 ربح تداول العملات لفترة (تواريخ شاملة) — من الدفتر: لكل عملة · لكل بوت · لكل يوم (المحرر q + المعا |
| 13503 | `coin_trade_all` | 🪙 ربح تداول العملات الكلي لكل عملة (كل الأيام · ويّا المحذوف). |
| 13508 | `acc_pl_tick` | 💵 v3.30.0: ربح بيع المُراكِمات يوم بيوم — كل بيعة مرة وحدة (`مُراكِم\|وقتها` — نفس علامة دفتر الربح)  |
| 13578 | `acc_pl_period` | 💵 ربح بيع المُراكِمات لفترة (تواريخ شاملة): المجموع · لكل مُراكِم · لكل يوم (الخسارة تنقص). |
| 13627 | `_pf_load` |  |
| 13632 | `_pf_save` |  |
| 13639 | `_pf_acc_wid` | 👛 محفظة المُراكِم (نفس مفاتيح شرائه — `_acc_keys`) |
| 13648 | `_pf_wallets` | {مفتاح الدفتر (مجلد البوت): wid} للبوتات الحقيقية الحية · {wid: التسمية} · {wid: [البوتات]} |
| 13662 | `_pf_hid_map` | 🪙 معرّف تسليم العملة ⇐ (مفتاح البوت، الرمز): من حالات البوتات الحية + دفتر العملات (يبقى بعد حذف الب |
| 13687 | `_pf_W` |  |
| 13698 | `_pf_log` | سطر بسجل الصندوق · `merge` (v3.23.0): الربح المباشر ينزل دفعات صغيرة طول اليوم ⇒ يتجمّع بسطر واحد لك |
| 13718 | `_pf_edge` |  |
| 13724 | `_pf_add_usd` | 💵 دولار نزل للصندوق النهائي ⇒ يتقسّم على الصناديق بنسبها · الباقي «غير مقسّم» (بالضبط — ولا كسر يضيع |
| 13739 | `_pf_add_coin` | 🪙 عملة نزلت للصندوق النهائي — تبقى «غير مخصّصة» (ما تتقسّم بالنسب) لحد ما تخصّصها لصندوق بيدك |
| 13750 | `_pf_lo` | أقدم يوم بنافذة اللحاق — اللي قبله انحسم |
| 13756 | `_pf_ghost_add` | 👻 v3.23.0: مُراكِم انتهى أو انتقل لمحفظة ثانية ⇒ أنصبته المسجّلة (أيام نافذة اللحاق، من يوم بدايته ع |
| 13771 | `profit_tick` | 💰 v3.23.0 — لكل محفظة (= مفتاح API) صندوقين · دفتر للعرض (ولا شي يتحرك بالمنصة): |
| 14026 | `profit_close_acc` | 🛑 v3.23.0: إنهاء مُراكِم — اللي جمّعه كله ربح ⇒ 💰 الصندوق النهائي بمحفظته: المخزون كعملة (ما تتقسّم  |
| 14087 | `profit_move_acc` | 👛 v3.23.0: نقل مُراكِم لمحفظة ثانية ⇒ أنصبته المسجّلة تبقى على محفظته القديمة (`ghost`) — قبلها يقيّ |
| 14100 | `profit_op` | 💰 أوامر الصندوق النهائي (دفتر للعرض — ولا شي يتحرك بالمنصة): |
| 14264 | `_pf_amt` | مبلغ الصرف: «all» = الكل بالضبط · فرق تقريب ≤ نص سنت = الكل · أكثر من الرصيد ⇒ رسالة |
| 14282 | `flow_view` | 🗺️ لقطة الخريطة (v3.23.0) — لكل محفظة: البوتات ⇒ 📥 صندوق الربح المحرر ⇒ المُراكِمات (نهاية اليوم بنس |
| 14544 | `_loss_day` | 📉 v3.25.5: بهاليوم وبهالمحفظة صارت خسارة؟ (يوم سالب بالدفتر لبوت منها · خسارة دولار بصفحة الخسائر ·  |
| 14568 | `profit_audit` | 🧮 تدقيق دفتر الربح (للتقرير التشخيصي) — 👛 لكل محفظة ولكل يوم: |
| 14642 | `alltime_view` | 📈 v3.22.2: الإجماليات حتى الآن — البوتات الحية + **المحذوفة** (تنحفظ أرقامها لحظة الحذف) ⇒ ما تنقص ل |
| 14689 | `_tp_alltime` | 📈 إجمالي التداول حتى الآن = إجمالي المحرر (نفس رقم الكرت) + 💠 داخل الأوامر + 💠 للمُراكِم — ويّا المح |
| 14697 | `trade_book` | 📚 v3.22.3: أرقام الأيام بنفس محرّك التقرير (`_pv_per_rows`): |
| 14779 | `trade_stats` | 📊 للشريط والتقارير — من `trade_book` (نفس محرّك التقرير): متوسط اليوم (آخر 30 يوم) · المعدل الشهري ( |
| 14787 | `_bot_label` | اسم بوت للتقارير: العملة · النوع (· المجلد لو بوتين بنفس العملة والنوع) — والمحذوف يتعلّم. |
| 14803 | `trade_now` | 🔄 للشريط العلوي: ربح التداول اليوم ومكوّناته + مكوّنات إجمالي التداول. |
| 14814 | `_tp_range` | الفترة بالضبط: يومي = أمس · أسبوعي = آخر 7 أيام كاملة · شهري = **الشهر الميلادي الماضي كاملاً**. |
| 14826 | `build_report` | 📊 التقرير اليومي/الأسبوعي/الشهري — ربح التداول (بدون + 💠) لكل عملة ولكل يوم + الربح المحرر. |
| 14939 | `reinvest_report` | 💠 ملخّص إعادة الاستثمار (زر اللوحة) — نفس أرقام التقرير الرئيسي بالضبط، Markdown. |
| 14969 | `_tp_chunks` | حد تيليغرام 4096 حرف — نقسّم على حدود الأسطر. |
| 14983 | `_tg_report` | 📨 إرسال تقرير بأمان: يتقسّم تحت حد تيليغرام · ولو تيليغرام رفض التنسيق ينرسل نصاً عادياً — ما يضيع. |
| 15002 | `_key_type` | 🔗 نوع بوت من مفتاح الدفتر — الحي من إعداداته · المحذوف من سطره بالدفتر أو سجل المحذوفات |
| 15019 | `bot_day_events` | 🧾 v3.26.4: كل صفقة لبوت واحد بيوم — **من نفس المصدر اللي ينحسب منه رقمه** (فالسجل يجمع للرقم دائماً) |
| 15098 | `trade_log` | 🧾 سجل ربح اليوم (ضغطة 🔄 ربح التداول): الملخص من `trade_period` (نفس رقم الشريط) · لكل بوت رقمه وسطور |
| 15169 | `released_log` | 💵 الربح المحرر اليوم: من وين جا (كل بوت) · وين راح يروح (المُراكِم) · وحركة آخر 7 أيام. |
| 15215 | `flow_days` | 💵 حركة الأموال المحررة — آخر n يوم منتهٍ: كم تحرر · نصيب كل مُراكِم · كم بقى لك · وشنو انشرى فعلاً. |
| 15244 | `_flow_lines` | 💵 قسم «حركة الأموال المحررة» بالتقرير اليومي — آخر 7 أيام: من وين وين راحت. |
| 15271 | `ticker_cfg` | ⚙️ إعدادات الشريط من ملف الإعدادات الرئيسي — العملة بلا زوج تنكمل تلقائياً بـUSDT. |
| 15288 | `ticker_fetch` | 📡 سعر وتغير 24 ساعة لكل عملة بالشريط — OKX العام ثم Binance احتياطاً (قراءة عامة بلا مفاتيح). |
| 15320 | `ticker_view` |  |
| 15331 | `_ind_candles` | 🕯️ شموع الساعة (7 أيام) — قراءة عامة: OKX ثم Binance. ترجع من الأقدم للأحدث. |
| 15355 | `_ema` |  |
| 15365 | `_rsi` | 📉 مؤشر القوة النسبية — فوق 70 مشترى زايد · تحت 30 مباع زايد (تهدئة بطريقة وايلدر). |
| 15384 | `_atr_pct` | 🌊 متوسط حركة الساعة كنسبة من السعر — كل ما زاد، الشبكة تاكل درجات أكثر. |
| 15395 | `indic_cfg` |  |
| 15400 | `indic_fetch` | 📊 لكل عملة مختارة: الاتجاه · القوة النسبية · حركة الساعة · موقع السعر بمدى 7 أيام + مؤشر الخوف والطم |
| 15437 | `_fng_ar` | تصنيف مؤشر الخوف والطمع بالعربي. |
| 15451 | `indic_view` |  |
| 15478 | `indic_loop` | ⏱️ يحدّث المؤشرات كل 5 دقائق (شموع ساعة — ما تحتاج أسرع) · 📊 v3.26.5: ويّاها «المؤشرات» الكاملة (`in |
| 15659 | `_i2_signals` | إشارات المؤشرات العشرة عند الشمعة t: {مفتاح: (إشارة −1..+1 · سطر)} — نفس الدالة للحاضر وللفحص على ال |
| 15791 | `_i2_backtest` | 🎯 دقة كل مؤشر على نفس العملة: إشارة كل ساعة من الماضي ⇒ صح لو السعر بعد H ساعات راح باتجاهها (حركة > |
| 15875 | `ind2_coin` | 📊 كل المؤشرات لعملة وحدة + المعدل + الدقة (قراءة عامة من OKX بلا مفاتيح) |
| 15924 | `_i2_track` | 📒 دقّة حيّة: لقطة كل ساعة (السعر · المعدل · كل مؤشر) ⇒ بعد IND2_H ساعات تنحكم صح/غلط بسعر تلك الساعة |
| 15964 | `ind2_fetch` | ⏱️ كل العملات المختارة (⚙️ «📈 شريط الأسعار») — بفاصل حتى ما نتجاوز حد OKX العام |
| 15985 | `ind2_view` |  |
| 16007 | `ind2_api` | 📊 GET /api/indicators — لو لسه ما انحسب ⇒ يبدي بالخلفية والنافذة ترجع تسأل بعد ثواني |
| 16035 | `_mkt_db` |  |
| 16040 | `_mkt_stable` | 💵 عرض العملات المستقرة كلها يوم بيوم (DefiLlama — مجاني بلا مفتاح) — مرة كل 6 ساعات |
| 16061 | `_mkt_cb` | 🇺🇸 علاوة كوينبيس: BTC-USD بكوينبيس ÷ (BTC-USDT بـOKX × USDT-USD) − 1 · كل 5 دقائق (آخر 48 ساعة) + إغ |
| 16097 | `_mkt_cg` | 🌐 CoinGecko العام (مجاني بلا مفتاح): حجم السوق · تغيّر 24 ساعة · سيطرة BTC/ETH/USDT — كل 15 دقيقة +  |
| 16119 | `_mkt_back` | أقرب قيمة محفوظة قبل `days` يوم من t (يقبل يومين فرق) |
| 16128 | `_mkt_build` | 🧭 صفوف 🌐 السوق للنافذة — من المحفوظ (ولا طلب) |
| 16191 | `mkt_tick` | ⏱️ ويّا المؤشرات (كل 5 دقائق) — كل مصدر بوقته · قراءة عامة بس |
| 16208 | `mkt_view` |  |
| 16215 | `_mkt_rel` | 🎯 صدق 💵 السيولة و🇺🇸 العلاوة على البيتكوين: كل يوم بالماضي ⇒ قراءتهم وقتها ⇒ صح لو البيتكوين بعد 7 أي |
| 16262 | `_xc_ad` | 🧲 خط A/D (تايكن) + OBV + الحجم التراكمي + عوائد اللوغ |
| 16276 | `_xc_ad_at` | 🧲 قراءة يوم t: صافي السيولة (A/D + OBV ÷ الحجم) مقابل حركة السعر (بمقياس تذبذبه) ⇒ تجميع · تصريف · ص |
| 16298 | `_xc_rs_at` | 💪 قراءة يوم t: العملة ÷ البيتكوين — 7 و30 يوم + فوق/تحت متوسطه (20) |
| 16307 | `_xc_acc` |  |
| 16323 | `xc_coin` | 🧲💪 مؤشرات العملة الإضافية (برّه معدل 📊 وتصويت 🔮) على شموع اليوم — القراءة هسه + صدقها على ماضي نفس ا |
| 16401 | `_pro_db` |  |
| 16406 | `_pro_dk` | مفتاح اليوم (UTC) من ثوانٍ أو ملّي ثانية |
| 16414 | `_pro_merge` | يدمج [(اليوم, القيمة)] في السلسلة المحفوظة ويقصّها لآخر PRO_KEEP يوماً |
| 16424 | `_pro_okx` |  |
| 16429 | `_pro_due` |  |
| 16433 | `_pro_ls` | ⚖️ نسبة حسابات العقود الطويلة إلى القصيرة لكل عملة (OKX العام · يومي · 180 يوماً) — كل 6 ساعات |
| 16459 | `_pro_tk` | 🐂 حجم الشراء مقابل البيع بسعر السوق في العقود لكل عملة (OKX العام · يومي · بالدولار) — كل 6 ساعات |
| 16486 | `_pro_pc` | 🎲 نسبة البيع إلى الشراء (Put/Call) في خيارات OKX: العقود المفتوحة والحجم (يومي · 72 يوماً) — كل 6 سا |
| 16511 | `_pro_dv` | 🌡️ مؤشر التقلب الضمني DVOL من Deribit (يومي منذ 2021 أول مرة ثم الجديد فقط) — كل ساعة |
| 16547 | `_pro_mv` | 🔗 MVRV = القيمة السوقية ÷ القيمة المحققة (كلفة المالكين) — CoinMetrics المجاني · يومي منذ 2018 · لكل |
| 16580 | `_pro_pct` | موقع x بين القيم (0..1) |
| 16587 | `_pro_pctxt` | موقع القراءة من تاريخها بكلام: الأعلى/الأدنى أو «أعلى من x%» |
| 16598 | `_pro_sorted` | السلسلة مرتبة (الأيام · القيم) — fresh: إن كانت آخر قراءة أقدم من هذا العدد من الأيام تُعدّ متوقفة ( |
| 16607 | `_pro_ls_sig` | ⚖️ الإشارة عند اليوم i من تاريخه هو فقط: ازدحام في جهة ⇒ قراءة عكسية (−1..+1) |
| 16617 | `_pro_tk_sig` | 🐂 نصيب الشراء العدواني من حجم العقود خلال 7 أيام (−1..+1) |
| 16628 | `_pro_pc_sig` | 🎲 نسبة البيع إلى الشراء في العقود المفتوحة: مرتفعة جداً = تحوّط وخوف ⇒ قراءة عكسية |
| 16637 | `_pro_mv_sig` | 🔗 مناطق MVRV التاريخية |
| 16643 | `_pro_q` | موقع القيمة i بين آخر n قيمة قبلها ومعها (0..1) — None إن قلّ التاريخ عن m |
| 16649 | `_pro_top_sig` | 🐋 كبار المتداولين: ميلهم أعلى من 85% من آخر 3 أشهر ⇒ +1 · أقل من 15% ⇒ −1 (نتبعهم) |
| 16655 | `_pro_fund_sig` | 💸 التمويل: أعلى من 90% من آخر 3 أشهر ⇒ الشراء مزدحم (−1) · أقل من 10% ⇒ البيع مزدحم (+1) — قراءة عكس |
| 16661 | `_pro_basis_sig` | 📆 العلاوة الفصلية: أعلى من 90% من آخر 3 أشهر ⇒ حماس زائد (−1) · أقل من 10% ⇒ تشاؤم (+1) — قراءة عكسي |
| 16667 | `_pro_oi_sig` | 🏦 العقود المفتوحة [العقود · سعر اليوم]: زيادة 3 أيام أعلى من 80% من آخر 3 أشهر مع حركة سعر ≥ 1% ⇒ بج |
| 16679 | `_mkt_cbp_sig` | 🇺🇸 علاوة كوينبيس (%): أعلى من 85% من آخر 3 أشهر ⇒ +1 · أقل من 15% ⇒ −1 |
| 16685 | `_mkt_stb_sig` | 💵 العملات المستقرة: تغيّر 7 أيام أعلى من 80% من تغيّرات السنة ⇒ +1 · أقل من 20% ⇒ −1 |
| 16701 | `_sg_oi_px` | 🏦 العقود المفتوحة مع إغلاق العملة لليوم نفسه ⇒ (المفاتيح بعد إغلاق يومها, [[العقود, السعر]]) |
| 16715 | `_sg_mkt2` | 🇺🇸 العلاوة (%) = إغلاق كوينبيس ÷ إغلاق OKX لليوم نفسه − 1 · 💵 المعروض · 🗓️ مواعيد الأخبار عالية التأ |
| 16734 | `_sg_cal_ev` | 🗓️ عند إغلاق الشمعة t: هل يقع خبر أمريكي عالي التأثير داخل الشمعة التالية؟ ⇒ (M-cal, +1) — المواعيد  |
| 16745 | `_pro_grade` | 🎯 صدق إشارات يومية مقابل الصدفة على إغلاقات يومية {يوم: سعر} بعد H يوماً (`_fc_grade`) |
| 16771 | `_pro_closes` |  |
| 16775 | `_pro_volx` | 🌋 حجم الحركة بعد العلامة مقسوماً على الحركة المعتادة (×) — بلا اتجاه |
| 16791 | `_pro_bytes` | ملف خام (CSV أو dta) — requests أولاً ثم urllib · None إن فشل |
| 16808 | `_pro_text` |  |
| 16813 | `_pro_coin` | ⚖️🐂 قراءة العملة الآن (+ صدقها على ماضيها إن وُجدت إغلاقاتها) — للشارة والتفاصيل في 📊 |
| 16843 | `_pro_rows` | 🏦 صفوف «المحترفون» (BTC · ETH) للنافذة — من المحفوظ فقط |
| 16918 | `_cal_name` |  |
| 16925 | `_pro_cal` | 📅 تقويم الأسبوع (ForexFactory العام · JSON) — الأحداث الأمريكية عالية التأثير تُحفظ وتتراكم لقياس تق |
| 16954 | `_pro_page` | صفحات OKX للخلف (end = أقدم وقت في الصفحة السابقة) — None إن فشل الطلب الأول |
| 16972 | `_pro_rubik` | 🏦 سلسلة يومية لكل عملة من إحصاءات OKX للعقود (نحو 400 يوم أول مرة · ثم الجديد) — col: رقم العمود |
| 16999 | `_pro_oi` | 🏦 العقود المفتوحة لكل عملة (OKX العام · يومي · بعدد العملات لا بالدولار) — كل 12 ساعة |
| 17004 | `_pro_top` | 🐋 نسبة مراكز كبار المتداولين الطويلة إلى القصيرة لكل عملة (OKX العام · يومي) — كل 12 ساعة |
| 17009 | `_pro_fund` | 💸 التمويل لكل عملة: متوسط اليوم من الرسوم المحققة (OKX العام · آخر 3 أشهر فقط ثم يتراكم) — كل 8 ساعا |
| 17038 | `_pro_basis` | 📆 علاوة العقود الفصلية على المؤشر (سنوياً %) للبيتكوين والإيثيريوم — لقطة يومية من الآن (المنصة لا ت |
| 17070 | `_pro_cbp` | 🇺🇸 إغلاقات البيتكوين اليومية في كوينبيس (العامة · BTC-USD · سنوات للخلف أول مرة) — العلاوة تُحسب مقا |
| 17101 | `_pro_stb` | 💵 المعروض الكلي للعملات المستقرة بالدولار (DefiLlama العام · يومي) — كل 12 ساعة |
| 17123 | `_cal_row` | 📅 أقرب حدث أمريكي عالي التأثير + «يوم ساخن» + تقلب أيام الأحداث (من السجل الحي) |
| 17158 | `_dta_read` | 📦 قارئ ملفات Stata 118/119 (dta) بلا مكتبات — يرجع {اسم المتغير: [القيم]} للأرقام فقط (المفقود None) |
| 17201 | `_mdy` | MM/DD/YYYY ⇒ مفتاح اليوم |
| 17207 | `_pro_vix` | 😱 VIX من CBOE (CSV رسمي مجاني منذ 1990) — كل 6 ساعات |
| 17227 | `_pro_us10` | 📜 عائد السندات الأمريكية لعشر سنوات (وزارة الخزانة · CSV سنوي) — أول مرة السنوات الثلاث الأخيرة ثم ا |
| 17264 | `_dxy_of` | 💱 مؤشر الدولار بمعادلته الرسمية (ICE) من أسعار الصرف المرجعية: الدولار مقابل اليورو والين والإسترلين |
| 17273 | `_pro_dxy` | 💱 مؤشر الدولار من أسعار البنك المركزي الأوروبي (Frankfurter — مجاني بلا مفتاح) — كل 6 ساعات |
| 17293 | `_pro_epu` | 🏛️ مؤشر عدم اليقين في السياسة الاقتصادية الأمريكية اليومي (Baker · Bloom · Davis — من الصحف) — كل 12 |
| 17312 | `_pro_gpr` | 🌍 مؤشر المخاطر الجيوسياسية اليومي (Caldara · Iacoviello — من الصحف) · ملف Stata نقرؤه بلا مكتبات — ك |
| 17331 | `_pro_tone` | 📰 نبرة الأخبار العالمية عن الكريبتو وحجم تغطيتها (GDELT — مجاني · طلب كل 5 ثوانٍ كحد أقصى) — كل 6 سا |
| 17360 | `_mac_sig` | 🗞️ إشارة القراءة عند اليوم i من تاريخها هي فقط (−1..+1 · موجب = يشجع المخاطرة) + أرقام العرض |
| 17405 | `_mac_rows` | 🗞️ صفوف «الاقتصاد والأخبار» + 🧭 مزاج المخاطرة — من المحفوظ فقط |
| 17449 | `_pro_move` | 🌋 الحركة القادمة (بلا اتجاه): تقلب ضمني مرتفع · يوم أحداث ساخن · قفزة VIX · انتباه إعلامي مفاجئ — بج |
| 17468 | `pro_tick` | ⏱️ مع المؤشرات (كل 5 دقائق) — كل مصدر بوقته · قراءة عامة فقط |
| 17498 | `_pro_build` |  |
| 17508 | `pro_view` | من الذاكرة · أول مرة من الملف — لا تنتظر الجلب أبداً (النافذة ما تعلق) |
| 17518 | `_pro_rel` | 🎯 صدق كل قراءة على ماضيها (يعمل مع 🔮 كل نصف ساعة لأن الإغلاقات اليومية هناك) + قراءات العملات للشارا |
| 17569 | `pro_loop` | ⏱️ حلقة مستقلة (كل 5 دقائق) حتى لا تؤخر المؤشرات — تبدأ بعد المؤشرات بقليل · فقط والمؤشرات شغّالة |
| 17877 | `guide_audit` | 📖 كل مؤشر يظهر في النوافذ له شرح كامل في الدليل (يرجع الناقص) — مؤشر جديد بلا شرح ⇒ يظهر هنا |
| 17884 | `guide_view` | 📖 GET /api/guide — الأقسام والمداخل + آخر موثوقية محفوظة (إن وُجدت) لكل مؤشر |
| 17972 | `_bot_vx` | حجم يوم i: أعلى حجم بآخر 3 أيام (i-2..i) ÷ متوسط الـ20 يوماً قبلها — نفس ci/sig_check4.py |
| 18077 | `_fc_okx_rows` | 🕯️ شموع OKX العامة (الأحدث أول) ⇒ [[ts, o, h, l, c, v, مسكّرة؟]] |
| 18094 | `_fc_bin_rows` | 🛟 احتياط: Binance (للعملة اللي OKX ما رجّع شموعها) — الأقدم أول |
| 18114 | `_fc_cache` | شموع مسكّرة (الأقدم أول · محفوظة وتتحدث بالجديد بس — التاريخ كله أول مرة صفحة صفحة) + الشمعة الحالية |
| 18161 | `fc_candles` | 🕯️ شموع اليوم UTC (لحد ~5.5 سنين) |
| 18166 | `fc_candles4` | 🕯️ شموع 4 ساعات (لحد ~250 يوم) — لمدى اليوم |
| 18171 | `_fc_group` | شموع 3 أيام (من 1970 مثل OKX) أو أسبوع (يبدي الاثنين UTC) من اليومي ⇒ (المسكّرة, الحالية) |
| 18202 | `_fc_lcf` | 🧠 صفات Lorentzian لكل شمعة (كلها 0..1): RSI 14 · RSI 9 · CCI 20 · WaveTrend · ADX |
| 18231 | `_fc_lc` | 🧠 Lorentzian: أقرب 8 حالات بالماضي (كل 4 شموع · نتيجتها معروفة وقت t) ⇒ كم منها صعدت بعد H شمعة (−1. |
| 18256 | `_fc_nw` | 〰️ Nadaraya-Watson (Rational Quadratic) لكل شمعة — من الشموع اللي قبلها بس (ما يعيد الرسم) |
| 18265 | `_fc_sq` | ⚡ انضغاط التذبذب: Bollinger (20 · 2) داخل Keltner (20 · 1.5×ATR) ⇒ هدوء قبل حركة كبيرة |
| 18277 | `_fc_pack` | كل السلاسل لشموع مدى واحد (مرة وحدة): 📊 _i2_series + الاتجاه (من شموع الاتجاه المسكّرة وقتها) + Lore |
| 18299 | `_fc_read` | 📋 قراءة كل المؤشرات عند الشمعة t لمدى k ⇒ ({مفتاح: (إشارة −1..+1, سطر)}, المستويات) — نفس الدالة للح |
| 18340 | `_fc_vote` | 🗳️ كم مؤشر صاعد · نازل · محايد ⇒ الحكم |
| 18351 | `_fc_grade` | 🎯 صدق القراءة مقابل الصدفة (نفس خلطة صعود/نزول) · الفترات المستقلة من مدة فحصها هي (التمويل تاريخه 3 |
| 18369 | `_fc_bt` | 🎯 فحص الماضي (بلا نظر للمستقبل): كل شمعة مسكّرة ⇒ قراءة المؤشرات وقتها ⇒ صح لو السعر بعد H شمعة راح  |
| 18423 | `_fc_rq` | 📏 كمّيات حركات الماضي (بعد H شمعة) — كل حركة بتذبذب هسه (أثره يخف للمدى البعيد) ⇒ 10 · 25 · 50 · 75  |
| 18443 | `_fc_rcal` | 📏 عرض النطاق يتعيّر على النص الأول من ماضي العملة (يضيق أو يتوسع لحد ما يصدق 80%) وينقاس على النص ال |
| 18470 | `_fc_levels` | 🧱 الدعم والمقاومة: منطقة القيمة (Volume Profile) · VWAP من آخر قاع/قمة · آخر قاع/قمة · خط Supertrend |
| 18484 | `_fc_fng` | 😨 تاريخ الخوف والطمع (alternative.me — مجاني بلا مفتاح) — مرة كل 12 ساعة |
| 18504 | `_fc_fund` | 💸 تاريخ التمويل لعقد العملة الدائم (OKX العام — آخر 3 أشهر بس) — مرة كل 8 ساعات |
| 18535 | `_fc_track` | 📒 سجل حي: قراءة كل مدى تنحفظ مرة باليوم ⇒ لما يجي وقتها تنحكم بسعر ذاك اليوم (صح/غلط · داخل النطاق؟) |
| 18567 | `fc_coin` | 🔮 عملة وحدة: الشموع ⇒ لكل مدى: المؤشرات (نفس 📊 + الإضافات) + صدقها + النطاق + الدعم والمقاومة |
| 18638 | `fc_fetch` | ⏱️ كل العملات المختارة (⚙️ «📈 شريط الأسعار») — عملة عملة بفاصل (حد OKX العام · والمعالج ما يثقل) · ا |
| 18673 | `_fc_run` |  |
| 18683 | `fc_view` |  |
| 18691 | `fc_api` | 🔮 GET /api/forecast — لو لسه ما انحسب ⇒ يبدي بالخلفية والنافذة ترجع تسأل بعد ثواني |
| 18708 | `fc_loop` | ⏱️ التوقعات كل نص ساعة · يبدي بعد المؤشرات بشوية حتى ما يزاحمها · بس لما المؤشرات شغّالة |
| 19958 | `_an_lv_cfg` | 🔔 v3.36.76: مستوى كل نوع — المحفوظ (an_lv) · وإلا القديم (an_types: مطفي ⇒ ⛔) · وإلا الافتراضي |
| 20447 | `_an_ema` |  |
| 20455 | `_an_sd` |  |
| 20462 | `_an_lr` |  |
| 20466 | `_an_trend_seq` | حالة الاتجاه لكل يوم: صاعد = فوق متوسط 200 ومتوسط 50 فوقه وصاعد · نازل = العكس · غير ذلك عرضي — وتثب |
| 20488 | `_an_since` |  |
| 20498 | `_an_volstate` | 🎢 تذبذب آخر 30 يوماً مقارنةً بأيام السنة: أين يقع (0…100) ⇒ هادئ · عادي · هائج |
| 20509 | `_an_levels` | 🧱 أقرب دعم ومقاومة (قيعان وقمم واضحة خلال الشهر — كل واحدة أدنى/أعلى من يومين قبلها وبعدها) + منطقة  |
| 20546 | `_an_rsi` |  |
| 20558 | `_an_coin` | 🪙 العملة الآن: [(الأيقونة · السطر · الحالة)] + الأرقام |
| 20640 | `an_present` | 🔎 الآن في السوق كله ولكل عملة — من الشموع المحفوظة وقراءات اللوحة (لا شبكة) |
| 20749 | `_an_range` | لكل مدة: التذبذب (آخر 48 شمعة من إطارها) × √المدة ⇒ بين كم وكم بثقة 80% — {مفتاح: {lo, hi, w%}} |
| 20767 | `_an_newdata` | 📈 v3.36.77: أسطر «الآن» الجديدة للسوق — 🇺🇸 علاوة كوينبيس · 💵 العملات المستقرة · 🏦 عقود البيتكوين · 📆 |
| 20803 | `_cal_facts` | 🗓️ قبل نحو نصف ساعة من خبر أمريكي عالي التأثير ⇒ إشعار واحد لكل خبر |
| 20831 | `an_scan` | 🔎 + 🔮 في عامل الفحص (بلا شبكة): الآن لكل عملة وللسوق + المدى المتوقع لكل مدة |
| 20841 | `_an_load` |  |
| 20851 | `_an_grade` | ✅ كل مدى سُجّل يُحكم عند نهاية مدته (إغلاق شمعة الساعة التي تنتهي فيها): السعر داخله ⇒ صدق · خارجه ⇒ |
| 20875 | `_an_issue` | 📝 يُسجَّل المدى عند إغلاق شمعة إطاره فقط (4 ساعات ⇐ شمعة 4 ساعات · غداً ⇐ اليومية · الأسبوع ⇐ يومية  |
| 20893 | `_an_mv` | تغيّر السعر % خلال آخر n ساعات (شموع الساعة المحفوظة) |
| 20902 | `_an_mine_mv` |  |
| 20908 | `_an_facts` | 📨 ما تغيّر بين لقطتين ⇒ [(مفتاح التكرار, {sym · ty · lv · urg · ln (سطر البطاقة) · t (للسجل) · b})]  |
| 20987 | `an_feed` | 📈 بعد كل فحص: يحفظ «الآن» والمدى والميل · يحكم المدى القديم · ويعيد ما تغيّر (مرة لكل حدث) — التسليم |
| 21025 | `an_view` | 📈 GET /api/market — الآن والمدى لكل عملة من عملاتك وللسوق + صدق المدى الحي |
| 21101 | `_gp_codes` | كل رمز معروف (الأنظمة الـ36 + القراءات) ⇒ أسرته — مؤشر جديد يُضاف إلى _SG_NM أو _SG_XNM يظهر هنا وحد |
| 21112 | `gp_members` | أعضاء المجموعة (المؤشرات): كل رمز من أسرها + المضاف بالاسم − المستبعد · قراءات السوق كله خارج مجاميع |
| 21121 | `_gp_fires` | كل شمعة ⇒ {الرمز: الجهة} (الجهتان معاً على الشمعة نفسها ⇒ لا شيء · أحداث الجهة الواحدة بجهتها) |
| 21133 | `_gp_keys` | ما انطلق في المجموعة على الشمعة i ⇒ {العضو: الجهة}: المؤشرات + التوليفات (اثنان بالجهة نفسها · الثان |
| 21157 | `_gp_med` | وسيط حركة آخر w شمعة (\|عائد\|) حتى كل شمعة |
| 21167 | `_gp_outs` | نتيجة كل شمعة لشغل المجموعة بعد h شمعة (للحكم وللعادي): +1 · −1 · 0 (لمس الهدف والوقف معاً) · None ( |
| 21207 | `_gp_pb` | العادي لعضو: لو أُطلق التنبؤ عشوائياً بالجهات نفسها (نصيب الصعود q) على شموع نصيب «+1» فيها u ونصيب  |
| 21215 | `_gp_states` | 🤝 حال السوق لكل شمعة من الإطار ⇒ {المساعد: {وقت الشمعة: الجهة}} — مساعدون للمجاميع (لا يرسلون وحدهم) |
| 21260 | `_gp_svol` | 🤝 S-vol للعملة نفسها: حجم الشمعة ≥ ضعف وسيط آخر 20 شمعة ⇒ بجهة الشمعة |
| 21273 | `gp_walk` | 🧩 F = {العملة: (الشموع, الإشارات)} لإطار واحد (العملات: كل العملات · السوق: البيتكوين وحده ومعه قراء |
| 21412 | `_gp_path` | مسار التنبؤ بجهته بعد الشمعة i حتى h شمعة: [الحركة عند الإغلاق · أسوأ عكس قبلها · أحسن حركة] (نسبة · |
| 21423 | `gp_pathst` | متوسطات مسار ما كان سيصل: [العدد · متوسط الحركة · متوسط أسوأ عكس · متوسط أحسن حركة · نصيب العكس الأس |
| 21433 | `gp_score` | سجل ما كان سيصل: [صدق · المحكوم · مجموع العادي] (الحركة الصغيرة والتي لم تُغلق بعد لا تُحسب) |
| 21445 | `gp_pack` | 🧩 للوحة: لكل مجموعة — سجلها (ما كان سيصل: كله · آخر ربع · لكل عملة من عملاتك) مع العادي · الأعضاء (ك |
| 21475 | `_gp_surge` | 🚀 الصعود المفاجئ للسوق كله: ≥ 30% من العملات (10 فأكثر) صعدت ≥ 2.5× حركتها المعتادة في الشمعة نفسها  |
| 21484 | `_gp_wide` | 🌐 قراءات السوق كله لكل إطار ⇒ تُضاف لكل عملة: 🌊 الانهيار و🚀 الصعود المفاجئ (10 عملات فأكثر) · 📊 عدد  |
| 21530 | `gp_build` | 🏗️ (العامل · بلا شبكة · مرة باليوم بعد إغلاق اليوم) كل عملة بكل إطار على تاريخها (GP_HIST) بالكود نف |
| 21563 | `gp_now` | 🔔 الفحص الحي (كل شمعة مغلقة): على آخر شمعة لكل عملة وإطار ⇒ ما انطلق من أبطال كل مجموعة (المحفوظين ف |
| 21605 | `gp_load` | آخر بناء من الملف (بالذاكرة حتى يتغير الملف) |
| 21617 | `_gp_need` | يحتاج بناءً الآن؟ لا بناء · أقدم من 30 ساعة · عملة من عملاتك (لها شموع) ليس لها سجل — ولا يُعاد قبل  |
| 21625 | `gp_name` | اسم العضو بكلام واضح: المؤشر باسمه المحايد (GP_NM) · التوليفة «أ + ب» |
| 21635 | `_gp_grp` |  |
| 21639 | `_gp_best` | أصدق الأبطال المنطلقين ⇒ صف العضو [المفتاح · صدق · أخطأ · أيام · الحالة · العادي] |
| 21645 | `gp_proven` | 📲 للمجموعة على هذا الإطار؟ سجلها نفسه (ما كان سيصل) ≥ العادي + GP_SAY على 30 مرة فأكثر · 🎯 v3.36.78: |
| 21654 | `gp_hz` | المدة بكلام واضح: الإطار × عدد الشموع ⇒ «خلال الساعة القادمة» · «خلال الساعات الأربع القادمة» · «خلا |
| 21662 | `_gp_pxln` | سطر المسار: متوسط الحركة بعد المدة · أسوأ عكس قبلها (على 30 تنبؤاً فأكثر) |
| 21667 | `_gp_facts` | 📨 ما انطلق الآن من أبطال كل مجموعة ⇒ [(مفتاح التكرار, {sym · ty · lv · urg · ln · t · b · dup})] — 🪙 |
| 21706 | `gp_recs` | ⚙️ سجل كل مجموعة بكل إطار (ما كان سيصل): {g_المجموعة: {الإطار: [صدق · المحكوم · مجموع العادي]}} |
| 21716 | `gp_coin_now` | 🔮 ما تتوقعه مجاميع العملة الآن: {العملة: [[الإطار · المجموعة · الجهة · اسم العضو · صدق · المحكوم · ا |
| 21734 | `gp_view` | 🧩 GET /api/groups — المجاميع كما بُنيت آخر مرة (من الملف · لا ينتظر الحساب) + ما انطلق الآن + مستوى  |
| 21815 | `pxa_cfg` |  |
| 21862 | `pxa_tick` | 🔔 جولة إشعارات الأسعار (بعد كل تحديث للأسعار · العيّنة كل دقيقة) — ترجع الإشعارات اللي طلعت |
| 21955 | `_pxa_send` | 📨 رسالة وحدة للجولة: إشعار واحد ⇒ عنوانه هو الإشعار · أكثر ⇒ «🔔 إشعارات الأسعار (N)» وكل عملة بسطر |
| 21977 | `pxa_set` |  |
| 21992 | `pxa_test` | 🧪 إشعار تجربة بنفس الطريق (حتى تشوف شكله بتيليغرام والموبايل) |
| 22006 | `pxa_view` |  |
| 22024 | `_ina_sq` | ⚡ الانضغاط على شموع الساعة المسكّرة: شغّال هسه + من كم شمعة · أو خرج منه هسه (بعد ≥ 6 شموع) وباتجاه  |
| 22053 | `_ri_orphans` | 🧹 أوامر مكبّرة **يتيمة** (بلا بند تفكيك) وإعادة الاستثمار مطفية — من نسخة قديمة مسحت البنود |
| 22089 | `_gd_hist_recent` | سطور سجل البوت خلال آخر `hours` ساعة (الأحدث أولاً). |
| 22103 | `_gd_trade_scan` | 📡 **مراقبة التداول** لكل بوت شبكة — كل جولة رقابة، من نفس بيانات المنصة (بلا طلبات زايدة): |
| 22188 | `_gd_rec_scan` | 🔁 v3.25.2: فحص **كل بوت دوري** بكل جولة رقابة — قراءة فقط (ولا أمر ينحط ولا ينلغى ولا ملف بوت ينكتب) |
| 22322 | `_gd_cover_scan` | 🤝 v3.25.5: تغطية العملة المشتركة — لكل محفظة × عملة: اللي تحتاجه البوتات **حر** بالمحفظة (أوامر الدو |
| 22382 | `_gd_ri_scan` | 🔄 يتابع كل عملة ودولار بعد إطفاء إعادة الاستثمار لحد ما يوصل مكانه: |
| 22444 | `_gd_acc_scan` | 🪙 يراقب المُراكِم: جولته اليومية · توزيع ربح كل يوم · الأمر المعلّق · الفلوس الواقفة. |
| 22559 | `ticker_loop` | ⏱️ يحدّث الأسعار كل 10 ثواني — ويوقف كلياً لو الشريط مطفي (🔔 v3.26.6: إلا لو إشعارات الأسعار شغّالة  |
| 22573 | `ri_archive_map` | 💠 مبلغ إعادة الاستثمار لكل يوم بين تاريخين — الأرشيف أولاً ثم السجل الحي. |
| 22592 | `_today_parts` | 📅 ربح اليوم مفصّلاً — 🔗 v3.26.4: من نفس محرّك بطاقة 🔄 (كل الأنواع · كان من سجل صفقات الجرد بس). |
| 22598 | `ri_daily_map` | 💠 نمو إعادة الاستثمار لكل يوم — أرشيف + سجل حي. |
| 22603 | `ri_period` | 💠 نمو إعادة الاستثمار خلال فترة التقرير — من سجل الصفقات. |
| 22619 | `_ri_at` | أقرب لقطة عند اليوم أو قبله — يتحمّل أيام مفقودة (انقطاع/إطفاء). |
| 22639 | `_snap_yday` | يخزّن سعر كل رمز مرة يومياً — مرجع لحساب أثر حركة السعر |
| 22650 | `backup_states` | 🗄️ نسخة يومية من ملفات الحالة والإعدادات — رجوع آمن دائماً |
| 22680 | `_rej_why` | 🚨 v3.36.60: سبب الرفض بالعربي من رمز OKX أو رسالتها الإنجليزية ⇒ (السبب، الرمز) أو ("", "") |
| 22690 | `_rej_short` | 🚨 v3.36.60: «⚠️ [رفض أمر شراء] … (المستوى -13 · الجزء 1) — الرصيد لا يكفي (51008)» بدل الإنجليزي الم |
| 22698 | `_rej_cash` | 🚨 v3.36.60: أمر شراء رُفض لأن الدولار نفد — له إشعاراته الخاصة (⏳ المؤقت · 💵 توفر دولار · 🛡️ نفد الد |
| 22704 | `health_alert_tick` | 🚨 تنبيه تليجرام عند فشل أوامر متكرر (مرة كل ساعة لكل بوت) · v3.36.60: الرفض الحديث فقط · نفاد الدولا |
| 22724 | `_hb_write` |  |
| 22728 | `boot_notice` | 🔔 عند إقلاع اللوحة: يقارن آخر نبضة بالوقت الآن — فيكشف انقطاعاً حصل |
| 22736 | `_boot_notice_inner` |  |
| 22753 | `_graceful_bye` | 🔌 عند إطفاء السيرفر/اللوحة: تنبيه قبل الخروج |
| 22767 | `heartbeat_loop` |  |
| 22772 | `health_loop` |  |
| 22780 | `reports_loop` |  |
| 22811 | `_new_bot_folder` | 🆔 v3.36.20 (طلب المالك 7-11): مجلد بوت جديد = البادئة + كود عشوائي من 6 حروف — المجلد هو هوية البوت  |
| 22829 | `find_script` |  |
| 22838 | `wallet_keys` |  |
| 22844 | `compute_dca_table` |  |
| 22850 | `_dca_table_classic` | 📋 v3.22.1 (ح٥): جدول خطة DCA قبل النشر — **صافي بعد العمولة** بنفس حساب المحرك: |
| 22875 | `_target` |  |
| 22990 | `compute_grid_range_table` | يحسب جدول أوامر جرد النطاق قبل التشغيل: كل المستويات بين الحدّين، |
| 23076 | `deploy_dca` | ينشئ بوت DCA بإعدادات نمط 3Commas · ⚡ v3.36.57: DCA+ = صفوف المالك (plus_rows) |
| 23142 | `deploy_rec` | 🔁 v3.25.0: ينشئ بوت دوري (شراء/بيع متكرر). الإعدادات تثبت من الإنشاء — من الكرت: إيقاف الأمر الدوري  |
| 23238 | `_step_round` |  |
| 23246 | `_step_layout` | نسخة حرفية من step_layout بالمحرك (main_step.py) — [{"j","k","bp","sp","q","sq","side"(+"skip")}] |
| 23278 | `_step_args` | قراءة نموذج النشر (نسب مئوية ⇒ كسور) · (args, None) أو (None, سبب الرفض) |
| 23308 | `_step_taken` | 🪜 v3.36.18 (المالك 6-11: «واحد لكل عملة»): مجلد شبكي متدرج موجود على هالعملة (أي محفظة) · None = لا |
| 23319 | `step_plan` | 📋 جدول ما قبل النشر (حساب فقط · بلا مفاتيح ولا كتابة) — كل مستوى: قاعدته · بيعاته وربح كل بيعة صافيا |
| 23668 | `deploy_step` | 🪜 نشر الشبكي المتدرج: نفس الجدول (يرفض بنفس الأسباب) · سعر البداية يُثبَّت بالإعداد (الجدول = المحرك |
| 23746 | `step_audit` | 🪜 تدقيق الشبكي المتدرج (بدل سلّم الشبكة): كل خانة لها أمر واحد على الأكثر · أوامر البوت لا تتلاقى (ش |
| 23769 | `_step_keep_levels` | 🪜 v3.36.20: المستويات اللي تنعرض كاملة بالبطاقة لمن الخانات كثيرة — أي جزء عنده أمر (منشور · بالطريق |
| 23787 | `_step_near` | 🪜 v3.36.20: قائمة الشبكة العامة (ذاكرة بيع/شراء) لبوت متدرج كبير — الأقرب `n` بس (أدنى بيع · أعلى شر |
| 23794 | `_step_sl_far` | 🪜 v3.36.20: المستويات اللي ما انعرضت كاملة (خانات كثيرة) — [المستوى, سعر الشراء, شراء ينتظر بالذاكرة |
| 23836 | `_step_merge_lv` | البطاقة: شراءات المستوى الواحد (نفس السعر) تظهر سطراً واحداً — الكمية مجموعة · n = عدد أوامرها المنف |
| 23849 | `deploy` |  |
| 23951 | `edit_bot` |  |
| 23981 | `rebuild` |  |
| 23993 | `_gone_archive` | 🗃️ v3.22.2: لحظة الحذف — أرقام البوت الكلية تنحفظ (المحرر · 💠 داخل الأوامر · 💠 للمُراكِم · ربح العمل |
| 24035 | `_arch_record` | 🗄️ لحظة الحذف (قبل نقل المجلد): تاريخ التشغيل الثابت · ربح التداول بكل أيامه (عادي + 💠) · المحرر · 💠 |
| 24061 | `step_ladder_view` | 🪜 v3.36.20: السلّم الكامل لبوت متدرج عند الطلب — كل الخانات (بلا اختصار) + كل صفوف إعادة الاستثمار · |
| 24076 | `archive_view` | 🗄️ الأرشيف (للعرض): كل مجلد بـ_archive = بوت محذوف — إعداداته (بلا مفاتيح) · تشغيله · حذفه · مدته ·  |
| 24275 | `delete_bot` |  |
| 24284 | `_delete_bot_do` |  |
| 24317 | `shutdown_all` |  |
| 24336 | `_books_since` | 📒 v3.22.6: أول يوم بالدفاتر بعد «بداية جديدة للحسابات» ("" = من البداية). |
| 24351 | `_books_locked` |  |
| 24367 | `books_fresh_start` | 📒 v3.22.6: «بداية جديدة للحسابات» — كأنها لوحة جديدة **من اليوم**: كل الدفاتر (المحرر · التداول · ال |
| 24418 | `reset_ledger_only` | يصفّر سجل الأرباح (الرسم والتقارير) بلا لمس أرباح البوتات — لتنظيف أرقام وهمية قديمة |
| 24436 | `reset_ledger` |  |
| 24451 | `_ri_request_write` | 📨 طلب للبوت بملف — **ما يكتب فوق طلب سابق ما انطبق بعد** (كان الأول يضيع بصمت لو ضغطت مرتين بسرعة). |
| 24467 | `control` | 🧪 v3.36.59: أزرار بطاقة الديمو تعمل مثل الحقيقي — بلا إشعار |
| 24477 | `_control_do` |  |
| 24851 | `settings_payload` |  |
| 24870 | `settings_save` |  |
| 24877 | `wallet_op` |  |
| 25001 | `_http_json` | طلب موحّد: requests أولاً (مثل بوتاتك) ثم urllib احتياطاً. |
| 25033 | `_okx_pub` | يجرّب مضيفات OKX بالتناوب ويتذكّر الناجح — يحصّن ضد حجب مضيف واحد |
| 25045 | `_okx_ts` |  |
| 25058 | `_okx_post` | إرسال أمر موقّع — requests أولاً. |
| 25078 | `_okx_hosts_ordered` | 🔑 v3.22.7: مضيفات الطلبات الموقّعة — العالمية بس، آخر واحد رد صح أولاً. |
| 25086 | `_okx_get` | استعلام موقّع — requests أولاً (مثل بوتاتك) وعبر عدة مضيفات |
| 25105 | `_okx_get_on` | 🔑 v3.22.7: استعلام موقّع على مضيف محدّد (لفحص المفتاح مضيف مضيف) |
| 25114 | `key_test` | 🔑 v3.22.7: فحص مفتاح OKX على المضيفين العالميين — قراءة بس، ولا أمر: |
| 25176 | `okx_code` |  |
| 25183 | `okx_errmsg` | 🔑 v3.22.7: نص رفض OKX — ولو الرفض من المفتاح: اسم المحفظة/البوت + شنو تسوي. |
| 25199 | `_scope_err` |  |
| 25212 | `ex_open_counts` | 📋 v3.26.0: «الأوامر المنشورة على المنصة» — كل أمر مرة وحدة. |
| 25414 | `earn_cfg` |  |
| 25452 | `_eb_tick` | 🏦 ربح Earn الحقيقي يوماً بيوم: فرق «الربح المتجمّع» الذي تعيده OKX بين قراءة وأخرى (لكل محفظة · قسم  |
| 25505 | `_eb_day_close` | 🏦 نهاية اليوم: أول قراءة بعد منتصف الليل ⇒ إشعار واحد بربح Earn أمس (والشهر) · لا إشعار كل ساعة |
| 25555 | `_earn_rates_round` | 🏦 العائد السنوي الحقيقي لإقراض Earn المرن — رابط OKX العام (lending-rate-history · آخر ساعة · بلا مف |
| 25588 | `_earn_apr_check` | 🏦 عائد مرتفع: عملة تملكها وعائد إقراضها الحقيقي ≥ حدك ⇒ إشعار مرة في اليوم لكل عملة |
| 25618 | `earn_view` | 🏦 كرت Earn: كل عملات Earn من كل المحافظ في كرت واحد + ربح اليوم وأمس والشهر + الفتات (قراءة فقط) |
| 25703 | `park_cfg` |  |
| 25756 | `_pk_uid_round` | 🔑 رقم الحساب لكل مفتاح (مرة · قراءة فقط) — بوتات على مفتاح آخر لنفس الحساب تُحسب حاجتها |
| 25789 | `_pk_same` | نفس الحساب؟ نفس المفتاح أو نفس رقم الحساب · رقم مجهول لأحدهما ⇒ نعم (احتياط: حاجته تُحسب) |
| 25817 | `_pk_future` | 🅿️ ما سيصرفه البوت من رصيده الحر إذا تحرك السعر ضده 15% — {عملة: كمية} · تقدير يميل للزيادة · الأوام |
| 25908 | `_pk_needs` | 🅿️ حاجة البوتات في هذه المحفظة لكل عملة = ما تمسكه حراً (مطالباتها) + مشترياتها/مبيعاتها خلال تحرك 1 |
| 25985 | `park_bill_ours` | 🛡️ الرقابة تسأل: حركة الحساب هذه (تحويل) من الركن التلقائي؟ ⇒ تُعلَّم مستعملة |
| 26008 | `_park_cover` | 💵 مراقبة الدولار ترى نقصاً: الركن يعمل والدولار في Earn ⇒ يُسحب الآن (بدل وقف الشراء) · True = يغطي  |
| 26072 | `_pk_free` | (الحر، الكلي) لعملة بحساب التداول — الحر = الكلي − المحجوز بأوامر (OKX «0» كان يُقرأ كل الرصيد) |
| 26083 | `_pk_young` | 🆕 بوت بدأ للتو على هذه المحفظة (لا حالة بعد · أو أقل من نصف ساعة) ⇒ لا ركن الآن (يأخذ ما يحتاجه للبد |
| 26102 | `_pk_pulled` | ما سُحب لهذه العملة في آخر 6 ساعات (السوق ينزل ⇒ السحب الجاي يأخذ مثله — سحبات أقل) |
| 26180 | `_pk_step` | خطوة واحدة (أو اثنتان متتاليتان) من حركة محفوظة · الرد الضائع يُحسم من المنصة قبل أي إرسال ثانٍ · |
| 26191 | `_pk_step0` |  |
| 26328 | `_pk_advance` | انتهت خطوة بنجاح ⇒ التالية أو الإغلاق مع الإشعار |
| 26345 | `_pk_wallet` | 🅿️ قرار محفظة واحدة من الأرقام المقروءة أصلاً ⇒ حركة واحدة على الأكثر |
| 26446 | `park_tick` | 🅿️ جولة: الحركات المعلّقة أولاً (تكمل حتى لو انطفأ الركن) ⇒ ثم قرار كل محفظة |
| 26473 | `park_loop` |  |
| 26486 | `park_view` | 🅿️ للعرض: الإعدادات · كل عملة (حاجة البوتات · الحر · في Earn · المجموع · الحالة) · الحركات المعلّقة  |
| 26523 | `park_do` | 🅿️ الإعدادات · ▶️ استئناف عملة · ⏸️ إيقاف ركن عملة · ↩️ أرجع الكل الآن |
| 26587 | `earn_do` | 🏦 إعدادات كرت Earn · «🧹 صفّر الفتات» (بعد أن تبيعها بنفسك) — لا يرسل أي أمر |
| 26626 | `balances_once` |  |
| 26717 | `_px_ref` | 📉 v3.21.7: سعر المرجع لليوم لكل عملة = أول سعر شافته اللوحة اليوم (منتصف الليل بتوقيت السيرفر · أو أ |
| 26742 | `_px_ref_save` |  |
| 26754 | `_fx_coin` | 📉 v3.21.7: أثر السعر لعملة = الكمية الكلية × (السعر الحالي − سعر أول اليوم). المستقرة والصفرية بلا أ |
| 26769 | `_bot_fx` | 📉 v3.21.7: حسابات البوتات اللي مفاتيحها مو مضافة كمحفظة — عملة كل حساب تنحسب مرة وحدة (بوتين بنفس ال |
| 26799 | `balances_loop` |  |
| 26809 | `price_loop` |  |
| 26872 | `_demo_quiet` | 🧪 v3.36.59 (المالك 16-11: «ما اريد اشعارات لانه حساب ديمو»): داخل هذا السياق لا يخرج أي إشعار يخص بو |
| 26889 | `_tg_b` | 🧪 v3.36.59: إشعار يخص بوتاً — بوت الديمو بلا إشعار |
| 26896 | `tg_send` |  |
| 26946 | `tg_photo` | 🖼️ v3.23.3: صورة لتيليغرام (بطاقة الأرباح — بس لما تطلبها، فتنرسل حتى لو الإشعارات مكتومة). يرجع (نج |
| 26997 | `_appf_load` | (تحت القفل) الإشعارات المحفوظة — حتى التطبيق ياخذ اللي فاته بعد انقطاع أو إعادة تشغيل اللوحة. |
| 27005 | `_appd_load` |  |
| 27012 | `_appd_save` |  |
| 27018 | `app_devices` |  |
| 27024 | `_app_go` | وين يفتح الإشعار لما تضغطه: كرت البوت · المُراكِم · الرقابة · التقارير · اللوحة. |
| 27040 | `_app_short` | إشعار تيليغرام ⇒ نسخة مختصرة للموبايل: عنوان + سطر · نوعه (صفقة/تنبيه/معلومة) · ربحه بالدولار (للتجم |
| 27065 | `app_feed_push` | 📨 كل إشعار تيليغرام (بعد زر الكتم) ينضاف هنا مختصراً — بس لو في جهاز مربوط · نفس النص خلال 3 ساعات م |
| 27100 | `_wd_n` | 📱 v3.36.13: رقم الويدجت — بإشارته (اختياري) · خانتين فوق 10 وإلا أربع · وحدته ($ ملزوقة · العملة بمس |
| 27111 | `app_widget_view` | 📱 v3.36.13: ويدجت الشاشة الرئيسية (تطبيق 1.9) — للعرض فقط: ربح اليوم · هذا الشهر · الإجمالي · وكل بو |
| 27381 | `app_feed_wait` | ⏳ سحب طويل: الطلب ينتظر لحد ما يجي إشعار جديد (أو تخلص المهلة) — إشعار فوري بلا ما التطبيق يسأل كل ث |
| 27393 | `app_pair` | 🔗 ربط جهاز (من داخل اللوحة وإنت داخل): مفتاح عشوائي يرجع للتطبيق مرة وحدة · هنا ينحفظ مُجزّأ (sha256 |
| 27412 | `app_dev_auth` | مفتاح الجهاز ⇒ الجهاز (أو None). يفتح الإشعارات وتنزيل التطبيق فقط. |
| 27431 | `app_bio_set` | 🔐 v3.27.0: البصمة تفتح اللوحة بهالموبايل بدل كلمة السر — يتفعّل بس وإنت داخل بكلمة السر (كلمة السر ت |
| 27455 | `app_bio_reset_all` | 🔐 كلمة السر تغيّرت أو انشالت ⇒ كل موبايل يرجع يربط بصمته من جديد (أول ما تدخل بكلمة السر الجديدة) |
| 27469 | `app_bio_check` | 🔐 مفتاح الجهاز + مفتاح البصمة ⇒ الجهاز (أو None) |
| 27478 | `app_unpair` |  |
| 27494 | `app_apk` | التطبيق المدمج بهذي النسخة من اللوحة (APK موقّع) + معلوماته — للتنزيل والتحديث الذاتي. |
| 27517 | `_fate_text` | سطر سجل ⇒ (رسالة مصير أمر معلّق، دولارها) أو (None، 0). العملة تطلع برسالة التسليم (وين راحت وبأي مع |
| 27557 | `_fate_kind` |  |
| 27565 | `_fate_line` |  |
| 27573 | `_fate_flush` |  |
| 27584 | `_fate_batch` | 📨 سطور البوت الجديدة ⇒ رسائل: **رسالة وحدة لكل طلب حقن/سحب** (تطلع عند سطر الخلاصة، يعني بعد ما كل د |
| 27633 | `_release_msg` | 🔄 رسالة **وحدة** للإيقاف: من الجهتين — كم دولار وكم عملة انسحب (منشور بالمنصة ✅ مؤكد / ذاكرة / دفتر) |
| 27662 | `_tg_fate_events` | 📨 بعد إيقاف إعادة الاستثمار: كل أمر معلّق يجي مصيره (للذاكرة أو تنفيذ) ⇒ رسالة تگول شنو صار. |
| 27707 | `_px_s` | سعر للعرض بأرقامه المعنوية — العملة الرخيصة ما تصير 0.0000 والغالية ما تطلع بخانات زايدة. |
| 27721 | `_accx_ok` | نفس قيود المحرك وقت الاستئناف: شراء تحت «أدنى سعر» ما ينشرى (v3.21.1) · النطاق: ما يطلع برّا الحدّين |
| 27735 | `_accx_src` | 📦 مخزن الإيقاف {مفتاح: {target_price, locked_qty}} — ♾️ ➕ 🎚️ من accum_* · 🪜 v3.36.45 من خاناته: كل خ |
| 27773 | `_accx_levels` | الدرجات اللي **قطعها السعر** وهي بمخزن الإيقاف = اللي تتنفّذ بأمر واحد لو تستأنف هسه |
| 27787 | `_accx_afford` | 💵 v3.21.8 (ب٢٤): كم درجة من المقطوعة يغطيها دولارك الحر هسه — نفس حساب المحرك بالضبط (من الحافة · سع |
| 27805 | `_accx_snap` | 📦 v3.21.2: عدّاد الإيقاف للكرت والنافذة — **اللي قطعها السعر بس** (يبدي من صفر لحظة الإيقاف ويزيد كل |
| 27825 | `_accx_msg` | (رسالة تيليگرام، سطر مركز الإشعارات): كم أمر · معدل سعر الدرجات · الكمية والمبلغ · تقدير الاستئناف ا |
| 27869 | `_accx_state` |  |
| 27877 | `_accx_save` | يحفظ بس لو تغيّر — والبوتات المحذوفة (مجلدها راح) تنشال من الملف. |
| 27889 | `_accx_tick` | 📦 v3.21.1: إشعار **مرة وحدة** لكل درجة يعبرها السعر وإنت موقف — شراء تحت الأرضية / بيع فوق السقف: |
| 27937 | `_dash_event` |  |
| 27944 | `notifier_loop` |  |
| 28124 | `ledger_loop` |  |
| 28152 | `_pw_hash` |  |
| 28157 | `_pw_verify` |  |
| 28164 | `auth_cfg` |  |
| 28168 | `auth_enabled` |  |
| 28171 | `_new_session` |  |
| 28180 | `_session_ok` |  |
| 28199 | `_brand_shadow` | 🌗 الخيال الطويل: n نسخة صلبة تنزل يمين-تحت (اتحادها بلا تراكم ⇒ بلا خطوط) وقناع يبهّته كل ما يبعد عن |
| 28212 | `brand_word_svg` | ✍️ «THE HOLY DASHBOARD» بالحروف الرفيعة + خيالها. full ⇒ مساحة الخيال داخل الصورة (للانميشن) · غيرها |
| 28235 | `brand_mark_svg` | 🕯️ الشعار: كل خط عنده اسمه (l1 l2 ساقين · b1 b2 جسمين · br الصاعد) حتى ينرسم/يتحرك بالتحميل. |
| 28246 | `brand_tile_svg` | 🔲 الشعار الرسمي: لوح فاتح محفور + الشعار بخيال طويل (نفس أيقونة أندرويد وويندوز) — خطوطه تنرسم بالان |
| 28263 | `brand_favicon_svg` | ⭐ أيقونة المتصفح (والنافذة بالبرنامج): الشعار على لوحه، مرسوم على شبكة البكسل حتى يبين واضح بالحجم ا |
| 28273 | `brand_ico` | ⭐ favicon.ico + أيقونة برنامج ويندوز (16…256 — الصغيرة مرسومة على البكسل). |
| 28287 | `brand_fill` | يبدّل علامات الهوية بالصفحة (مرة وحدة لكل نسخة — بـ`_page_cache`). |
| 28305 | `win_exe` |  |
| 28319 | `win_url_ok` | عنوان اللوحة اللي ينكتب بالبرنامج: http/https بس · بلا فراغات ولا رموز تحكم · ≤540 بايت. |
| 28327 | `win_exe_for` | نسخة البرنامج وبيها عنوان لوحتك + مفتاح الإشعارات (`عنوان \0 مفتاح \0` بالفتحة — باقي البرنامج نفسه با |
| 28342 | `win_pair` | 💻 v3.26.1: كل تنزيل للبرنامج من ⚙️ = حاسوب مربوط بالإشعارات (المفتاح ينكتب بالبرنامج · هنا sha256 بس |
| 28434 | `_login_page` | 🔒 صفحة الدخول بالشعار (تنبني مرة وحدة). |
| 28442 | `_page_cache` | 🗜️ صفحة اللوحة: تنبني وتنضغط مرة وحدة لكل نسخة — والبصمة (ETag) تخلي المتصفح يعيد استعمال نسخته. |
| 28506 | `sys_stats` |  |
| 28668 | `_note_rem_parse` | ⏰ الموعد من الصفحة (ملّي ثانية من ساعة الجهاز) ⇒ ثوانٍ · 0/فارغ = بلا تذكير · (None, سبب) لو غلط |
| 28686 | `notes_remind_tick` | ⏰ كل 20 ثانية: ملاحظة حان موعدها ⇒ تُعلَّم أولاً (لا تتكرر) ثم إشعار بعنوانها فقط · سطر 🔔 دائماً حتى |
| 28721 | `notes_remind_loop` |  |
| 28738 | `_font_label` |  |
| 28746 | `user_fonts` |  |
| 28771 | `user_font_path` |  |
| 28778 | `user_font_add` |  |
| 28801 | `user_font_del` |  |
| 28809 | `_overview_cached` | ⚡ لو أكثر من جهاز/تبويب يطلب الملخص بنفس الثانية ⇒ حساب واحد يخدم الكل (والأفعال تصفّره). |
| 28821 | `_client_ip` |  |
| 28824 | `_cookie_token` |  |
| 28832 | `_authed` |  |
| 28848 | `_send_login` |  |
| 28861 | `log_message` |  |
| 28864 | `_check_pin` |  |
| 28868 | `_gz_ok` |  |
| 28871 | `_json` |  |
| 28965 | `do_GET` |  |
| 29232 | `do_POST` |  |
| 29293 | `_do_POST_inner` |  |
| 40385 | `_eng_fp` | بصمة مستقرة: تطبّع نهايات الأسطر والمسافات الذيلية فلا تتأثر بطريقة كتابة الملف على القرص |
| 40395 | `_file_fp` |  |
| 44366 | `engine_for` |  |
| 44390 | `start_all_bots` | user=True: زر «تشغيل الكل» — بوت DCA خلّص «آخر دورة» يبدي دورة جديدة (مثل ▶️ بكرته) · |
| 44422 | `kill_all_bot_procs` | 💀 قتل قسري لكل عمليات البوتات تحت هذا الجذر — يمسح أي عملية يتيمة عالقة على المنفذ |
| 44472 | `stop_all_bots` |  |
| 44487 | `_write_state_flag` |  |
| 44498 | `_step_left_orders` | 🪜 v3.36.17 (F8): كم أمر للبوت (ببصمته) باقٍ مفتوحاً على المنصة · None = تعذّر السؤال (لا اتصال / لا  |
| 44513 | `delete_purge` | 💣 حذف نهائي: البوت الحي يلغي أوامره بنفسه؛ الميت تلغى أوامره من اللوحة (بصمته فقط) — ثم أرشفة |
| 44560 | `upgrade_engines` |  |
| 44596 | `_port_busy` |  |
| 44605 | `_kill_port_squatter` | يطفي أي محرك ماسك المنفذ: بأدب (die) أولاً، وإذا نسخة قديمة لا تعرفه → بالقوة عبر netstat/taskkill |
| 44633 | `_block_forever` |  |
| 44639 | `main` |  |
| 44731 | `_boot_army` |  |
| 44753 | `_full_shutdown` |  |
| 44843 | `_open_app_window` | يفتح كروم/إيدج بوضع التطبيق (--app): نافذة نظيفة مستقلة، وإغلاقها يُنهي العملية فنراقبها |
| 44873 | `health_scan` | 🩺 فحص شامل — **قراءة فقط**، ولا يكتب ولا يلمس ملف بوت أبداً. |
| 44991 | `money_audit` | 🧾 تدقيق حركة الأموال — كل سنت: من وين جا · وين راح · وشنو معلّق. قراءة فقط. |
| 45003 | `chk` |  |
| 45116 | `_money_audit_md` | قسم التقرير التشخيصي: تدقيق حركة الأموال. |
| 45141 | `_diag_bot_checks` | 🧾 فحوص محسوبة لبوت — تنقرا بلا تشغيل شي (للتشخيص). |
| 45183 | `_diag_exchange` | 🔌 صورة المنصة لكل محفظة (قراءة فقط): الأوامر المفتوحة والأرصدة — **ولا حرف من المفاتيح**. |
| 45204 | `books_audit` | 🧮 v3.22.6: تدقيق الحسابات (قراءة فقط) — كل رقم مقابل مصدره، للتقرير التشخيصي. |
| 45292 | `_loss_audit` | 🧮 v3.25.4: سجل الخسائر — كل خروج بخسارة بسجلات البوتات (من بداية السجل) انقرا · ولا خسارة مكررة |
| 45320 | `books_audit_md` |  |
| 45359 | `diag_bundle` | 📦 حزمة تشخيص: تقرير md + json + بيانات كل بوت — **قراءة فقط**. |
| 45457 | `env_report` | 🩺 تقرير بيئة التشغيل — يُكتب عند كل إقلاع وعند أي فشل. |
| 45489 | `_write_env` |  |

## ١ · التقسيم العام للملف

| الأسطر | القسم |
|---|---|
| 1-56 | الرأس · الثوابت · المسارات · `APP_VERSION` · `FEE_RATE_DEFAULT` |
| 57-120 | أدوات ملفات آمنة (`load_json` المخزَّن · `save_json_atomic`) |
| 121-954 | اكتشاف البوتات و**لقطة البوت** `bot_snapshot` ومشتقاتها |
| 955-1472 | 🩺 الصحة · تدقيق السلّم · **التغطية** · حجب الأسرار |
| 1473-1824 | `export_md` — التقرير التشخيصي الكامل |
| 1825-2727 | 🪙 **المُراكِم بالكامل** (تسعير · شراء · بيع · تسوية · توزيع) |
| 2730-6439 | الواجهات المجمّعة: `overview` · `history_of` · `feed_all` · `series_of` |
| 6442-7054 | 🧰 المكتبات · **الإطلاق/الإيقاف** · الحارس (watchdog) |
| 7055-8084 | 💰 **سجل الأرباح** `Holy_Ledger` · التقارير · النسخ الاحتياطي · النبض |
| 8085-8677 | المعاينات · النشر · الاستنساخ · التعديل · الحذف |
| 8678-8823 | `control()` — كل أفعال البوت الواحد |
| 8824-8863 | الإعدادات (تيليگرام + المحافظ) |
| 8864-9251 | 📡 **طبقة OKX** (requests أولاً · عدة مضيفات) |
| 9253-9431 | ✈️ تيليگرام · `notifier_loop` · `ledger_loop` |
| 9432-9554 | 🔐 المصادقة + القفل التلقائي |
| 9538-10000 | `Handler` — خادم HTTP (كل المسارات) |
| 10002-15393 | 🎨 **الواجهة** `HTML_PAGE` (HTML + CSS + JS بسلسلة وحدة) |
| 15394-23873 | 🧬 **المحركات المضمّنة** B64 + بصماتها |
| 23874-24653 | التشغيل الجماعي · `main()` · الإقلاع |
| 24654-26677 | الإطفاء · 🩺 الفحص الشامل · 📦 حزمة التشخيص · تقرير البيئة |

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

### GET (س9555)
`/` · `/api/overview` 3673 · `/api/history` 3675 · `/api/feed` 3677 · `/api/series` 3679 ·
`/api/settings` 3681 · `/api/report` 3683 · `/api/export.zip` 3635 · `/api/export.md` 3654

### POST (س9631)
`/api/control` 3733 · `/api/deploy` 3819 · `/api/deploy_dca` 3821 · `/api/dca_preview` 3823 ·
`/api/accum` 3829 · `/api/okx_check` 3941 · `/api/systemd` 3977 · `/api/set_pw` 4024 ·
`/api/ledger_reset` 4043 · `/api/grid_range_preview` 4045 · `/api/settings` 4051 ·
`/api/wallet` 4053 · `/api/logout` 3696

### أفعال عامة داخل `/api/control` (بلا `dir`)
`tg_test` 3735 · `diag` 3738 · `refresh_bal` 3774 · `start_all` 3778 · `upgrade_engines` 3781 ·
`shutdown_beacon` 3783 · `die` 3789 · `mute` 3794 · `libs` 3797 · `watchdog` 3805 ·
`boot` 3808 · `shutdown_all` 3810 · `reset_ledger` 3812 · `send_report` 3814

### أفعال البوت الواحد → `control()` س8679
`start` 2990 · `stop` 2999 · `auto` 3003 · `guard` 3007 · **`reinvest` 3010** · `rebuild` 3039 ·
`buy_now` 3041 · `pause` 3051 · `resume` 3057 · `delete_purge` 3063 · `delete` 3065 ·
`edit` 3067 · `clone_info` 3072 · `pause_buy` · `pause_sell` · `accum_buy` · `accum_sell`

### أفعال المُراكِم → `/api/accum`
`list` · `save` 3832 · `delete` 3882 · `toggle` 3888 · `buy_now` 3902 ·
`sell_preview` 3920 · `sell` 3923 · `withdraw` 3926 · `run` 3929 · `preview` 3932

---

## ٦ · 🔴 نقاط الكتابة على OKX — الحصر الكامل

اللوحة **ما تضع ولا تلغي أي أمر جرد أبداً** (تعليق المؤلف س8865). الكتابة الوحيدة عبر `_okx_post` س8948:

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
        ├─ net_factor(b) س713  ← 🔴 تحويل الإجمالي لصافي بعد عمولة الجهتين
        │     المعامل = (خطوة − 2×عمولة − خطوة×عمولة) ÷ (خطوة × 0.999)
        │     0.6% → 0.7333    0.8% → 0.8000    التعادل = 0.160%
        │     يُستدعى عبر _safe(net_factor, …) بـ bot_snapshot س797
        │
        ├─ bot_snapshot س748 ينتج: profit (صافي) · profit_gross · net_f · today · rate_daily
        │
        ├─ ledger_tick س7056 → Holy_Ledger.json {مجلد البوت: {daily: {تاريخ: مبلغ}}}
        │     ← يستدعيه ledger_loop 3490 و reports_loop 2498
        │
        ├─ day_profit س1884 يقرأ الدفتر ← يستدعيه accum_tick · acc_alloc_summary
        │
        └─ accum_tick س2351 (مرة بعد منتصف الليل)
              ├─ pct    → «قيد الشراء» → acc_buy_now → OKX → «المتراكم»
              ├─ coin_pct → accum_coin_handoff س2470 ← العملة المحرَّرة من إعادة الاستثمار
              │              (مباشرة بمعدّلها المدموج — بلا شراء وبلا عمولة)
              └─ acc_alloc_summary س2638 يمنع أي تكرار أو ضياع
```

### بوابات المُراكِم بالترتيب (س2351)
1. `min_buy` — تحته الفلوس تنتظر بالمجمّع
2. داخل النطاق + مفعّل → يشتري
3. خارج النطاق أو موقوف → `_acc_move_to_reserve` س2332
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

🔒 `SECRET_KEYS` س1437 — `_redact` س1439 يحجبها بكل تصدير: `api_key · secret_key · passphrase · pw_hash · token · chat_id · bot_token · tg_token · pin · dash_pin · password`

---

## ٩ · شجرة الاستدعاء للدوال الحرجة

> ⚠️ **انتبه:** الدوال الحسّاسة تُستدعى عبر الدرع `_safe(fn, …)` س897، فما تظهر بأي بحث نصي مباشر.

| الدالة | يستدعيها | تستدعي |
|---|---|---|
| `bot_snapshot` 376 | `overview` | `_dca_snapshot` · `_eng_old` · `first_seen_of` · `is_alive` · `pack_levels` · `paths_of` · و7 عبر `_safe` |
| `net_factor` 341 | `_safe` س797 **فقط** | — |
| `coverage_of` 669 | `_safe` س815 **فقط** | `load_json` · `paths_of` |
| `reinvest_snapshot` 189 | `_safe` س817 **فقط** | `_file_fp` · `_rung_key` |
| `okx_fee_rate` 297 | `_safe` س822 | `_okx_get` · `write_cfg_keys` |
| `wallet_id` 366 | `_safe` س816 | — |
| `health_of` 564 | `_safe` س813 | — |
| `ladder_audit` 626 | `_safe` س814 | — |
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
2. **`_safe()` س897** — يبلع الاستثناءات. أي دالة جديدة تمر بيه ما راح تعطي خطأ ظاهراً، تعطي قيمة افتراضية بصمت. **دقّق يدوياً.**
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
