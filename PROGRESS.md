HB-1117 · 2027-01-01：页脚加静态联系方式（info@nice.okinawa 明文和 WhatsApp 链接），让不跑脚本的抓取也读得到。价格、登录、购买、权益不动。回退：撤本 PR。

# HB-1107｜2027-01-01 打工度假取消与退款条款换新

`/working-holiday/` 和 `/tokushoho/` 的取消退款条款换成 GPT 二审版（Wan 已批），价格、付款方式不动，只用于以后的新签约。对支付、付费学习、预授权三项零影响。回退：revert 本 PR。

# HB-1106｜2026-12-31 打工度假英文页与特商法页

新增 `/working-holiday/`（英文，照定稿）和 `/tokushoho/`（日英，照 BJT 那页改，退款照定稿），sitemap 加一条。不放付款按钮，别的页面不动。对支付、付费学习、预授权三项零影响。回退：revert 本 PR。

# Muse-1220-954-1｜2026-12-20 四语商机点评候选

按HB-954三审后直发授权，主站新增马尼拉—那霸直飞商机点评四语，保留三审稿9段（含署名），审核备注不上站；四语新闻列表、原首页新闻数据及sitemap添加入口。无业务逻辑/客户数据改动。发布前原门禁、内容/链接/既有新闻保留、预览检查；按篇回退增量。

## Muse-1220-BJTCOL1｜2026-12-20 三语补发

完成已互审通过的繁中、英文、日文稿，署名按语言；四语切换、三语新闻列表和sitemap已补齐。16段逐段保持审定文字，简体正文未变。候选从4cacdd4构建，待原门禁、固定预览、正式版本核验与Drive备份；任务完整证据见/Users/jiajia/repos/Muse-1220-BJTCOL1/REPORT.md。

T0705-08 design tokens synced to RULES.md; no existing page styles changed.
T0705-04 merged T0705-04/07/08 wan-rules PRs; main is on WAN constitution v1.2 and design tokens, pending tag v2026.07.05-wan-rules-v1.2.
T0705-04 tag v2026.07.05-wan-rules-v1.2 pushed; main check_wan_constitution.sh PASS.
T0705-13 wan-rules v1.3 synced to CLAUDE.md.
T0705-15 rules slimmed: archived audit items to docs/archive, rewrote BJT entitlement/language/payment/security/architecture notes where applicable.

T0706-04 WAN 宪法 v1.4 已同步到 CLAUDE.md，MERGE_GATE 宪法版本校验保持启用；bjt 新题 mode 门禁在 bjt repo 落地。

T0706-24 WAN 宪法 v1.5 已同步到 CLAUDE.md；新增域名/API入口切换三同步与手动权益 entitlement_log 留痕红线。

T0707-14 WAN 宪法 v1.6 已同步到 CLAUDE.md，FREEZE.md 冻结区同步到仓库根目录；新增冻结区、任务三分类、CC 交付六栏规则。

SEO-0821-01 Kerama 浮潜四语页 Product JSON-LD 从 AggregateOffer 改为单个 Offer `19830 JPY InStock`；删除页面与 llms 中不存在的 fun dive 旧价引用，并同步 CLAUDE.md 到 WAN Constitution v1.14。
TRAVEL-0824-01 added English Okinawa typhoon travel safety guide under `/en/travel-tips/`, linked it from the root homepage Travel Tips section, and added both new URLs to sitemap.
M1103-02 B内容：新增冲绳2026年度上半年观光速報日/繁中/英新闻稿与首页News入口；简中母版入仓，待Wan review后发布；对支付、付费学习、预授权三项零影响。

- M1104-02: 首页四语与三业务入口视觉探索候选，Mini 浏览器回归通过；等待任务4视觉方向与 Review 首页发布契约，未合并、未发布。

- M1104-02 reference alignment: 已读取 Library 十页视觉方案 v2，补齐32色、Main学习绿/海天蓝、无衬线与手机单栏；更新现有Review样张，未入主队列，未推送或发布。

- M1104-02 screenshot feedback: 移除首屏大图并压紧布局，11个入口改为业务根主页；Mini实际逐个点击均200，四语/手机/200%文字回归通过，仅更新Review样张。

