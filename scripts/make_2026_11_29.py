import json
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "site/data"
date = "2026-11-29"


def paper(title, authors, venue, source, url, doi, topic, abstract, category, **extra):
    item = {
        "title": title, "titleZh": "Not displayed", "authors": authors, "year": 2026,
        "venue": venue, "source": source, "category": category,
        "evidence": "Publisher or authoritative scholarly-index record verified",
        "takeaway": abstract, "theory": "See the linked article.", "data": "See the linked article.",
        "method": "See the linked article.", "results": abstract,
        "relevance": "Direct or explicitly labeled adjacent evidence under the strict topic hierarchy.",
        "limitations": "See the linked source for design-specific limitations.",
        "url": url, "doi": doi, "topicIds": [topic], "abstractMode": "summary",
        "originalAbstract": "", "abstractEn": abstract, "abstractSource": url,
        "abstractUnavailableReason": "Verbatim republication permission was not confirmed; this is an English summary based on the publisher or authoritative-index abstract.",
        "readingPriority": "normal", "priorityReason": "Strict relevance and quality screening.",
        "readingUse": "Compact evidence briefing.", "researchConnection": "Relevant to the named research idea.",
        "publicationType": "journal", "peerReviewed": True, "publicationStatus": "published",
    }
    item.update(extra)
    return item


def formal(*args, tier, edition, quartile, reason="", **kwargs):
    return paper(*args, journalEdition=edition, jifQuartile=quartile,
                 indexSource="Web of Science Core Collection / 2025 Journal Citation Reports or disclosed alternative record",
                 tierNote=f"{tier}. {reason}".strip(), **kwargs)


dissertation = [
    formal(
        "Cultural tariffs: platformed visibility and algorithmic boundaries of intercultural exchange",
        "Jiayi (Anmy) Wu and Amanda R. Martinez", "Online Media and Global Communication, 5(1), 5–43", "De Gruyter Brill",
        "https://doi.org/10.1515/omgc-2025-0078", "https://doi.org/10.1515/omgc-2025-0078", "culture",
        "This mixed-method study combines hashtag analysis with in-depth interviews involving Chinese and diasporic users to examine how RedNote and the Ne Zha franchise mediate cross-cultural visibility and interpretation. It develops a cultural-tariff framework comprising affective resonance, cultural commodification, cultural knowledge, and cultural empathy. The findings describe a hybrid platform environment in which marketing, politics, personal interests, and algorithmic visibility shape whether cultural circulation develops into sustained interpretation. The study directly informs the distinction between being visible and being received, but it does not experimentally separate comprehension, liking, character identification, and transmission intention among foreign audiences.",
        "Dissertation · direct visibility-to-reception mechanism",
        tier="Downgrade tier 4: other peer-reviewed journal", edition="Other peer-reviewed", quartile="No verified JCR quartile",
        reason="No unused SSCI/SCIE Q1–Q4 or ESCI article with an equally specific Chinese-mythology reception object was verified.",
        publicationDate="2026-03-16", publicationDateSource="Publisher article record"),
    formal(
        "Recombinant myth: the generative AI adaptation ecosystem of Ne Zha 2 on Douyin",
        "Jing Wang", "Adaptation, 19(2), apag007", "Oxford University Press",
        "https://doi.org/10.1093/adaptation/apag007", "https://doi.org/10.1093/adaptation/apag007", "culture",
        "A case study of generative-AI reinterpretations of Ne Zha 2 on Douyin combines comparative textual analysis of short videos from six prominent creators with semi-structured creator interviews. The article conceptualizes a GenAI adaptation ecosystem in which platform algorithms, copyright enforcement, commercial pressures, and human–AI co-creation turn mythic characters into modular content. It finds new skill hierarchies, precarious authorship, and pressure toward visually homogeneous recombinant appropriation. The article is adjacent evidence about how the character stimulus is reconstructed before reception; it does not test foreign audiences or value congruence outcomes.",
        "Dissertation · adjacent mythology-adaptation evidence",
        tier="Downgrade tier 4: peer-reviewed humanities journal without a verified JCR quartile", edition="Peer-reviewed journal", quartile="No verified JCR quartile",
        reason="The second slot could not be filled by an unused SSCI/SCIE or ESCI article meeting the strict reception criterion; this article was retained for its precise Ne Zha character-object evidence.",
        publicationDate="2026-03-27", publicationDateSource="Oxford Academic article record"),
]


