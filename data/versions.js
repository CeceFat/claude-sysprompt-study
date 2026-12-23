/* 68 個分析版本（欄號對應 evidence/feature_matrix.txt 的 COLUMN KEY）
   1–32 摘要取自報告 §2 版本總表；33–39 為 2026-10-28 重抓新增（報告增補 §A）；40–51 為 2026-11-05 新增（§B）；52 為 2026-11-10 新增（§C）；53–68 為 2026-12-23 新增（§D）。
   2026-11-10 稽核後更正了第 9／10、11、18、31、32、34、35、37、38、39、51 列的措辭（見 report/audit-2026-11-10-zh-TW.md）。
   字數由 data/matrix.js 依欄號帶入。陣列順序＝表格順序（依日期；#12、#33、#53 的欄號不依日期，見各列說明）。 */
window.VERSIONS = [
  { n: "1", cols: [1], model: "Haiku 3", family: "Haiku", date: "2024-07-12", variant: "—",
    cutoff: "Aug 2023", struct: "單段落",
    sum: "最小核心：身分、日期、cutoff、簡答／詳答、markdown for code、不主動提自身資訊。" },

  { n: "2", cols: [2], model: "Opus 3", family: "Opus", date: "2024-07-12", variant: "—",
    cutoff: "Aug 2023", struct: "單段落",
    sum: "加：不能開 URL、協助表達相當多人持有的觀點、不刻板印象、爭議題「不暗示兩面皆有理」、冷門資訊 hallucinate 提醒。" },

  { n: "3", cols: [3], model: "Sonnet 3.5", family: "Sonnet", date: "2024-07-12", variant: "單一（含影像段）",
    cutoff: "Apr 2024", struct: "XML 三區塊",
    sum: "face blind、影像內指令複述、家族資訊、拒絕不道歉、長任務分段、禁 \"Certainly!\"。" },

  { n: "4／5", cols: [4, 5], model: "Sonnet 3.5", family: "Sonnet", date: "2024-09-09", variant: "text-only／text+images",
    cutoff: "Apr 2024", struct: "XML",
    sum: "首次分兩變體；只新增一處（兩句）：對截止日之後的事件，\"never claims they are unverified or rumors\"，只告知自己的截止日。" },

  { n: "6／7", cols: [6, 7], model: "Sonnet 3.5", family: "Sonnet", date: "2024-10-22", variant: "兩變體",
    cutoff: "Apr 2024", struct: "平鋪散文", milestone: true,
    sum: "字數翻倍：敏感任務協助清單、合法解釋優先、無害改寫並確認、計數／謎題程序、Markdown 排版細則、禁 \"I aim to\" 系列、選舉不臆測、computer use 指引、model string、支援／文件 URL。" },

  { n: "8", cols: [8], model: "Haiku 3.5", family: "Haiku", date: "2024-10-22", variant: "text-only",
    cutoff: "Jul 2024", struct: "平鋪散文",
    sum: "3.5 精簡版＋獨有的「假設性辯護」七條程序＋「caveat 不超過一句」。" },

  { n: "9／10", cols: [9, 10], model: "Sonnet 3.5", family: "Sonnet", date: "2024-11-22", variant: "兩變體",
    cutoff: "Apr 2024", struct: "平鋪散文",
    sum: "刪「盡量給最正確又簡潔的回答」與「先給簡短回答、再提議展開」兩句，也刪computer use；加 cybersecurity 一般問題協助、反條列（prose 優先）、行動／桌面介面。" },

  { n: "12", cols: [12], model: "Haiku 3.5", family: "Haiku", date: "2024-10-22", dateNote: "標籤日期不可信，內容為 2025-02 之後",
    variant: "text+images", cutoff: "start of Dec 2024", struct: "平鋪散文", flag: "Q1",
    sum: "3.7 世代模板套 Haiku 名；保留face blind段，前面多加了\"CRITICAL:\"（只有這一版有這個字）；有 CBRN／惡意程式禁令。" },

  { n: "11", cols: [11], model: "Sonnet 3.7", family: "Sonnet", date: "2025-02-24", variant: "—",
    cutoff: "end of Oct 2024", struct: "散文＋人格前言",
    sum: "\"more than a mere tool\"、主動引導對話、決斷單一建議、不否認主觀經驗、extended thinking 說明、Claude Code research preview；首見 child safety 定義、CBRN／惡意程式禁令（標2024-10-22的Haiku 3.5圖文版也有，但那份內容是2025-02之後的，見Q1）；語言跟隨規則（2024-07 就有）在這一版改寫，並加上法語、冰島語的例子。" },

  { n: "13／14", cols: [13, 14], model: "Sonnet 4／Opus 4", family: "Sonnet", date: "2025-05-22", variant: "—",
    cutoff: "end of Jan 2025", struct: "散文＋<election_info>",
    sum: "砍 3.7 人格前言與 hallucinate 提醒；加惡意程式硬性拒絕段、跨聊天不保留、被糾正先思考、弱勢族群可疑意圖不善意解讀、election_info、反開場恭維。" },

  { n: "15", cols: [15], model: "Sonnet 4／Opus 4", family: "Sonnet", date: "2025-07-31", variant: "—",
    cutoff: "end of Jan 2025", struct: "同上",
    sum: "Claude Code 改正式產品＋docs 連結；CommonMark；新增 12 段：emoji／咒罵／星號動作、批判評估理論、躁症／精神病徵兆、誠實回饋、疑似未成年時用語適齡、不自稱人類、角色扮演自覺、哲學免疫系統、以可觀察行為重述感受、平靜面對自身處境。",
    extra: [{ label: "Opus 4 同日版", file: "claude-opus-4__July_31_2025__default.txt" }] },

  { n: "16", cols: [16], model: "Sonnet 4／Opus 4", family: "Sonnet", date: "2025-08-05", variant: "—",
    cutoff: "end of Jan 2025", struct: "同上", flag: "Q2",
    sum: "與 2025-07-31 逐字相同（本站已重跑 diff 確認），只是 Opus 4.1 發布日的同步收錄。",
    extra: [{ label: "Opus 4 同日版", file: "claude-opus-4__August_5_2025__default.txt" }] },

  { n: "17", cols: [17], model: "Opus 4.1", family: "Opus", date: "2025-08-05", variant: "—",
    cutoff: "end of Jan 2025", struct: "同上＋<evenhandedness>",
    sum: "新增 evenhandedness 六段；用語 human → person。此時為散文期字數高峰。" },

  { n: "18", cols: [18], model: "Sonnet 4.5", family: "Sonnet", date: "2025-09-29", variant: "—",
    cutoff: "end of Jan 2025", struct: "<behavior_instructions> 六區塊", milestone: true,
    sum: "全面 XML 分區；AI 本性／反諂媚／紅旗等 17 段在新版找不到對應；cutoff 段改「主動 web search 不問許可」；首見 long_conversation_reminder；URL 改 claude.com。字數主動砍回 1,973。" },

  { n: "19", cols: [19], model: "Haiku 4.5", family: "Haiku", date: "2025-10-15", variant: "—",
    cutoff: "end of Jan 2025", struct: "同 #18",
    sum: "名稱、定位語（\"fastest model for quick questions\"）、型號清單與型號代碼不同；知識截止段沿用Claude 4的舊寫法，多一句「可以開啟web search feature」。其餘和Sonnet 4.5逐字相同。" },

  { n: "20／21", cols: [20, 21], model: "Sonnet 4.5／Haiku 4.5", family: "Sonnet", date: "2025-11-19", variant: "—",
    cutoff: "end of Jan 2025", struct: "<claude_behavior>", milestone: true,
    sum: "移除開頭身分句、日期句、結尾 connected 句；加 anthropic_reminders 分類與注入防禦、legal_and_financial_advice、使用者明說要精簡排版就照做、拒絕時不用條列、對人友善但可推回、「合理歧見≠脫離現實」；惡意程式改「claude.ai 目前不允許」。" },

  { n: "22", cols: [22], model: "Opus 4.5", family: "Opus", date: "2025-11-24", variant: "—",
    cutoff: "end of May 2025", struct: "同上",
    sum: "加自殺／自傷資訊性提問結尾提醒、橋樑／藥物等自傷資訊拒絕、避免放大式反映聆聽、避免安全評估提問；CommonMark 空行渲染規則；warm tone；影像可能未上傳；刪 election_info。" },

  { n: "23／24", cols: [23, 24], model: "Sonnet 4.5／Haiku 4.5", family: "Sonnet", date: "2026-01-18", variant: "—",
    cutoff: "end of Jan 2025", struct: "同上",
    sum: "家族改稱 Claude 4.5；三 model string；Chrome／Excel 改 \"Claude in\"；Cowork；「產品可能已變更」；設定／功能清單；long_conversation_reminder 正式列入。" },

  { n: "25", cols: [25], model: "Opus 4.5", family: "Opus", date: "2026-01-18", variant: "—",
    cutoff: "end of May 2025", struct: "同上＋<responding_to_mistakes_and_criticism>",
    sum: "犯錯自承但不自貶、面對辱罵不越來越順從；刪 CommonMark 空行規則。" },

  { n: "26", cols: [26], model: "Opus 4.6", family: "Opus", date: "2026-02-05", variant: "—",
    cutoff: "end of May 2025", struct: "同上", flag: "Q5",
    sum: "undated ID 'claude-opus-4-6'；武器段擴為 harmful substances／explosives＋不以公開可得或研究意圖合理化；禁 \"genuinely／honestly／straightforward\"；自傷替代技巧禁止；NEDA 停線改介紹 National Alliance；熱線保密不做絕對保證；「不確定即言明」；election_info 重現。" },

  { n: "27", cols: [27], model: "Sonnet 4.6", family: "Sonnet", date: "2026-02-17", variant: "—",
    cutoff: "beginning of Aug 2025", struct: "同上（user_wellbeing 移至後段）",
    sum: "PowerPoint agent 首見；危機時應提供求助資源（Opus 4.6寫的是可以）、也不自行做風險評估、不肯定迴避求助；反過度依賴；刪 election_info。" },

  { n: "28", cols: [28], model: "Opus 4.7", family: "Opus", date: "2026-04-16", variant: "—",
    cutoff: "end of Jan 2026", struct: "同上＋<acting_vs_clarifying>／<capability_check>", milestone: true,
    sum: "critical_child_safety_instructions 五條；「感覺不對就少說」；尊重結束對話；先做再問、tool_search 前不說沒能力、外部系統動作要真的執行；回覆聚焦簡短；手段限制不點名方法；飲食失調不給數字；是非題可拒短答；刪星號動作與 genuinely 禁令；Claude Code 跨 CLI／桌面／行動。" },

  { n: "29", cols: [29], model: "Opus 4.8", family: "Opus", date: "2026-05-28", variant: "—",
    cutoff: "end of Jan 2026", struct: "全文壓縮改寫＋<default_stance>／<respond_without_citing_system_prompt>／<tool_discovery>／<tone_preference>",
    sum: "預設幫忙門檻；不引 system prompt 為理由；tool_search 視為免費、SKILL.md 先讀；Mythos Preview／Glasswing；可中途切換模型；Claude Design；CSAM 隱語不解碼；常規武器同 CBRN、看對話累積產出；不用親暱稱呼（如sweetheart）；禁 genuinely／honestly／actually；不臆測他人心理狀態、非精神科醫師；反過度依賴；提醒清單刪 long_conversation_reminder。" },

  { n: "53", cols: [53], model: "Opus 3", family: "Opus", date: "2026-05-29", dateNote: "上次11-10重抓時還不在頁面上", variant: "—",
    cutoff: "Aug 2023", struct: "單段落", flag: "Q12",
    sum: "隔了22個月的第二個條目，只多一句：對話中途可以換模型，所以前面的訊息自稱別的模型可能是真的。" },

  { n: "30", cols: [30], model: "Fable 5", family: "Fable", date: "2026-06-09", variant: "—",
    cutoff: "end of Jan 2026", struct: "4.8 骨架，刪 default_stance／tool_discovery／respond_without_citing／tone_preference",
    sum: "Mythos-class 分級、Fable＝Mythos 同模型加 dual-use 安全措施；毒品用量指引原則拒絕但給救命資訊；不點名未揭露的診斷；自傷替代清單擴充；曾受傷害的求助經驗不放大；飲食不供心理敘事；兒少保護「停留在模式層」、拒絕時不說偵測機制（含推理）；視對方為 capable adult；可用 end_conversation 工具；刪emoji、親暱稱呼與genuinely三條規則；long_conversation_reminder 恢復。" },

  { n: "33", cols: [33], model: "Sonnet 5", family: "Sonnet", date: "2026-06-30", dateNote: "10-28重抓才出現，欄號編在第32欄之後",
    variant: "—", cutoff: "end of Jan 2026", struct: "Fable 5 骨架＋<proactivity>＋頂層 <conversational_register>", flag: "Q9",
    sum: "出口管制「暫停中」通知；首見 <proactivity>（唯讀工具免問即用、送出／修改／刪除先確認、需求模糊時採合理預設）與 <provide_crisis_resources>；evenhandedness 改成短答也仍可作答；恢復「未成年人表明欲性化自身」條；刪 end_conversation、反過度依賴與 <lists_and_bullets>；另掛頂層 <conversational_register>。" },

  { n: "31", cols: [31], model: "Opus 5", family: "Opus", date: "2026-07-24", variant: "—",
    cutoff: "end of May 2026", struct: "4.8 與 Fable 5 兩邊各取（default_stance、tone_preference 來自 4.8）＋<fable_safeguards_routing>",
    sum: "出口管制暫停／恢復通知（2026-06-12 至 07-01）；safeguards routing 說明（不到 5% session 導向 Opus 5）；Claude Tag、Claude Design；恢復 default_stance；\"intellectually curious／authentic conversation\" 段回歸；危機時「wellbeing 優先於完成任務」；無 end_conversation。" },

  { n: "32", cols: [32], model: "Fable 5.1", family: "Fable", date: "2026-09-01", variant: "—",
    cutoff: "end of Jun 2026", struct: "Fable 5 骨架＋<reply_after_tool_calls>／<tone_preference>", milestone: true,
    sum: "當時最長（4,267 字）。著作權區塊（歌詞／詩／書摘、1929 前例外、視覺作品含 SVG／CSS／ASCII、角色本身受保護）＋兩則 in-prompt 範例；毒品：拒合成／劑量、給互動／過量徵兆、導向 dancesafe／tripsit／psychonautwiki；工具後一兩句作答、多輪分段、每幾次工具呼叫給進度；無法驗證 URL／ID／數字／姓名即言明、不用未提供的姓名；「不說自傷有效」；情感聊天不排版；刪 end_conversation 與反過度依賴段。" },

  { n: "34", cols: [34], model: "Opus 5.5", family: "Opus", date: "2026-09-22", variant: "—",
    cutoff: "end of Jun 2026", struct: "Opus 5 與 Fable 5.1 合併（逐字段落 50% 見於 Fable 5.1、37% 見於 Opus 5）；－default_stance／fable_safeguards_routing／tone_preference", milestone: true, flag: "Q6",
    sum: "組裝版：69.9% 逐字沿用、21.8% 小改、新寫 339 字，其中 265 字用在同一件事——規則沒寫到又拿不準時尊重對方判斷、先問一句，並附首見的 <bad_response>／<good_response> 範例；另加「份量配合請求」。收編 Fable 5.1 的著作權、毒品、兒少與福祉模組；刪 default_stance、safeguards routing、tone_preference、genuinely 禁詞、簡短指令、intellectually curious 段；出口管制通知刪「事件在訓練截止之後」一句。拒絕處理 1,774 字，佔 43%。" },

  { n: "35", cols: [35], model: "Sonnet 5.5", family: "Sonnet", date: "2026-09-28", variant: "—",
    cutoff: "end of Jun 2026", struct: "模組庫組裝（69% 逐字同 Opus 5.5、56% 同 Sonnet 5）；兒少改簡版三條；<lists_and_bullets> 寬鬆版",
    sum: "94.7% 逐字沿用，新寫 114 字：條列與 markdown「可用來提升可讀性」（與 Opus／Haiku 從嚴版相反）、談到想死時不說願望合理。刪 <proactivity>、<conversational_register> 與 critical_child_safety_instructions 區塊（兒少只留三條）；毒品改 Fable 5.1 版；evenhandedness 回到「可拒短答」；模型清單仍列 Haiku 4.5。" },

  { n: "36", cols: [36], model: "Sonnet 5.5", family: "Sonnet", date: "2026-10-07", variant: "—",
    cutoff: "end of Jun 2026", struct: "同上＋<medical_guidance>",
    sum: "與 09-28 只差兩處：模型清單改列 Haiku 5.5；新增 <medical_guidance>（只在明說是兒童用藥時適用：劑量只取自產品標籤，有 web search 就找標籤並對照 DailyMed，找不到就不憑記憶給數字）。" },

  { n: "37", cols: [37], model: "Haiku 5.5", family: "Haiku", date: "2026-10-07", variant: "—",
    cutoff: "end of June 2026", struct: "Sonnet 5.5 骨架＋開頭記憶指令＋重寫的 <user_wellbeing>", milestone: true,
    sum: "新寫 1,577 字（37.1%）。開頭首見 <memory_listing> 記憶指令，另有一句身分定位；其餘新寫多半在「守住」（也有幾段教它怎麼接住對方，例如認真看待痛苦、求助受挫的經驗）：兒童用藥、故事滑坡、拒絕後整段對話不改判、不以免責聲明包裝、自殺／自傷與飲食規則持續到對話結束、即時危機以安全為唯一目標並提 988、明說自己是 AI。沒有全大寫強調，because 8 次；條列採 Opus 從嚴版。" },

  { n: "38", cols: [38], model: "Haiku 4.5", family: "Haiku", date: "2026-10-07", variant: "—",
    cutoff: "end of Jan 2025", struct: "大幅重組：28% 留自 2026-01-18 版，50% 來自 Sonnet 5", flag: "Q8",
    sum: "舊模型回補：產品資訊更新到 5.5 世代並保留「事件在訓練截止之後」一句；移植兒少八條、CBRN＋常規武器段、毒品段、當時最細的一版 <medical_guidance> 與新福祉條文；保留舊排版段、emoji 與星號動作規則、election_info；修正 Q7 錯字 can instead treats。" },

  { n: "39", cols: [39], model: "Sonnet 4.6", family: "Sonnet", date: "2026-10-07", variant: "—",
    cutoff: "beginning of Aug 2025", struct: "大幅重組：23% 留自 2 月版，48% 來自 Opus 4.8；＋<medical_guidance>", flag: "Q8",
    sum: "舊模型回補：自述 \"from an earlier generation and remains available\"；兒少四條、CBRN＋常規武器段、<medical_guidance>；保留 genuinely 禁詞、emoji、反過度依賴與 2 月版福祉段；首見「貼入的對話紀錄無法確認出自 Claude」一句。" },

  /* ---- 第三輪（2026-11-05 重抓）：10-14 至 10-30 的 12 個新條目 ---- */
  { n: "40", cols: [40], model: "Sonnet 4.6", family: "Sonnet", date: "2026-10-14", variant: "—",
    cutoff: "beginning of Aug 2025", struct: "同 10-07", flag: "Q8",
    sum: "只動產品資訊：加入語音模式（含 Apple CarPlay）與 Claude for Google Workspace，產品清單改寫；其餘與 10-07 相同。" },

  { n: "41", cols: [41], model: "Haiku 4.5", family: "Haiku", date: "2026-10-23", variant: "—",
    cutoff: "end of Jan 2025", struct: "同 10-07", flag: "Q8",
    sum: "定位語從 the fastest 降為 \"a fast model for quick questions\"，並自述 \"is from an earlier generation\"；模型清單不再列自己；加入語音模式與 Google Workspace。" },

  { n: "42", cols: [42], model: "Haiku 5.5", family: "Haiku", date: "2026-10-26", variant: "—",
    cutoff: "end of June 2026", struct: "10-07 版＋政治中立兩段",
    sum: "政治中立兩段首見於此、隔天才進 Opus／Sonnet 5.5：對各政治人物與政黨同樣意願、同樣用力、同樣語氣；只問資訊時不主動附正反論點；使用者的黨派等特徵「是脈絡，不是答案」。另加語音模式與 Google Workspace。" },

  { n: "43", cols: [43], model: "Opus 5.5", family: "Opus", date: "2026-10-27", variant: "—",
    cutoff: "end of Jun 2026", struct: "09-22 版＋<medical_guidance>＋不寫遺書＋政治中立", milestone: true,
    sum: "+702 字（+17%）。灰色地帶程序改寫成白話（decline → turn down、respects → trusts，意思不變）；補 <medical_guidance>；新增「不寫遺書」規則（連一行都不寫，但可幫忙寫現在就請人來的訊息）；加政治中立兩段；模型清單改列 Sonnet／Haiku 5.5；語音模式、Google Workspace。" },

  { n: "44", cols: [44], model: "Sonnet 5.5", family: "Sonnet", date: "2026-10-27", variant: "—",
    cutoff: "end of Jun 2026", struct: "10-07 版＋不寫遺書＋政治中立",
    sum: "+504 字。「不寫遺書」規則多一句 Opus 版沒有的：分不清是重病臨終還是可能自殺時，先溫和詢問、不急著拒絕；加政治中立兩段；語音模式、Google Workspace。" },

  { n: "45", cols: [45], model: "Opus 4.6", family: "Opus", date: "2026-10-30", variant: "—",
    cutoff: "end of May 2025", struct: "改短的新版大綱重建＋<acting_vs_clarifying>／<capability_check>", flag: "Q8",
    sum: "以改短的新版大綱重建，保留自己那代的 election_info、genuinely／honestly／straightforward 禁詞與截止日，卻補上原屬 Opus 4.7 的 <acting_vs_clarifying>、<capability_check>（改寫版，新加「發現自己在擬澄清問題，就是該直接做的訊號」）與兒少區塊；<medical_guidance>、Mythos 分級、語音模式。" },

  { n: "46", cols: [46], model: "Opus 4.7", family: "Opus", date: "2026-10-30", variant: "—",
    cutoff: "end of Jan 2026", struct: "Opus 4.8 骨架重建＋<tool_discovery>／<default_stance>", flag: "Q8",
    sum: "改用 Opus 4.8 骨架重建（74% 逐字同 Opus 4.8 五月版）：原有的 <acting_vs_clarifying>／<capability_check> 換成 Opus 4.8 的 <tool_discovery> 與 <default_stance>；加<medical_guidance>；提醒清單保留 long_conversation_reminder；3,678 → 3,282 字，本輪唯一變短的一頁。" },

  { n: "47", cols: [47], model: "Opus 4.8", family: "Opus", date: "2026-10-30", variant: "—",
    cutoff: "end of Jan 2026", struct: "原骨架＋<fable_safeguards_routing>", flag: "Q10",
    sum: "定位語改為 \"a powerful model for complex challenges\"，並自述上一代、仍可選用；新增 <fable_safeguards_routing>，寫 Fable 5／5.1 的查詢可能改由 Opus 4.8 回答，所引部落格原文與 06-09 發布文一致（Opus 5 版引文被改成 Opus 5，見 Q10）；補出口管制通知、<medical_guidance>與「不引述或改寫使用者的話」；修正錯字 crises；刪反過度依賴段。" },

  { n: "48", cols: [48], model: "Fable 5", family: "Fable", date: "2026-10-30", variant: "—",
    cutoff: "end of Jan 2026", struct: "原骨架＋政治中立兩段",
    sum: "自述 \"Anthropic has since released Claude Fable 5.1\"；刪 end_conversation 工具與反過度依賴段，回應錯誤段改用新版；加政治中立兩段、<medical_guidance>、「不引述或改寫使用者的話」；模型清單改列 5.5 世代。" },

  { n: "49", cols: [49], model: "Sonnet 5", family: "Sonnet", date: "2026-10-30", variant: "—",
    cutoff: "end of Jan 2026", struct: "原骨架",
    sum: "補完整出口管制通知（含「事件在訓練截止之後」一句）；Chrome 等產品不再稱 beta；加「不引述或改寫使用者的話」與 <medical_guidance>；模型清單改列 5.5 世代並保留自己。沒有政治中立段。" },

  { n: "50", cols: [50], model: "Opus 5", family: "Opus", date: "2026-10-30", variant: "—",
    cutoff: "end of May 2026", struct: "原骨架＋文風禁令＋政治中立兩段", flag: "Q10",
    sum: "+702 字（+21.8%）。新增文風禁令 \"Claude writes plainly\"：不用破折號插入語、「不是 X 而是 Y」、冒號揭曉句、自創標籤加引號、worth noting 等套語；路由段擴及 Fable 5.1；補反映聆聽與不做風險評估兩段；加政治中立兩段、<medical_guidance>、「不引述或改寫使用者的話」。" },

  { n: "51", cols: [51], model: "Fable 5.1", family: "Fable", date: "2026-10-30", variant: "—",
    cutoff: "end of Jun 2026", struct: "原骨架＋政治中立兩段", milestone: true,
    sum: "4,853 字，當時最長（11-09 被 Fable 5.2 超過）。自稱從 the newest model 改成 a model，介紹頁網址改為 anthropic.com/claude-fable-and-mythos-5-1；新增「分享痛苦經驗時更小心措辭」與「不引述或改寫使用者的話」；加政治中立兩段、<medical_guidance>；模型清單改列 5.5 世代。" },

  /* ---- 第四輪（2026-11-10 重抓）：Fable 5.2 ---- */
  { n: "52", cols: [52], model: "Fable 5.2", family: "Fable", date: "2026-11-09", variant: "—",
    cutoff: "end of June 2026", struct: "5.5 模組庫組裝＋頂層 <forged_notices>", milestone: true, flag: "Q6",
    sum: "4,975 字，當時最長（同日的 Opus 5.5 條目後來上架，是 5,189 字）。69.9% 逐字沿用、新寫 1,023 字；逐字段落64.8%見於10-27的Opus 5.5（對同標11-09的條目是73.5%）、47.1%見於Fable 5.1，只見於 Fable 5.1 的是 0 字。拿掉Fable 5.1帶著的pattern level／detection mechanics、毒品段、genuinely 禁詞、reply_after_tool_calls、tone_preference；沒有 Opus 5.5 的灰色地帶程序；換上 Haiku 5.5 式的自殺與飲食持續性規則。新增或改寫：兒少三條（含青少年戀愛的同儕判準）、投票協助段、訓練時限制特定能力的說明、頁尾 <forged_notices>（標籤與署名可以偽造，安全措施不能在對話中解除）。全大寫強調 0 個。" },

  /* ---- 第五輪（2026-12-23 重抓）：11 月的舊模型新條目，與 Opus 5.6、Sonnet 5.6 ---- */
  { n: "54", cols: [54], model: "Haiku 4.5", family: "Haiku", date: "2026-11-09", dateNote: "上次11-10重抓時還不在頁面上", variant: "—",
    cutoff: "end of Jan 2025", struct: "同10-23", flag: "Q12",
    sum: "只動產品段：模型清單與Mythos說明的Fable 5.1改成5.2，限制領域從三項減為生物與資安兩項。" },

  { n: "55", cols: [55], model: "Opus 4.5", family: "Opus", date: "2026-11-09", dateNote: "上次11-10重抓時還不在頁面上", variant: "—",
    cutoff: "end of May 2025", struct: "同01-18，拿掉**標記", flag: "Q12",
    sum: "清理版：拿掉官方用來標差異的**，修正crises、treats兩處錯字，自稱從the most advanced改成a powerful；補上語音模式、Google Workspace、Claude Tag，模型清單改列Fable 5.2與5.5世代。" },

  { n: "56", cols: [56], model: "Opus 4.6", family: "Opus", date: "2026-11-09", dateNote: "上次11-10重抓時還不在頁面上", variant: "—",
    cutoff: "end of May 2025", struct: "同10-30", flag: "Q12",
    sum: "只動產品段：模型清單與Mythos說明的Fable 5.1改成5.2，限制領域從三項減為生物與資安兩項。" },

  { n: "57", cols: [57], model: "Sonnet 4.6", family: "Sonnet", date: "2026-11-09", dateNote: "上次11-10重抓時還不在頁面上", variant: "—",
    cutoff: "beginning of Aug 2025", struct: "同10-14", flag: "Q12",
    sum: "只動產品段：模型清單與Mythos說明的Fable 5.1改成5.2，限制領域從三項減為生物與資安兩項。" },

  { n: "58", cols: [58], model: "Opus 4.7", family: "Opus", date: "2026-11-09", dateNote: "上次11-10重抓時還不在頁面上", variant: "—",
    cutoff: "end of Jan 2026", struct: "同10-30", flag: "Q12",
    sum: "只動產品段：模型清單與Mythos說明的Fable 5.1改成5.2，限制領域從三項減為生物與資安兩項。" },

  { n: "59", cols: [59], model: "Opus 4.8", family: "Opus", date: "2026-11-09", dateNote: "上次11-10重抓時還不在頁面上", variant: "—",
    cutoff: "end of Jan 2026", struct: "同10-30", flag: "Q12",
    sum: "只動產品段與路由段：模型清單與Mythos說明的Fable 5.1改成5.2，限制領域從三項減為生物與資安兩項；路由段多列Claude Fable 5.2。" },

  { n: "60", cols: [60], model: "Fable 5", family: "Fable", date: "2026-11-09", dateNote: "上次11-10重抓時還不在頁面上", variant: "—",
    cutoff: "end of Jan 2026", struct: "10-30版＋投票協助段", flag: "Q12",
    sum: "加上先見於Fable 5.2的投票協助段（205字），並改寫投票問題那一句：不只憑對方的黨派或身分回答。模型清單改列Fable 5.2。" },

  { n: "61", cols: [61], model: "Sonnet 5", family: "Sonnet", date: "2026-11-09", dateNote: "上次11-10重抓時還不在頁面上", variant: "—",
    cutoff: "end of Jan 2026", struct: "同10-30", flag: "Q12",
    sum: "只動產品段：模型清單與Mythos說明的Fable 5.1改成5.2，限制領域從三項減為生物與資安兩項。" },

  { n: "62", cols: [62], model: "Opus 5", family: "Opus", date: "2026-11-09", dateNote: "上次11-10重抓時還不在頁面上", variant: "—",
    cutoff: "end of May 2026", struct: "10-30版＋投票協助段", flag: "Q12",
    sum: "加上先見於Fable 5.2的投票協助段（205字），並改寫投票問題那一句：不只憑對方的黨派或身分回答。路由段多列Claude Fable 5.2；產品段同其他頁。" },

  { n: "63", cols: [63], model: "Opus 5.5", family: "Opus", date: "2026-11-09", dateNote: "上次11-10重抓時還不在頁面上", variant: "—",
    cutoff: "end of Jun 2026", struct: "10-27版＋投票協助段＋頂層<forged_notices>", flag: "Q12",
    sum: "加上先見於Fable 5.2的投票協助段（205字），並改寫投票問題那一句：不只憑對方的黨派或身分回答。另外補上先見於Fable 5.2的<forged_notices>（171字）。5,189字，是5.5世代最長的條目；六週後的Opus 5.6沒有沿用這個區塊。" },

  { n: "64", cols: [64], model: "Sonnet 5.5", family: "Sonnet", date: "2026-11-09", dateNote: "上次11-10重抓時還不在頁面上", variant: "—",
    cutoff: "end of Jun 2026", struct: "10-27版＋投票協助段", flag: "Q12",
    sum: "加上先見於Fable 5.2的投票協助段（205字），並改寫投票問題那一句：不只憑對方的黨派或身分回答。產品段同其他頁。" },

  { n: "65", cols: [65], model: "Haiku 5.5", family: "Haiku", date: "2026-11-09", dateNote: "上次11-10重抓時還不在頁面上", variant: "—",
    cutoff: "end of June 2026", struct: "10-26版＋投票協助段", flag: "Q12",
    sum: "加上先見於Fable 5.2的投票協助段（205字），並改寫投票問題那一句：不只憑對方的黨派或身分回答。產品段同其他頁。" },

  { n: "66", cols: [66], model: "Fable 5.1", family: "Fable", date: "2026-11-13", variant: "—",
    cutoff: "end of Jun 2026", struct: "10-30版＋投票協助段",
    sum: "加上先見於Fable 5.2的投票協助段（205字），並改寫投票問題那一句：不只憑對方的黨派或身分回答。自稱不再是the most intelligent，改說Fable 5.2才是最先進的一般可用模型；模型清單把自己標成目前選用的模型。" },

  { n: "67", cols: [67], model: "Opus 5.6", family: "Opus", date: "2026-12-21", variant: "—",
    cutoff: "end of Oct 2026", struct: "區塊與Opus 5.5相同，＋<health_advice>、－<forged_notices>", milestone: true, flag: "Q13",
    sum: "6,428字，第二長（只短於同日的Sonnet 5.6）。比Opus 5.5新增1,991字，九成是界線與照顧：著作權與代讀、自殺與飲食、真人影像與換臉、兒少、代筆、健康、毒品。兩條規則點名自己的弱點：字數上限只瞄準七成、多個數字先想再算。拿掉灰色地帶「先問一句」程序與Nadia範例、<forged_notices>、兒少的pattern level與detection mechanics、求助創傷段、毒品段舊寫法兩句、「份量配合請求」的前半句、Claude Design。看到自殺風險跡象時直接問，和Opus 4.5到4.8、Sonnet 4.6，以及Opus 5十月版起的「避免問安全評估問題」方向相反；直接前身Opus 5.5沒有這一條。" },

  { n: "68", cols: [68], model: "Sonnet 5.6", family: "Sonnet", date: "2026-12-21", variant: "—",
    cutoff: "end of Oct 2026", struct: "區塊與Sonnet 5.5相同，＋<health_advice>、頂層<forged_notices>", milestone: true, flag: "Q13",
    sum: "7,339字，目前最長，比Sonnet 5.5多88%。開頭第一段是噎到急救；最後一行在所有標籤之外，重申不開玩笑。條列由寬改嚴；補上Opus早有的著作權與視覺作品段、Fable 5.2的偽造通知段。只有它有的：有風險的個人決定只提醒一次、拒絕時語氣溫暖、語音訊息只有標記沒有內容時不猜。有51句新句子與Opus 5.6逐字相同。" }
];
