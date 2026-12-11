# 每日研究简报更新指南

## 双插件检索规则（2026-12-11起，检索渠道方面优先于所有旧规则）

- 每日博士论文专题及三个研究构想均须尝试使用 Sider Scholar 和 Consensus 两个插件进行实际文献发现；保留 Google Scholar、NBER、SSRN、arXiv、出版方官网及官方 RSS 原有渠道。本节取代旧规则中“不使用 Sider Scholar”及仅限四库的限制。
- Sider Scholar：使用 Google Scholar 和 OpenAlex 接口进行关键词、作者、期刊、日期及引用量检索，arXiv 可使用原生接口。OpenAlex 引用数须标明实际来源，不冒称 Google Scholar 引用数。
- Consensus：逐一对博士专题及三个研究构想进行语义检索，发现直接相关实证研究、理论机制及相邻证据。不得将生成的综合结论冒充论文原始摘要。
- 合并两插件及原有渠道候选，按 DOI、规范化英文题名、预印本 ID 及版本别名去重；优先直接相关性、期刊质量和时效性，不按插件分配入选配额。正式论文维持 JCR SSCI/SCI/SCIE Q1/Q2 优先、Q3/Q4 次之、ESCI 再次的既有规则。JCR 分区独立核验，不以 SJR 或插件等级替代。
- 传播学顶刊与综合顶刊仍以出版方官方目录及既定轮换为主，两插件用于补充和核验；预印本维持现行主题配额及 arXiv/SSRN/NBER 范围，按公开或修订日期选择，SSRN/NBER 优先官方来源。
- 每次运行在 themeSearches、verificationLog 或现有兼容字段中如实记录插件名称、可确认的底层数据库、实际检索式、日期、状态及核验渠道。若任一插件不可用或失败，记录原因并使用另一插件和原有合法渠道继续；两者均不可用须明确说明降级，不伪造调用、引用数、摘要或结果。
- 英文原题及英文摘要核验与许可、永久历史去重、schemaVersion:7、compact-ideas-v1、栏目配额、轮换、发布验证及既有用户设置均保持不变。

## 精简专题版规则（2026-11-16起，优先级最高）

本节取代下文关于schemaVersion:6、四栏目、culture/sycophancy/methods三主题、博士专题5至8篇和长篇逐项解读的旧规则。历史简报不改写；新简报使用schemaVersion:7与compact-ideas-v1布局。

- 页面采用单页阅读顺序。博士论文《从被看见到被接收》专题置顶，每期精选2篇；随后依次为“甲亢哥访华”“X自动翻译”“使用AI提升还是降低幸福感”三个研究构想，每个构想精选2篇；再显示传播学顶刊推荐与综合顶刊推荐。删除“其他研究”及“传播学与社会科学”栏目，不再追踪sycophancy专题。
- 三个研究构想分别保存为ishow-speed、x-translation、ai-wellbeing。优先纳入直接研究；没有足够直接研究时可以选机制高度相邻且可核验的论文，但必须明确邻接性质，不为凑数冒充直接证据。
- 传播学顶刊继续按reading-plan轮换并尽可能核对完整一期。目录中的研究论文不论是本期新推荐还是历史已推荐，都须显示可核验的中文摘要或内容摘要，不能只列标题。非研究条目可只标明类型。
- 综合顶刊继续按既定期刊轮换，每期最多1篇。博士专题、三个构想及综合顶刊在全站永久历史中统一去重。
- 页面每篇只显示来源、题录、中文摘要、原文或DOI链接及收藏入口。不要展开理论机制、研究设计、假设、操纵、测量、局限或其他长解读；后台遗留字段可兼容历史数据，但新简报不要求生成。
- 新简报的目标总量通常为9篇：博士专题2篇，三个构想共6篇，综合顶刊1篇。传播学完整目录不重复登记已推荐论文；当天若有未推荐研究论文，可按目录规则登记并据实增加总量。
- 2026-11-19起新增独立“Preprints · arXiv / SSRN / NBER”栏目。博士论文及三个研究构想各选1篇，共4篇；仅限arXiv、SSRN、NBER，必须标明尚未完成期刊同行评审，不与正式论文混排，也不适用JCR分区。每个主题先满足直接相关，再按首次公开或最近修订日期倒序选择最新且未重复的一篇；若没有合格候选则明确缺额，不用泛相关旧稿凑数。页面显示公开或修订日期。
- 正式论文的来源优先级为SSCI或SCI/SCIE的JCR Q1/Q2，其次JCR Q3/Q4，再次ESCI，最后才是其他正式同行评审期刊或高质量同行评审会议。不得用SJR或中科院分区替代JCR分区。降级使用时须在页面明确来源层级与原因。
- 发布前仍须重建永久历史并运行validate.py及必要的Python、Node检查；发布后确认Actions Pages成功且线上页面实际显示非空内容。