ai = [
    formal(
        "AI-enabled job demands and employee well-being: Emotional exhaustion and turnover across organizational contexts",
        "Nhat Tan Pham, Thi-Thanh-Hien Phan, Thao P. H. Nguyen, Thi Tuyet Tran, and Au Due Tang",
        "Acta Psychologica, 269, 107428", "Elsevier and PubMed",
        "https://doi.org/10.1016/j.actpsy.2026.107428", "https://doi.org/10.1016/j.actpsy.2026.107428", "ai-wellbeing",
        "Using time-lagged survey data from 456 employees who use AI in public- and private-sector organizations, this study applies PLS-SEM and multi-group analysis to test a health-impairment process. AI job complexity and AI awareness both predict greater emotional exhaustion, which in turn carries their associations with turnover intention. AI awareness also has a direct association with turnover intention. Its emotional effect is weaker in public organizations, and AI self-efficacy buffers the awareness-to-turnover relationship only in the public sector. The temporal separation improves ordering but does not make the observational design causal.",
        "Workplace AI and well-being · direct evidence", tier="Primary tier: SSCI JCR Q1", edition="SSCI", quartile="JCR Q1",
        publicationDate="2026-07-15", publicationDateSource="PubMed and publisher records"),
    formal(
        "AI and Stress", "Thang Dang and Phuong Huynh", "British Journal of Industrial Relations, 00, 1–18", "Wiley",
        "https://doi.org/10.1111/bjir.70084", "https://doi.org/10.1111/bjir.70084", "ai-wellbeing",
        "This open-access study uses rich Finnish survey data and propensity-score matching to compare workers who regularly use AI tools with observationally similar non-users. It estimates the relationship between reported workplace AI use and reported stress while accounting for measured differences between the two groups. The paper treats stress as a central worker-health outcome and frames AI as potentially reducing repetitive demands while also introducing job insecurity, learning pressure, and workflow strain. Matching improves covariate balance but cannot remove bias from unmeasured selection into AI use.",
        "Workplace AI and well-being · direct stress evidence", tier="Primary tier: SSCI JCR Q2", edition="SSCI", quartile="JCR Q2",
        publicationDate="2026-11-03", publicationDateSource="Wiley acceptance and publication record", abstractLicense="CC BY; publisher abstract summarized"),
]


old = json.loads((root / "2026-11-22.json").read_text())
cr = old["groups"][4]["collection"]
cr["checkedAt"] = date
for row in cr["toc"]:
    row["status"] = "previously-recommended"
    row["recommendedDate"] = "2026-11-22"
    row["reviewUrl"] = "?date=2026-11-22"


