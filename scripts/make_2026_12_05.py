import json
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "site/data"
date = "2026-12-05"


def paper(title, authors, venue, source, url, doi, topic, abstract, category, **extra):
    item = {
        "title": title, "titleZh": "Not displayed", "authors": authors, "year": 2026,
        "venue": venue, "source": source, "category": category,
        "evidence": "Publisher or authoritative scholarly-index record verified",
        "takeaway": abstract, "theory": "See the linked article.", "data": "See the linked article.",
        "method": "See the linked article.", "results": abstract,
        "relevance": "Direct or explicitly labeled adjacent evidence under the strict topic hierarchy.",
        "limitations": "See the linked source for design-specific limitations.",
        "url": url, "doi": doi, "topicIds": [topic] if topic else [], "abstractMode": "summary",
        "originalAbstract": "", "abstractEn": abstract, "abstractSource": url,
        "abstractUnavailableReason": "English summary based on the publisher or repository abstract; no verbatim republication is claimed.",
        "readingPriority": "normal", "priorityReason": "Strict relevance and quality screening.",
        "readingUse": "Compact evidence briefing.", "researchConnection": "Relevant to the named research idea or journal rotation.",
        "publicationType": "journal", "peerReviewed": True, "publicationStatus": "published",
    }
    item.update(extra)
    return item


ai_abstract = (
    "Rapid workplace integration of artificial intelligence (AI) is reshaping work practices and challenging employees’ self-efficacy and well-being. "
    "This mixed-methods study examines these experiences using national survey data (N = 2109) and qualitative interviews (N = 54) with Finnish workers. "
    "Frequent AI use, AI-induced identity threat, and organizational AI deployment are associated with higher AI strain, whereas AI self-efficacy relates to frequent use, positive AI attitudes, and subjective well-being. "
    "Identity threat moderated several of these associations, highlighting the role of professional identity in AI-related experiences. "
    "Analysis drawing on Greimas’ semiotic modalities (must, can, know, and want) explains how these patterns are interpreted and negotiated in practice, revealing tensions between perceived self-efficacy and pressures to integrate AI. "
    "AI use was often described as voluntary. However, participants anticipated increasing competence demands and responsibility. "
    "The findings emphasize the need for organizational strategies that address identity-related challenges and support employee well-being in AI-driven work transformations."
)

ai_paper = paper(
    "Stress and self-efficacy under artificial intelligence disruption: A mixed-methods study on the usage of artificial intelligence among Finnish workers",
    "Atte Oksanen, Teo Keipi, Moona Heiskari, and Iina Savolainen",
    "New Media & Society, OnlineFirst", "SAGE Journals",
    "https://doi.org/10.1177/14614448261488700", "10.1177/14614448261488700", "ai-wellbeing",
    ai_abstract, "Formal article · direct workplace-AI evidence · SSCI JCR Q1",
    publicationDate="2026-10-15", publicationDateSource="SAGE article page and Tampere University research portal",
    journalEdition="SSCI", jifQuartile="Q1",
    indexSource="Configured JCR journal list supplied by the user",
    quartileSource="Configured JCR journal list supplied by the user; metric year not inferred",
    abstractMode="full", originalAbstract=ai_abstract,
    abstractLicense="CC BY; final published version and licence verified in the Tampere University research portal.",
    abstractUnavailableReason="", tierNote="Tier 1: SSCI JCR Q1; no downgrade used.",
)

preprint = paper(
    "Human-Centered Conversational AI: Effects of Anthropomorphism and Conversational Intelligence on User Well-Being",
    "Bao Lam Quoc, Tham Thi Hong Trinh, Thuy Thanh Thi Le, Huyen Thu Le Nguyen, Vy Phan Khanh Tran, and Quynh Phuong Pham",
    "SSRN Working Paper 7437701", "SSRN", "https://ssrn.com/abstract=7437701", "", "ai-wellbeing",
    "This working paper studies how anthropomorphism in enterprise conversational AI relates to employees’ psychological well-being through self-disclosure, with conversational intelligence treated as a boundary condition. Data from 624 employees are analyzed using partial least squares structural equation modeling and an artificial neural network. The reported results link anthropomorphic cues to greater self-disclosure and higher psychological well-being, while indicating that the benefit depends on the quality of the interaction rather than anthropomorphism alone. The design is directly situated in enterprise information systems, but the manuscript has not completed journal peer review.",
    "Preprint · workplace AI and well-being · not peer reviewed",
    publicationType="preprint", peerReviewed=False, publicationStatus="working-paper",
    publicationDate="2026-09-09", publicationDateSource="SSRN record; first posted 2026-09-09",
    ssrnId="7437701", tierNote="Direct enterprise-AI mechanism; journal peer review not completed.",
)