### 英文摘要与历史重置（2026-11-17起）

- 新简报只显示论文英文原题和英文摘要，不再制作或展示中文标题、中文摘要。优先使用出版方或作者提供且许可允许转载的英文原始摘要；无法确认转载许可时，提供忠实的英文摘要性概述并明确来源，不把改写内容冒充逐字原始摘要。
- 2026-11-17执行一次历史重置：删除2026-11-15及以前的简报归档，并从当前公开index重新生成recommended.json。重置后重新开始推荐和永久去重，不恢复已删除旧记录。

## 访问受限时的降级规则（2026-11-01确认）

本节优先于上文涉及Google Scholar硬门槛、整期完整性与综合顶刊替补的旧限制。适用于2026-11-01及之后的新生成或显式重新生成简报，不改写已发布历史。禁止绕过验证码、Cloudflare或反爬验证，不更换身份规避限制，不索取密码。受阻不等于没有相关研究，优先使用合法可访问的官方页面、官方RSS及公开权威元数据。

- 传播学与社会科学：Scholar可用时仍先主题检索、后筛期刊并按实际引用量排序。Scholar受阻时可直接使用出版方官网和官方RSS按主题发现论文，优先传播学，保留原有SSCI与传播学77刊Q1/Q2范围。改用sortBy:relevance-quality-date，按相关性、期刊质量及首次发表时间综合选取，不冒称引用排名。每篇discoverySource记录实际来源，citationStatus:unverified，citationNote明确“本次Google Scholar引用次数未核验”；未知次数及对应来源字段不填，不记0。已核验的历史次数若需展示须明确日期，不用于本次排序。
- 其他研究：最新3篇及三库覆盖规则不变。高被引2篇无法取得实际Scholar次数时，保留selectionBucket:cited身份以兼容历史，桶label改为“重要研究精选”，sortBy:relevance-quality，按质量和相关性选取NBER、SSRN、arXiv剩余候选。明确“不按引用量排名”，逐篇记录selectionReason、citationStatus:unverified与citationNote，不伪造引用数或使用替代指标。
- 上述每个降级组或桶保存accessFallback:{reason,channel,checkedAt}，均为非空文本；reason必须记录实际失败而非计划，channel列实际执行渠道，checkedAt为实际核验日期。保留themeSearches、verificationLog、searchNote及sortDescription，实际渠道可超出旧四库限制，但原始searchPlatforms仍描述常规主题四库，扩展渠道据实单列。仅访问失败不直接导致整栏为空；仍须相关、可核验且未推荐，不足则如实缺额。
- 传播学顶刊仍按当天轮换七刊，不偷换期刊。官方完整目录不可得时可以推荐已核验、未推荐的新在线论文，collection.complete:false并标注“部分目录”，toc只列已核验范围，不冒称整期。使用官方RSS或其他官方目录时记录实际URL、核验日期与范围。target等于已核验的新研究数，不推进整期完成游标。
- 综合顶刊：先查当天轮到的一本，仅在访问受阻时，按既定六刊循环顺序尝试其后期刊，选首本可核验且有合格未推荐论文的期刊。无候选与访问失败分别记录，不扩大名单，不因替补重置或推进日历轮换。group.rotationJournalId保留当天计划期刊，实际论文期刊存selectedJournalId；发生替补时保存rotationFallback:{reason,checkedAt,attempts}，attempts按顺序列journalId、status（blocked/no-candidate/selected）、reason，包含原期刊及直到选中的全部尝试，status:selected须为最后一项。无可用合格候选仍可留空并说明。
- 页面须直接显示降级原因、实际排序、引用未核验提示与替补期刊，不只把状态存在未渲染字段中。永久去重、题录和内容核验、同行评审、摘要许可、博士专题规则及用户设置均不放宽。