- M1104-02 history credentials: 入口旁新增四语紧凑栏；2015与官网2009冲突、三项资质主体未证，均显式待核；未填许可号或宣称国家资格，生产未改。

- M1104-02 dates confirmed: 根据Wan本人澄清，2009为个人来到冲绳、2015为公司成立；四语与JSON-LD同步，三项资质继续待核，仅更新Review。
- M1105 task2: Wan confirmed three credentials; display used-goods dealing / travel arrangements / Japanese teaching side by side, without holder annotations. Dates retained. Review-only, no push or deploy.
- M1105 task2 revision: invalidate 0daa109 approval; expand business/OEM, correct multilingual Progress and Chinese/English KISO audience, expose history/credentials below header on mobile. New approval required; no production publish.
- M1105 task2 contact revision: remove WeChat ID, copy button/listener and all four-language copy; retain email and WhatsApp only. Separate candidate from released e315dd2; owner re-review required, no production publish.

- TRAVEL-FAQ-1 (B内容, 2026-11-06): four-language Chibishi FAQ from Wan's approved English, consistent tour price/booking/cancellation facts, FAQPage and language navigation; partner/safety-guide link-only additions. No payment, pre-authorization or learning application changes. Baseline production 7574939748 / f1b6de55389f04ead37347951278ddd16f53991e. Browser and structured-data evidence maintained with task report.

- HB-149 (B内容, 2026-11-13): owner-approved HB104 compact design and exact bilingual v2 copy, 18 B2B pages with FAQ/Service metadata, homepage and travel-guide link-only entries, sitemap and llms. No learning, payment, pre-authorization, credentials or production data changes. Baseline 407c34eb46d733d7cc90e3f6beffb9929e8ce314. Local 36 viewport checks and source-copy comparison passed; publication receipt follows in task report.

- HB-176 (2026-11-14): add approved zh-Hant/de/fr/es/da/it/pt-PT/nl B2B originals (72 pages), reciprocal ten-language links and sitemap; original Chinese/English body unchanged. 144 simulated mobile/desktop views and exact source/FAQ checks pass.


HB-269 / BR-2026-039 (2026-11-20): owner-approved four-language Onna Minami Bypass announcement; content and required news indexes only. Publication pending original checks. Existing articles retained.
# HB-065 — Added seven fixed, noindex first-party promotion short links with aggregate-only source counting; no exams, payment, entitlement or partner-referral changes.
# HB-316 — 2026-11-23
- 发布三组三语/四语固定稿到主站新闻入口：首页、四语新闻索引、sitemap 与正式文章页同步；未改业务、支付或客户数据。
- HB-110 续车：重核神户海关 2026-11-04 案件公告仍在线后，将中古车出口合规提醒四语固定稿补发到主站新闻入口；JapanUsedCars/translation 零改动。


HB-333 / BR-2026-043 (2026-11-23): added the approved four-language Yui Rail temporary timetable travel notice, home/news indexes and sitemap; existing news retained.


HB-334 / BR-2026-044 (2026-11-23): added the approved four-language dismantled-vehicle export warning case article, home/news indexes and sitemap; existing news retained.


HB-358 / BR-2026-046 (2026-11-24): four-language marine-weather advisory candidate; main article plus fishing/snorkel existing news cards only. Publication pending Wan Review. No payment, entitlement, booking, or production data changes.


HB-359 / BR-2026-047 (2026-11-24): four-language nationwide JNTO/Taiwan arrivals article candidate. The article explicitly states that the figure is national, not Okinawa arrivals. Publication pending Wan Review. No payment, booking, entitlement, or production-data changes.

HB-372 / BR-2026-051 (2026-11-25): approved four-language Tomigusuku Route 331 night restriction news. Official map and translations checked; 26 November remains reserve only. Content-only; no booking/payment/login/entitlement changes.

HB-388 / BR-2026-052 v1：JEES首场CBT四语新闻；只新增本篇和必要入口。来源与译文复核通过，发布状态见任务REPORT。

HB-389 / BR-2026-053 v1：11月26日冲绳海况四语新闻；只新增本篇和必要入口。来源与译文复核通过，发布状态见任务REPORT。