hcr_new = [
    paper(
        "Divergent outlooks: how social optimism relates to news consumption",
        "Keren Tenenboim-Weinblatt et al.", "Human Communication Research, Advance Access, hqag005", "Oxford Academic",
        "https://doi.org/10.1093/hcr/hqag005", "10.1093/hcr/hqag005", None,
        "Panel surveys conducted during the 2022 French presidential election and the Israel–Hamas war are analyzed with multilevel growth models to relate overall and outlet-specific news exposure to levels and trajectories of social optimism. Overall news exposure is not associated with lower optimism. Mainstream and right-wing alternative television use show opposing associations that correspond to the outlets’ alignment with governing power, and war-related projections in Israel diverge over time. The study treats news use as politically contingent rather than uniformly optimism-reducing.",
        "Communication top journal · new Advance Access research article",
        publicationDate="2026-12-03", publicationDateSource="Oxford Academic Advance Access",
        journalEdition="SSCI", jifQuartile="Q1", indexSource="Configured JCR journal list supplied by the user",
        quartileSource="Configured JCR journal list supplied by the user; metric year not inferred",
    ),
    paper(
        "Platform ownership change and the heterogeneous responses of peer production contributors with different orientations",
        "Wenchang Wang and Zhuo Chen", "Human Communication Research, Advance Access, hqag010", "Oxford Academic",
        "https://doi.org/10.1093/hcr/hqag010", "10.1093/hcr/hqag010", None,
        "Using Microsoft’s acquisition of GitHub as a quasi-experimental normative shock, the study follows more than 120,000 active contributors and over 200 million activities. Engagement declines after the ownership change, but the shift is heterogeneous: intrinsically oriented contributors show a steeper decline, whereas extrinsically oriented contributors respond less strongly. The results connect platform-level ownership and norm changes with contributor orientations and the resilience of peer-production communities.",
        "Communication top journal · new Advance Access research article",
        publicationDate="2026-12-01", publicationDateSource="Oxford Academic Advance Access",
        journalEdition="SSCI", jifQuartile="Q1", indexSource="Configured JCR journal list supplied by the user",
        quartileSource="Configured JCR journal list supplied by the user; metric year not inferred",
    ),
]

old_toc = json.loads((root / "2026-11-28.json").read_text())["groups"]
old_toc = next(g for g in old_toc if g["id"] == "communication-issue")["collection"]["toc"]
hcr_toc = [
    {"title":p["title"], "url":p["url"], "doi":p["doi"], "articleType":"Research Article", "status":"new", "abstractEn":p["abstractEn"], "abstractSource":p["abstractSource"]}
    for p in hcr_new
] + old_toc