2026-10-16起执行以下规则，Asia/Shanghai上午10点开始，完成后发布。历史schemaVersion:5简报不改写；新简报schemaVersion:6。

## 博士论文追踪整合（2026-10-20起）

《从被看见到被接收》作为culture重点，保留一般四栏目、其他主题与配额，一次运行一次发布。优先核对上次运行后的同行评审正式在线研究，不足向近两年扩展，较早高相关论文明确标补充。区分理解、好感、人物认同与传播意向；Schwartz价值契合不能等同道德评价、形象契合或文化接近。另追踪文化内外群体调节、本国相似神话人物类比、熟悉性、图式和加工流畅性。无法核验直接研究时不能声称该方向无人研究。

专题软目标5至8篇，不改变栏目配额。优先放现有合格栏，其余可放dissertation.papers，允许直接检索出版方和权威学术索引，但仅选同行评审、published或online-first期刊论文。原有主题期刊栏仍坚持77刊SSCI Q1/Q2及真实Google Scholar引用数，不因专题放宽。dissertation.selectedPapers保存本期全部精选的DOI引用，topPapers保存最多3个唯一DOI及理由；完整解读只出现一次，其他位置只链接。

每篇精选保存apaCitation、peerReviewed:true、peerReviewSource、publicationType:journal、publicationStatus、日期来源与精度，以及hypothesisImplication、manipulationImplication、measurementImplication。后面三项在页面明确标为简报推论，不能当作原论文发现。每日清楚展示3篇精读选择；不足时解释。dissertation同时保存timeRange、selectionNote、historyCoverage，不足5篇附shortfallReason。相关字段必须实际渲染，收藏导入和永久登记兼容，papers_in包括专题正文，但不登记引用。

运行前核对网站永久历史、可访问既往对话、博士论文阅读与补充清单，按DOI、规范化题名和已核验版本别名统一去重。完整对话不可访问时明确覆盖范围，不能声称完全去重；不上传私人清单、笔记或凭证。用户显式关键词和未来设置继续保留，存在冲突在当期说明。

## 读取与设置

必须读取main最新UPDATE_GUIDE.md、site/data/reading-plan.json、rotation-state.json、core-papers.json、search-settings.json、journals.json、index.json、recommended.json。保留未来设置、收藏与永久历史。search-settings的once只当天生效，ongoing从生效日起持续；适用项按effectiveDate、savedAt、requestNumber降序选择，否则defaults。

三个研究主题：culture（跨文化接收、价值观契合、人物认同、神话人物类比）、sycophancy（AI价值谄媚、人机互动、新闻消费）、methods（因果识别、面板、时间序列、文本测量）。不设新闻与leader注意力主题。默认三个主题都启用；有效设置含topicIds时只启用该列表。有效用户请求的themeKeywords、journalKeywords用于culture或单主题覆盖；没有有效用户请求时，以保存defaults为基础，并补充reading-plan的culture主题式追踪价值观契合和神话类比。三个主题同时启用时，其余主题采用reading-plan中的query。表单单主题设置时两个关键词字段覆盖该主题。分别记录实际执行式与topicIds，不把计划检索冒称已执行。每日篇数是栏目合计，不是每个主题各一份；质量和相关性优先，不为主题配额凑数。

## 四个栏目

groups依次crossdisciplinary、journals、communication-issue、general-science。前两栏使用关键词；后两栏不使用关键词，直接查看出版方最新在线内容。