HB-390 / BR-2026-054 v1：机场与邮轮接送四语新闻；只新增本篇和必要入口。来源与译文复核通过，发布状态见任务REPORT。

HB-391：19条首页新闻改三类紧凑列表，四语×桌面/手机检查通过，Review 6b9ea9bedcf871490155 待Wan预览批准，未上线；详见 reports/HB-391.md。

HB-417 / BR-2026-057 v1：11月28日冲绳海况四语新闻；只新增本篇和必要入口。来源与译文复核通过，发布状态见任务REPORT。
BR-2026-060 capacity (2026-11-28): raise the defensive news-record limit from 20 to 60 only. Existing homepage grouping, article content, links, sitemap and runtime behavior are preserved. This separate change precedes the approved news articles; deployment evidence remains in the task report.

BR-2026-060 / BR-2026-060 v1：11月29日冲绳海况四语新闻；只新增本篇和必要入口。来源与译文复核通过，发布状态见任务REPORT。

BR-2026-058：森町培训补助四语，批准稿022ed59a；保留新发布060及全部旧新闻，发布回执见任务REPORT。

BR-2026-059: Add approved four-language KEBS 2027 vehicle import news and existing main-site entries only; JUC excluded. Checks and release receipt in task report.

HB-443（2026-11-28，B内容）：仅将公司成立年份改2015，英文established in 2015；个人2009到冲绳经历保留。精确文字/JSON-LD替换，其余字节守恒，支付/权益/预授权零影响。Wan已在交接E明确批准按原纯文字流程直接上线。

BR-2026-065: Publish approved v2 four-language Sapporo Ski Shuttle news and existing news entries, no images or program changes. Wan 2026-12-02 发吧, publish 12-03.

BR-2026-067: Publish approved v1 four-language Niseko early-season lift pass news and existing news entries, no images or program changes. Wan 2026-12-03 本对话 BR-2026-067 发吧.

BR-2026-068: Approved four-language Ikusei Shuro training-provider call article and existing news entries. Wan 2026-12-04 本对话「发吧 两个新闻稿」批准068 v1及069 v2；本PR只含068，无程序/支付变更。

BR-2026-069: Approved four-language Sapporo Teine reopening article and existing news entries. Wan 2026-12-04 本对话「发吧 两个新闻稿」批准068 v1及069 v2；本PR只含069，无程序/支付变更。

BR-2026-070: Approved four-language JLPT follow-up article. Wan approved past-tense lead on 2026-12-07 and then 本对话「同意更正学习入口并发布」; only this article, no runtime/payment change.

BR-2026-073: Rusutsu three-mountain connection news in four languages (HB-699). Claude second review 2026-12-09; parking sentence per HB-699; no program change.

Muse-1210-05: news japan-language-requirements-b1-b2-2027 in four languages. Claude second review 2026-12-10 passed (fixes applied); Wan 2026-12-10「a,c,d,e 上新闻稿」; no program change.

Muse-1210-06: news sapporo-snow-31cm-frozen-roads-20261210 in four languages. Claude second review 2026-12-10 passed (fixes applied); Wan 2026-12-10「a,c,d,e 上新闻稿」; no program change.

Muse-1210-07: news taketomi-nft-stamp-rally-mahalo-shrimp-202612 in four languages. Claude second review 2026-12-10 passed (fixes applied); Wan 2026-12-10「a,c,d,e 上新闻稿」; no program change.

Muse-1210-08: news us-25-year-rule-2027-eligibility-calendar in four languages. Claude second review 2026-12-10 passed (fixes applied); Wan 2026-12-10「a,c,d,e 上新闻稿」; no program change.

HB-731 (BR-2026-074): news tedako-chatan-liner-weekend-bus-202612 in four languages. Claude second review 2026-12-10 passed (no changes); Wan 2026-12-10「1,2,3 上新闻稿」; no program change.

HB-732 (BR-2026-075): news fukuyama-japanese-learning-subsidy-deadline-20261228 in four languages. Claude second review 2026-12-10 passed (no changes); Wan 2026-12-10「1,2,3 上新闻稿」; no program change.