groups = [
    {"id":"ishow-speed","label":"甲亢哥访华","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"Direct IShowSpeed China-tour studies located today were already registered. No unused SSCI/SCIE JCR Q1-Q4 article directly tested foreign-audience attitude change, national image, or mediated contact."},
    {"id":"x-translation","label":"X自动翻译","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused peer-reviewed article directly tested X's built-in automatic translation and cross-language replies, reposts, interaction depth, or relationship formation. Translation-quality studies were excluded."},
    {"id":"ai-wellbeing","label":"使用AI提升还是降低幸福感","target":2,"sortBy":"relevance-quality-date","papers":[ai_paper],"shortfallReason":"One direct SSCI JCR Q1 article passed screening. A second unused direct article with independently verified Web of Science edition and JCR quartile was not found, so the slot remains vacant."},
    {"id":"preprints","label":"Preprints · arXiv / SSRN / NBER","target":4,"sortBy":"topic-publication-date-desc","papers":[preprint],"shortfallReason":"One unused workplace-AI SSRN paper passed the strict relevance threshold. No unused strict-relevance arXiv, SSRN, or NBER manuscript was verified for the dissertation, IShowSpeed, or X built-in translation topics."},
    {"id":"communication-issue","label":"传播学顶刊推荐","target":2,"sortBy":"issue","unit":"issue","collection":{"journalId":"hcr","journalName":"Human Communication Research","kind":"online-first","title":"Advance Access snapshot checked 5 December 2026","url":"https://academic.oup.com/hcr/advance-articles","checkedAt":date,"complete":True,"toc":hcr_toc},"papers":hcr_new},
    {"id":"general-science","label":"综合顶刊推荐","target":1,"sortBy":"publicationDate","rotationJournalId":"science","selectedJournalId":"science","papers":[],"shortfallReason":"The current Science issue and First Release search did not yield a newly verified, unrecommended social-science original research article or review."},
]

issue = {
    "schemaVersion":7,"layoutVersion":"compact-ideas-v1","date":date,
    "title":"Research ideas: reception, influencer visits, platform translation, and workplace AI",
    "summary":"One SSCI Q1 workplace-AI article, one workplace-AI SSRN paper, and two new Human Communication Research Advance Access articles; strict vacancies remain unfilled.",
    "historyPolicy":"exclude-recommended","journalPolicy":"jcr-q1-q2-then-q3-q4-then-esci-then-other-peer-reviewed",
    "searchPlatforms":["Google Scholar","NBER","SSRN","arXiv"],
    "themeSearches":[
        {"topicId":"culture","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"Chinese mythology foreign audience reception identification values character analogy","timeRange":"verified through 2026-12-05","purpose":"Dissertation screening","status":"direct candidates found were already registered; no unused qualifying formal article or preprint"},
        {"topicId":"ishow-speed","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"IShowSpeed China tour foreign audience attitudes national image mediated intergroup contact","timeRange":"verified through 2026-12-05","purpose":"Foreign-influencer screening","status":"direct candidates already registered; no unused qualifying formal article or preprint"},
        {"topicId":"x-translation","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"X Twitter built-in auto-translation cross-language replies reposts relationship formation","timeRange":"verified through 2026-12-05","purpose":"Platform-translation screening","status":"no unused direct formal article or strict-relevance preprint"},
        {"topicId":"ai-wellbeing","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"workplace generative AI employee wellbeing burnout identity threat self-efficacy","timeRange":"verified through 2026-12-05","purpose":"Workplace-AI screening","status":"one unused SSCI Q1 formal article and one unused SSRN working paper selected"},
    ],
    "periodicalChecks":[
        {"platform":"Oxford Academic official Advance Access","query":"Human Communication Research Advance Access","timeRange":"checked 2026-12-05","purpose":"Complete communication-top-journal online collection","status":"complete seven-article snapshot; two articles published 1 and 3 December are new, five earlier articles link to prior recommendations"},
        {"platform":"Science official journal records and fresh web index","query":"Science latest issue and First Release social-science research","timeRange":"checked 2026-12-05","purpose":"General top-journal rotation","status":"no newly verified unrecommended qualifying social-science article"},
    ],
    "verificationLog":[
        {"title":p["title"],"identity":p.get("doi") or p.get("ssrnId"),"status":"verified","source":p["abstractSource"]}
        for p in [ai_paper, preprint] + hcr_new
    ],
    "searchNote":"Formal papers were screened under the required SSCI/SCIE JCR hierarchy and checked against the reset-era permanent registry. The New Media & Society article and both Human Communication Research articles are Tier 1 SSCI JCR Q1. The SSRN manuscript is displayed separately and is not treated as peer-reviewed evidence. Publisher abstracts were paraphrased unless a reusable CC BY licence was verified.",
    "shortfallReason":"Both dissertation slots, both IShowSpeed slots, both X-translation slots, one workplace-AI slot, three preprint slots, and the Science slot remain vacant after strict relevance, quality, and permanent-history screening.",
    "groups":groups,"coreTracking":[],"coreTrackingNote":"No new owner-submitted core-paper request was present.",
    "dissertation":{"title":"从被看见到被接收","timeRange":"Current and high-relevance peer-reviewed research","selectionNote":"No unused direct formal article passed both the dissertation relevance threshold and permanent-history check today.","historyCoverage":"Checked the public index and permanent recommendation registry after the 2026-11-17 reset; inaccessible private notes remain outside this coverage.","selectedPapers":[],"papers":[],"topPapers":[],"shortfallReason":"Both formal dissertation slots remain vacant after strict relevance and permanent-history deduplication."},
}

(root/f"{date}.json").write_text(json.dumps(issue,ensure_ascii=False,indent=2)+"\n")
index=json.loads((root/"index.json").read_text()); index=[x for x in index if x["date"]!=date]
count=sum(len(g.get("papers",[])) for g in groups)
index.insert(0,{"date":date,"title":issue["title"],"summary":issue["summary"],"edition":"正式第62期","count":count,"file":f"{date}.json"})
(root/"index.json").write_text(json.dumps(index,ensure_ascii=False,indent=2)+"\n")
state=json.loads((root/"rotation-state.json").read_text()); state["updatedAt"]=date
state["communication"]["hcr"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,reason="Official Advance Access reconciled as seven research articles; hqag005 and hqag010 are new, while five earlier items retain prior links and English summaries.")
state["communication"]["hcr"].setdefault("onlineSnapshots",[]).append({"checkedAt":date,"url":"https://academic.oup.com/hcr/advance-articles","title":"Advance Access · 2026-12-05 complete snapshot","complete":True,"dois":[p["url"] for p in hcr_new]+[x["url"] for x in old_toc]})
state["general"]["science"].update(lastAttemptAt=date,lastCheckedAt=date,status="no-new",reason="Science latest issue and First Release records did not yield an unused qualifying social-science original research article or review.")
(root/"rotation-state.json").write_text(json.dumps(state,ensure_ascii=False,indent=2)+"\n")
print(root/f"{date}.json",count,len(hcr_toc))