### 其他研究：5篇

target:5，sortBy:split。selectionBuckets为latest（target:3、sortBy:publicationDate）和cited（target:2、sortBy:citationCount），papers先latest后cited。

最新3篇分别来自NBER、SSRN、arXiv各1篇，按首次公开日期降序。保存publicationDate、publicationDatePrecision、publicationDateSource；不把修订日当首发，不虚构日期。sourceCoverage含每库included/unavailable和原因。某库受阻或没有合格未推荐论文，才由其他两库补足，并用latestSourceExceptions说明原因。最新优先lookbackDays，不足可扩展但须说明。

高被引2篇从三库剩余合格候选选取，以Google Scholar实际网页引用次数降序；保存citationCount、citationSource:Google Scholar、citationSourceUrl、citationCheckedAt。不能用下载、浏览、OpenAlex或平台排名替代，未知不记0。不声称穷尽全库最高引用。

### 传播学与社会科学：5篇

target:5，sortBy:citationCount。Google Scholar先主题检索再筛期刊，优先传播学。先穷尽本轮已核验的相关传播学候选，不足5才补其他SSCI社会科学；journalPriorityNote解释补充与候选范围，最终按实际引用数降序。排除ESCI与未确认当前收录项。传播学匹配上传表77种SSCI Q1/Q2，保存discipline:communication、journalName、journalEdition:SSCI、indexSource、jifQuartile、quartileSource；其他社会科学另核验SSCI。JIF不是中科院分区，未知指标年份不猜测。

### 传播学顶刊推荐：完整一期

unit:issue，sortBy:issue，不使用主题关键词，不因与个人课题无关而漏掉研究论文。按reading-plan的七刊顺序每天轮换一本，从2026-10-16的Journal of Communication开始，以当地日历日差取模，使用scripts/reading_plan.rotation；失败也不偷换当天轮到的期刊。

Online First / Advance Articles单独视为一期：抓取当次可访问在线列表的完整目录和核验日期，优先推荐该刊所有新在线、未推荐研究论文与综述。首次访问应覆盖整个在线集合，不能只拿第一页冒充整期；分页或访问不全时collection.complete:false并明确缺失，不提前推进完成游标。无新在线论文时，从最新尚未完整推荐的正式卷期向前推荐一期。每刊分别保存正式卷期完成进度，在线集合用日期快照，不能固定数量截断。

group.collection含journalId、journalName、kind:online-first或issue、title、url、checkedAt、complete，以及toc数组。toc每条含title、url、articleType、status:new或previously-recommended或non-research，已推荐项附recommendedDate和reviewUrl。目录列所有条目，社论、书评、勘误注明类型但无需研究解读；papers只含未推荐的研究论文和综述，其target等于当次未推荐研究论文数。曾在其他栏目推荐的论文只在目录标记并链接旧解读，不再次放入papers或重复登记。每篇新研究提供标准摘要及中文解读。无卷期连续出版期刊可将出版方最新在线集合视为一期，说明范围。

### 综合顶刊推荐：1篇

target:1，sortBy:publicationDate。不使用关键词，按PNAS、Nature、Science、Science Advances、Scientific Data、Nature Communications六刊每天轮换，2026-10-16从PNAS开始。仅选轮到期刊最新在线发表且未推荐的社会科学原始研究、研究综述或社会科学数据论文，Online First即可，不等正式卷期；不是推荐完整一期。社会科学归属依据研究问题、分析对象与主要结论判断，期刊栏目标签只作线索。归属不明确但可能相关的跨学科研究可以推荐，不因无法确定学科而排除，交由用户判断；保存socialScienceAssessment:uncertain和socialScienceReason说明可能相关之处与不确定原因，category明确显示“综合顶刊 · 学科归属待判断”，limitations同样说明。确认归属则socialScienceAssessment:confirmed并给依据。此不确定性许可不改变论文题录、内容核验和历史去重要求，也不取消主题期刊栏的SSCI/ESCI限制。明确属于纯自然科学或纯技术性能、没有人类行为或社会问题关联的论文仍不纳入。Scientific Data允许相关Data Descriptor。无合格候选时留空并解释，不擅自扩充或替换轮换名单。保存group.rotationJournalId、每篇首次在线日期与来源。