HB-733 (BR-2026-076): news niseko-hanazono-night-skiing-20261212 in four languages. Claude second review 2026-12-10 passed (no changes); Wan 2026-12-10「1,2,3 上新闻稿」; no program change.

HB-775 Muse-1211-06: news japan-snow-conditions-honshu-paused-hokkaido-partial-20261209 in four languages. Claude second review 2026-12-11 passed; Wan 2026-12-11 ❤️ topic; only row-listed edits; no program change.

HB-775 Muse-1211-07: news yomitan-illumi-banta-20261212 in four languages. Claude second review 2026-12-11 passed; Wan 2026-12-11 ❤️ topic; only row-listed edits; no program change.

HB-775 Muse-1211-08: news tokyo-disneyland-disability-access-service-party-size in four languages. Claude second review 2026-12-11 passed; Wan 2026-12-11 ❤️ topic; only row-listed edits; no program change.

HB-775 Muse-1211-09: news kumano-kodo-booking-request-48-hours in four languages. Claude second review 2026-12-11 passed; Wan 2026-12-11 ❤️ topic; only row-listed edits; no program change.

HB-775 Muse-1211-11: news niseko-village-shin-mori-no-gondola-december-2026 in four languages. Claude second review 2026-12-11 passed; Wan 2026-12-11 ❤️ topic; only row-listed edits; no program change.

HB-775 Muse-1211-12: news oishi-park-kawaguchiko-wheelchair-access in four languages. Claude second review 2026-12-11 passed; Wan 2026-12-11 ❤️ topic; only row-listed edits; no program change.

HB-775 Muse-1211-14: news nozomi-all-reserved-new-year-2026-27 in four languages. Claude second review 2026-12-11 passed; Wan 2026-12-11 ❤️ topic; only row-listed edits; no program change.

HB-775 BR-2026-077: news hokkaido-chuo-bus-winter-timetable-20261211 in four languages. Claude second review 2026-12-11 passed; Wan 2026-12-11 ❤️ topic; only row-listed edits; no program change.

HB-804 Muse-1212-15: news kumejima-fair-naha-20261212 in four languages. Claude second review 2026-12-12 passed; opening-ceremony sentence removed in all four languages and the first two Japanese paragraphs replaced as listed in the row; no program change.

HB-804 Muse-1212-10: news shurijo-shimajima-geinou-festival-20261212 in four languages. Claude second review 2026-12-12 passed (no changes); no program change.

HB-806 BR-2026-078: news okinawa-mice-strategy-consultation-20261209 in four languages. Claude second review 2026-12-12 passed (no changes); no program change.

HB-816 Muse-1212-31/32/33/35/36: news okinawa-lodging-tax-2027-02-01, fujikawaguchiko-lodging-tax-2027-04-01, kumano-gobo-nankai-bus-fare-application-20270225, cruise-tax-free-last-port-japan-20261212, shurijo-main-hall-same-day-window-ticket-20261212 in four languages. Claude second review 2026-12-12 passed (no changes); news k not published per row; no program change.
HB-817 Muse-1212-12/13: news hokkaido-snow-asahidake-niseko-honshu-delays-20261211 (Nice Okinawa), delica-space-gear-december-2001-25-years-us-import (CATALINA JAPAN K.K.) in four languages. Claude second review 2026-12-12 passed; no program change.

Muse-1213-23: six four-language news candidates, second-review corrections applied; homepage record bound 60→100 to retain all 65 records. Candidate only; not published.

Muse-1214-WHALE10: approved four-language whale articles / snorkel cards; row839 v3 corrections applied. No program, payment or customer data changes. Publication pending verification.

BR-2026-079: approved provider-training news in four languages; row721 v2 independent second review passed; content only, publication pending verification.

BR-2026-080: approved four-language Niseko safety article, row722 v2 independent second review passed; December 14 official report checked, historical December 12–13 dates retained. Content only.

BR-2026-081: approved four-language Sapporo ski transport article; row818 v2 independent second review passed. December 14 official/operator dates and one-way bus-only prices checked. Content only.