groups = [
    {"id":"ishow-speed","label":"甲亢哥访华","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"The two directly relevant IShowSpeed China-tour studies and the strongest foreign-influencer mechanisms were already registered in the post-reset history. No unused paper passed strict relevance and deduplication, so no generic destination-image study was substituted."},
    {"id":"x-translation","label":"X自动翻译","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused formal study directly tested X/Twitter built-in translation and cross-language replies, reposts, interaction depth, or relationship formation. Machine-translation quality and generic multilingual-Twitter studies were excluded."},
    {"id":"ai-wellbeing","label":"使用AI提升还是降低幸福感","target":2,"sortBy":"relevance-quality-date","papers":ai},
    {"id":"preprints","label":"Preprints · arXiv / SSRN / NBER","target":4,"sortBy":"topic-publication-date-desc","papers":[],"shortfallReason":"No unused arXiv, SSRN, or NBER item passed the strict topic-specific relevance and cross-version deduplication checks. Previously recommended working papers were not repeated, and newer but generic papers were excluded."},
    {"id":"communication-issue","label":"传播学顶刊推荐","target":0,"sortBy":"issue","unit":"issue","collection":cr,"papers":[]},
    {"id":"general-science","label":"综合顶刊推荐","target":1,"sortBy":"publicationDate","rotationJournalId":"science","selectedJournalId":"science","papers":[],"shortfallReason":"The latest Science issue and First Release records checked did not yield an unused social-science original research article or review meeting the scope. Natural-science articles and commentary were not used to fill the slot."},
]


issue = {
    "schemaVersion":7, "layoutVersion":"compact-ideas-v1", "date":date,
    "title":"Research ideas: reception, influencer visits, platform translation, and workplace AI",
    "summary":"Two dissertation papers, explicit IShowSpeed and X-translation vacancies, two direct workplace-AI papers, an explicit preprint vacancy, the complete current Communication Research issue, and an explicit Science vacancy.",
    "historyPolicy":"exclude-recommended", "journalPolicy":"jcr-q1-q2-then-q3-q4-then-esci-then-other-peer-reviewed",
    "searchPlatforms":["Google Scholar","NBER","SSRN","arXiv"],
    "themeSearches":[
        {"topicId":"culture","platform":"Publisher sites and scholarly indexes","query":"Chinese mythology Ne Zha foreign reception visibility interpretation value congruence","timeRange":"verified through 2026-11-29","purpose":"Dissertation screening","status":"two peer-reviewed papers; tier-4 downgrades disclosed"},
        {"topicId":"ishow-speed","platform":"Publisher sites, arXiv, SSRN, NBER","query":"IShowSpeed China tour foreign audience attitudes country image parasocial contact","timeRange":"verified through 2026-11-29","purpose":"Foreign-influencer screening","status":"direct studies already registered; no unused strict-relevance item"},
        {"topicId":"x-translation","platform":"Publisher sites, ACL Anthology, arXiv, SSRN, NBER","query":"X Twitter built-in automatic translation cross-language replies reposts interaction relationships","timeRange":"verified through 2026-11-29","purpose":"Platform-translation screening","status":"no unused strict-relevance formal paper or preprint"},
        {"topicId":"ai-wellbeing","platform":"Publisher sites, PubMed, SSRN, arXiv, NBER","query":"workplace AI stress emotional exhaustion wellbeing engagement burnout","timeRange":"verified through 2026-11-29","purpose":"Workplace AI and well-being screening","status":"two direct SSCI Q1/Q2 journal studies; no unused strict preprint"},
    ],
    "periodicalChecks":[
        {"platform":"SAGE","query":"Communication Research Volume 53 Issue 8 December 2026","timeRange":"checked 2026-11-29","purpose":"Complete communication-top-journal issue","status":"all five research articles reconciled with English summaries and linked to their prior recommendation date"},
        {"platform":"Science","query":"Science latest issue and First Release social-science research","timeRange":"checked 2026-11-29","purpose":"General top-journal rotation","status":"no unused qualifying social-science article; vacancy disclosed"},
    ],
    "searchNote":"Formal papers were screened in the required database and JCR order. Tier downgrades and adjacent evidence are explicit. The preprint section remains separate and would identify work that has not completed journal peer review. English text is a detailed summary based on publisher or authoritative-index abstracts unless an open reuse license is stated; no summary is presented as a verbatim abstract.",
    "shortfallReason":"IShowSpeed has two vacancies, X translation has two, preprints have four, and Science has one after strict relevance and permanent deduplication.",
    "groups":groups, "coreTracking":[], "coreTrackingNote":"No new owner-submitted core-paper request was present.",
    "dissertation":{
        "title":"从被看见到被接收", "timeRange":"Current and high-relevance peer-reviewed research",
        "selectionNote":"One paper directly studies how Ne Zha moves from platform visibility toward interpretation; the second studies the character’s platform adaptation ecosystem. Both required tier-4 downgrades are disclosed.",
        "historyCoverage":"Checked the public index and permanent recommendation registry after the 2026-11-17 reset; inaccessible private notes are outside this coverage.",
        "selectedPapers":[p["doi"] for p in dissertation], "papers":dissertation,
        "topPapers":[{"doi":p["doi"],"reason":"Retained after strict relevance screening; quality tier and evidence distance are explicit."} for p in dissertation],
    },
}

(root / f"{date}.json").write_text(json.dumps(issue, ensure_ascii=False, indent=2) + "\n")
index = json.loads((root / "index.json").read_text())
index = [row for row in index if row["date"] != date]
count = len(dissertation) + sum(len(g.get("papers", [])) for g in groups)
index.insert(0, {"date":date,"title":issue["title"],"summary":issue["summary"],"edition":"正式第56期","count":count,"file":f"{date}.json"})
(root / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n")

state = json.loads((root / "rotation-state.json").read_text())
state["updatedAt"] = date
state["communication"]["cr"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,reason="Official Volume 53 Issue 8 remained the complete current issue with five research articles; all were previously recommended on 2026-11-22 and are linked rather than duplicated.")
state["general"]["science"].update(lastAttemptAt=date,lastCheckedAt=date,status="no-new",reason="Science latest issue and First Release records did not yield an unused qualifying social-science original research article or review.")
(root / "rotation-state.json").write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n")

print(root / f"{date}.json")