## 内容、检索与去重

主题检索渠道遵循文首双插件检索规则；原有Google Scholar、NBER、SSRN、arXiv继续保留，不使用WoS作为直接检索渠道。后两栏允许直接浏览上述指定期刊出版方目录和文章，不能套用旧四库限制而跳过。themeSearches分别列各主题各平台实际式、渠道、时间、状态；periodicalChecks分别列两类期刊浏览的目录URL、范围、状态；verificationLog单列逐篇身份、摘要、全文、引用核验。域名公开网页检索不得冒称站内高级检索。访问失败如实说明，不绕验证、不索取密码。

按DOI、arXiv ID、规范化题名和已核验identityAliases对recommended.json永久历史及本期所有papers去重，跨栏目、跨平台、修订版与正式版本均不重复。toc中的已推荐目录引用不是新推荐，rebuild_registry只登记papers。历史永久追加，即使旧简报移出index也不删除；2026-10-03测试不计入历史，此规则不意味着清空任何正式简报。

原文完整摘要只有逐字核验且许可允许时abstractMode:full并保存originalAbstract、abstractLicense；否则unavailable、原文为空、附原因与abstractSource。abstractZh原创。理论、数据、方法、结果尽量详细，样本、时期、单位、变量、识别、效应及局限具体；未知注明，读正文关键部分才标全文核验。不为凑数牺牲相关性，任何缺额或整期不完整写shortfallReason。

所有新papers额外保存topicIds数组（无关联可为空）、readingUse（用途）、researchConnection（支持、挑战或补充哪个判断及其边界）、readingPriority:high/normal/reference及priorityReason。用途可为理论框架、假设推导、变量测量、研究设计、结果讨论、背景阅读。期刊通读栏目不强行关联个人课题。

## 核心文献与每周整理

浏览器收藏支持待读、已读、准备引用、不相关，备注和核心文献标记。浏览器本地数据不能直接用于远端检索。用户通过“提交核心文献追踪”生成GitHub Issue后，只有所有者提交且工作流写入core-papers.json才进入每日任务；未提交的私人收藏不视为已同步。

读取core-papers所有请求，按DOI/题名合并核心文献，追踪其参考文献与后续引用，记录coreTracking数组：coreTitle、direction:references/citations、checkedAt、channel、status、findings。每条finding有title、url、relation、evidenceUrl及证据；不能只凭主题相近宣称引用关系。核心文献本身历史不受改动；新发现论文如符合两主题栏资格可进入对应栏目并去重。不合格或已推荐仅以关系链接展示，不重复解读。没有核心文献就明确显示待用户提交，不虚构跟踪成功。

每个当地周五在当天简报写weeklyReview：weekStart、weekEnd、topPapers（最多3条title/url/reason）、designImplications、literatureUses、openQuestions，基于最近7天已发布文献，说明选读理由、设计影响、综述位置及矛盾。网站每日也提供最近7天回顾目录，但不能把自动汇总冒称编辑完成的周评。无需额外创建定时任务。

## 数据验证和发布

schemaVersion:6；historyPolicy:exclude-recommended；journalPolicy:ssci-communication-q1-q2-and-social-science；searchPlatforms依次四库（仅主题渠道）。新增期刊渠道保存periodicalChecks。保留全部题录与摘要字段。轮换完成后同提交更新rotation-state.json，失败与不完整不能推进完成状态。

运行rebuild_registry.py永久追加，validate.py及相关Python/Node测试。基于最新main原子提交简报、index、recommended和rotation-state，非强制更新；并发重新合并，不覆盖用户关键词、核心文献或历史。保留历史schema5格式兼容。确认数量、排序、来源和Actions Pages部署成功，再报告实际网站状态。不发邮件、外部消息或写凭证。