Muse-1215-12: Four-language Hirafu snow update. December 14 report and December 15 official figures separated; unverified forecasts/reopening dates removed. Wan approval recorded in handoff J; news content only, publication pending verification.

Muse-1215-14: Four-language OPC news; survey scope and observer estimate retained; English grammar correction applied. Wan approval recorded in handoff J; news content only, publication pending verification.

Muse-1215-16: Four-language Chura-shima Air Festa recap; reviewed Chinese wording applied; event facts attributed to the on-site report. Wan approval recorded in handoff J; news content only, publication pending verification.

GPT-20261215-NEWS809-repos: Four-language BOOK809-NEWS v1 announcement, exact approved text; submitted for review, planned tax-inclusive price and exclusivity conditions retained. No unverified product or internal links. Wan approval recorded in handoff J; news content only, publication pending verification.

BR-2026-083: Approved four-language BJT April 2027 score-scale announcement; official source independently checked, exact approved text and old news retained. Content only; publication pending verification.

BR-2026-085: GPT v1 four-language news; independently reviewed by CC against official JEES notice on 2026-12-16. Wan approved this selected story. Existing content channels only.

BR-2026-086: GPT v1 four-language news; independently reviewed by CC against official Naha Airport notice on 2026-12-16. Wan approved this selected story. Existing content channels only.

Muse-1216-04: Muse v2, GPT v3 review and CC official-source/four-language checks; Wan approved. Added parking peak-period exclusion and standalone resident spa bathing tax as instructed. Website only.

BR-2026-088: GPT v1 four-language news; independently reviewed by CC against official Immigration Services Agency category notice and National Tax Agency sources on 2026-12-16. Wan approved this selected story. Existing content channels only.

Muse-1216-03: Zamami GPS marine-safety news v4, four languages; GPT second review 2026-12-16 and CC original article paragraphs 2/3 verified. Wan approved website only. No SNS or program change.

Muse-1215-15: reviewed four-language B2 proof news; official sources rechecked 2026-12-16. Wan approval retained in handoff J. Absorbs Muse-1215-06; no duplicate af article or program change.

Muse-1215-13: Approved December US 25-year rule article, four languages; exact build-date qualification and independent EPA/customs conditions retained. Content only; publication verification pending.

HB-848 (2026-12-17): B content. Approved four-language news BR-2026-089–092 for this site’s assigned subset; Claude second review passed in HB-848 v1. Wan「新闻稿两条和灵感两条都上」. Exact approved body/title/byline/source; existing news retained; no runtime/payment/customer-data change. Publication pending verification.

- HB-869｜新增 /privacy/whatsapp/，中英文逐字采用已批准隐私说明；只加独立页面，导航、页脚及既有页面不变。

HB-890 (2026-12-18): B content. Approved BR-2026-094–097 assigned subset, four languages. Wan「2345上新闻」; Claude HB-890 v1 reviewed exact Docs and authorized direct publication. Existing news retained; no program/payment/booking/entitlement/mail change. Publication pending verification.

HB-909 (2026-12-18): Approved v5 teacher examination news in four languages, HB-908 three reviews passed with two wording alignments. Only approved redacted certificate. No claim of completed registration; no other news or program changes. Wan 15:22 approved publication.

HB-915: correct only the diesel eligibility sentence in four Delica news translations and the Chinese source; November builds already qualify, December builds reach 25 on their individual manufacture dates.

HB-913: add the existing main-site analytics beacon once to all 402 four-language news detail pages and the existing article renderer; preserve all article text and layout. Browser acceptance uses task-scoped UTM markers and removes only its own events.

HB-919 (2026-12-18): Existing homepage build/CI now rejects main news articles with missing, duplicate or wrong-site analytics. External Muse-1210-news builder adds exactly the existing main-site beacon; four-language offline fixtures passed and were removed. No existing news or public page bytes changed.

HB-922: correct five approved points in the four-language December 2001 vehicle-import article and Chinese source: manufacture date, individual 25-year eligibility, original-configuration EPA condition, C&F quotation and direct source URL; preserve title, date and unrelated content.

HB-931 (2026-12-19): B content. Approved BR-2026-099–103 assigned subset in four languages; exact reviewed Docs. BR-098 withheld after newer JMA warning-criteria notice. Existing news retained; no program/payment/booking/entitlement/mail changes. Publication pending verification.

HB-931 (2026-12-19): Wan explicitly approved PR126/46/58/682 and BR-2026-098 original text on main and Activity. Added four-language BR098 without rewriting; prior hold superseded. No program or existing news changes.

HB-935 (2026-12-20): B content. Three assigned reviewed articles in four languages, only handoff-specified date/timezone/approval/hotel corrections. Existing news and programs retained. Main news index used; homepage 100-item cap unchanged. Publication pending verification.

HB-937 (2026-12-20): homepage selects latest 97 content records plus 3 retained legacy entries (100 total); adds HB-931/935 original four-language titles; all article/index URLs and other homepage sections preserved. Mobile preview acceptance pending.

HB-939 B内容｜2026-12-20：两篇审定学习新闻四语上架候选，去除编辑交接信息，发布日期改2026-12-20；正文和旧新闻保留，其他程序/支付/权益不变。Wan「今天上」；候选待检查，尚未上线。

HB-877 — 2026-12-20: add two approved four-language learning news items (2027 category documents; IOM survey via Jiji Press). Preserve prior articles and application logic. Publication authorized in handoff; exact versions and checks: /Users/jiajia/repos/HB-877/REPORT.md.

Muse-1220-BJTCOL1 — 2026-12-20: publish approved Simplified Chinese learning column; preserve original paragraphs and byline. Traditional Chinese/English/Japanese await the assigned translation workflow.

BR-2026-1220-IRT: publish the reviewed four-language BJT scoring explainer with five official sources; Duet final review 2026-12-20 passed, direct publication authorized in task decision. Content only.

HB-953: publish three reviewed direct-flight landing pages (two English, one Traditional Chinese), five visible FAQs each with matching structured data, sitemap and llms.txt entries. Three-stage review passed; Wan direct-publication decision 2026-12-20. Existing pages unchanged.

## Muse-1221-954-1｜DMM 水族馆四语商机点评
三审原稿全文新增主站四语新闻及既有首页/列表/sitemap入口；末句保留已核验英文包车专题。沿用新闻模板与构建，不改业务逻辑；候选待原门和固定预览核验。

BR-2026-106-110 — 2026-12-22: publish five Duet-reviewed four-language news items (JICE teacher training, MHLW leave statistics, Sapporo Moiwa opening, Shuri Castle excavation exhibition, winter fire-safety Japanese). Wan 2026-12-21 「1-5上新闻」. Content only; text unchanged from reviewed draft.

HB-980 / Muse-1214-07 — 2026-12-22: publish two reviewed four-language items on the main site (Japan Post EMS rates from February 2027; BR-2026-087 sector-policy changes). Content only; reviewed text unchanged.

Muse-1222-954-1 / BR-2026-111-114 — 2026-12-23: publish five reviewed four-language items on the main site. Content only; reviewed text unchanged.

BR-2026-115-118 / HB-877 — 2026-12-23: publish five reviewed four-language items on the main site. Content only; reviewed text unchanged.

Muse-1223-954-1 — 2026-12-24: publish one Duet-reviewed four-language business note on the main site (residence application API outage, three steps for employers). Content only; reviewed text unchanged.

BR-2026-119-124 / Muse-1224-954-1 — 2026-12-24: publish six reviewed news items and one business note in four languages on the main site. Content only; reviewed text unchanged.

HB-962 — 2026-12-25: publish one reviewed four-language explainer on the main site (how we set BJT practice questions, nine official sources). Content only; reviewed text unchanged.

Muse-1225-954-1 — 2026-12-25: publish one Duet-reviewed four-language business note on the main site (Daikin Orchid Ladies 2027, where spectators stay and how they get there). Content only; reviewed text with the four Duet fixes applied.

BR-2026-125-132 — 2026-12-25: publish eight Duet-reviewed four-language news items on the main site (immigration year-end closure, Hokkaido heavy-snow risk, Naha convenience-store certificates, Shurijo New Year events, inbound spending, Ishigaki port covered walkway, Hokkaido snow depth, AI side-job account). Content only; reviewed text with the Duet fixes applied; 131 updated to the 12:00 observation.

Muse-1225-JUCGEO1 — 2026-12-25: publish four Duet-reviewed four-language car export price notes (X-Trail to Bristol, Prado to Dar es Salaam, Vezel to Burundi, C-HR to Zimbabwe; C&F reference prices checked 2026-12-25). Content only; reviewed text unchanged.

BR-2026-138/139 — 2026-12-26: publish two reviewed four-language news items on the main site (Sapporo Kokusai closed on December 26 after road closure; Okinawa November visitor figures). Content only; reviewed text unchanged. Roll back by reverting this PR.

Muse-1227-954-1 — 2026-12-27: publish one Duet-reviewed four-language business note on the main site (JUNGLIA seven night shows from December 28 to January 3: plan northern Okinawa as a full day and settle the return first). Content only; reviewed text unchanged. Roll back by reverting this PR.

HB-1052 — 2026-12-28: publish the first weekly fishing news on the main site in four languages (year-end fishing: December GT peak, squid season, charters over New Year). Text as reviewed (Yang wrote, Muse cross-checked, Duet third review passed 2026-12-27); prices only as already published. Content only. Roll back by reverting this PR.

HB-1081 — 2026-12-29: fixed contact block (Wan-approved four-language wording, email, WhatsApp, one related service link) at the end of all 403 travel news pages via scripts/news_contact.py; duplicate email sentence removed from three articles; check wired into home-checks so new travel news cannot ship without it. Learning and trade slots defined, no wording yet. Unclassified, not changed: niseko-avalanche-information-gate-safety-20261213, okinawa-licensed-transport-guide-20261104.
HB-1081 (cont.) — 2026-12-29: learning (196 pages) and used-car (52 pages) blocks added with Wan-approved wording; the two formerly unclassified travel articles now carry the travel block (410 pages). No block by decision: china-one-person-company-market-validation-2026, metareal-work-ban-ai-december-2026, ai-side-job-24-yen-open-books-2026, japan-post-ems-rates-february-2027.
- HB-1075（2026-12-29）合作页补装访客统计：93 个 partners 页 + 7 个漏装页贴上全站同一个 beacon.js；站点地图补 /partners/、/zh/partners/、/ja/partners/。候选分支 kc/hb-1075-partners-beacon，未上线。四个新闻列表页由发新闻的程序生成，本次未动。
Goose-1229-MARINE-FEATURES — 2026-12-29: ten humpback whale articles (four languages + zh-Hans sources): private charter price JPY 348,000 -> 384,000 per boat; activity dates 23 January – 18 March 2027 added; OW article direct answer updated. Rollback: revert the merge commit.
HB-1084 — 2026-12-29: agency-fee wording unified in the 12-08 article (four languages + zh-Hans source): JPY 50,000 under JPY 1,000,000 hammer price, JPY 100,000 at JPY 1,000,000 or more. Rollback: revert the merge commit.
- HB-1076 (2026-12-29): 新增企业团建宣传页 /zh-hans|en/partners/team-building/ 与新闻稿 okinawa-corporate-team-building-one-desk-karate-2026（简中、英文），与 mice 页互链，劈瓦统一写「可以加，按道场安排」；未进首页卡片（只有两语）。候选，待 Wan 说合并。
HB-1084 — 2026-12-29: payment wording in the 12-08 article (four languages + zh-Hans source) aligned with the JUC pricing page: JPY 1,000,000 before bidding for a car of JPY 1,000,000 or more, half for a cheaper car, balance before loading; refund in full within 10 business days or kept for the next car. Rollback: revert this PR.
Muse-1229-954-1 — 2026-12-29: published the business note "daily Kaohsiung–Naha evening flight" in four languages (Duet third review passed 2026-12-29); news indexes, home cards, sitemap and zh-Hans source added. Rollback: revert this PR.
Goose-1229-MARINE-FEATURES — 2026-12-30: related-service link on the ten humpback whale articles (zh-Hans, en) now points to the whale-swim product page instead of the general snorkel home. Rollback: revert this PR.
