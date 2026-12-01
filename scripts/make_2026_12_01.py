import json
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "site/data"
date = "2026-12-01"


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
        "abstractUnavailableReason": "Verbatim republication permission was not relied upon; this is an English summary based on the publisher abstract and article page.",
        "readingPriority": "normal", "priorityReason": "Strict relevance and quality screening.",
        "readingUse": "Compact evidence briefing.", "researchConnection": "Relevant to the named research idea.",
        "publicationType": "journal", "peerReviewed": True, "publicationStatus": "published",
    }
    item.update(extra)
    return item


ai = [paper(
    "Trust, empowerment, and anxiety in the GenAI-enabled workplace: How generative AI in human resource management shapes employee outcomes in an emerging economy",
    "Naphat Thipsri", "Computers in Human Behavior Reports, 24, 101346", "Elsevier",
    "https://doi.org/10.1016/j.chbr.2026.101346", "10.1016/j.chbr.2026.101346", "ai-wellbeing",
    "Drawing on the Ability-Motivation-Opportunity framework and the Job Demands-Resources model, this study analyzes a two-wave, time-lagged survey of 400 employees in medium and large Thai organizations with partial least squares structural equation modeling. GenAI-enabled HRM practices were associated with work engagement, employee well-being, job performance, and turnover intention through trust in AI and psychological empowerment. Algorithmic transparency strengthened the practices-to-trust path, whereas AI anxiety weakened it. Because the mediators and outcomes were reported in the same wave, the estimated sequential pathways remain associational rather than causal.",
    "Workplace AI and well-being · direct GenAI-enabled HRM evidence",
    journalEdition="ESCI", jifQuartile="No verified JCR quartile",
    indexSource="Web of Science Master Journal List edition was treated conservatively; no JCR quartile was inferred",
    tierNote="Downgrade tier 3: ESCI. No unused SSCI/SCIE Q1–Q4 article with the same direct GenAI-enabled HRM, well-being, transparency, and anxiety mechanism was verified for the second slot.",
    publicationDate="2026-12-01", publicationDateSource="Elsevier article record",
    abstractLicense="Publisher identifies the article as open access under a Creative Commons license; this card uses an English summary rather than reproducing the abstract verbatim."
)]


general = [paper(
    "Global Work-Injury Policy Dataset: Laws, Coverage and Replacement Rates in 188 Countries since the Industrial Revolution",
    "Nate Breznau", "Scientific Data, Online First", "Springer Nature",
    "https://doi.org/10.1038/s41597-026-08920-7", "10.1038/s41597-026-08920-7", "general-science",
    "The Global Work-Injury Policy Longitudinal dataset traces the introduction and evolution of work-injury policies in 188 countries from their inception through 2020. It records governing law, programme type, labour-force coverage, wage-replacement rates, qualifying rules, and source notes at major policy introductions or changes and, from the 2000s onward, at roughly four-year intervals. The release contains 1,467 country-year observations and provides code for constructing annual time series and merging the records with other sources. It supports comparative research on welfare-state development, social-policy diffusion, and socioeconomic change, while documented source gaps require careful treatment of missing years.",
    "General top journal · confirmed social-science data descriptor",
    journalEdition="Scientific Data", jifQuartile="Not used for this rotation",
    indexSource="Official Scientific Data article page",
    tierNote="General-top-journal rotation; social-science classification confirmed from the policy, welfare-state, and comparative-socioeconomic research uses.",
    publicationDate="2026-11-28", publicationDateSource="Scientific Data article page",
    abstractLicense="CC BY 4.0 article; this card uses an English summary.",
    topicIds=[], socialScienceAssessment="confirmed",
    socialScienceReason="The dataset is expressly designed for welfare-state, social-policy, and socioeconomic research across countries and historical periods."
)]


old = json.loads((root / "2026-11-24.json").read_text())
ct = next(g for g in old["groups"] if g["id"] == "communication-issue")["collection"]
ct["checkedAt"] = date
for row in ct["toc"]:
    row["status"] = "previously-recommended"
    row["recommendedDate"] = "2026-11-24"
    row["reviewUrl"] = "?date=2026-11-24&view=daily"

groups = [
    {"id":"ishow-speed","label":"甲亢哥访华","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"The directly relevant PLOS ONE study of IShowSpeed’s China tour was already registered on 2026-11-24. No second unused formal paper meeting the strict foreign-audience, national-image, or intergroup-contact threshold was verified; domestic-audience commentary and generic destination-image studies were not substituted."},
    {"id":"x-translation","label":"X自动翻译","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused formal study directly tested X/Twitter built-in translation and cross-language replies, reposts, interaction depth, or relationship formation. Translation-quality and general language-attitude papers were excluded."},
    {"id":"ai-wellbeing","label":"使用AI提升还是降低幸福感","target":2,"sortBy":"relevance-quality-date","papers":ai,"shortfallReason":"One direct ESCI article was verified. The second slot remains vacant because no unused SSCI/SCIE Q1–Q4 article passed both the workplace-GenAI and employee-well-being thresholds; AI companion and clinical studies were excluded."},
    {"id":"preprints","label":"Preprints · arXiv / SSRN / NBER","target":4,"sortBy":"topic-publication-date-desc","papers":[],"shortfallReason":"No unused arXiv, SSRN, or NBER manuscript met the strict relevance threshold for the dissertation, IShowSpeed, X built-in translation, or workplace-AI well-being topics. The SSRN version of today’s workplace-AI article is the same manuscript as its formal journal version and was excluded under cross-version deduplication."},
    {"id":"communication-issue","label":"传播学顶刊推荐","target":0,"sortBy":"issue","unit":"issue","collection":ct,"papers":[]},
    {"id":"general-science","label":"综合顶刊推荐","target":1,"sortBy":"publicationDate","rotationJournalId":"scientific-data","selectedJournalId":"scientific-data","papers":general},
]

issue = {
    "schemaVersion":7, "layoutVersion":"compact-ideas-v1", "date":date,
    "title":"Research ideas: reception, influencer visits, platform translation, and workplace AI",
    "summary":"Strict vacancies for the dissertation, IShowSpeed, and X translation; one direct workplace-GenAI article, a complete Communication Theory issue with English summaries, and one new Scientific Data social-policy descriptor.",
    "historyPolicy":"exclude-recommended", "journalPolicy":"jcr-q1-q2-then-q3-q4-then-esci-then-other-peer-reviewed",
    "searchPlatforms":["Google Scholar","NBER","SSRN","arXiv"],
    "themeSearches":[
        {"topicId":"culture","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"Chinese mythology character foreign audience reception value congruence cultural boundary analogy","timeRange":"verified through 2026-12-01","purpose":"Dissertation screening","status":"no unused strict-relevance formal paper or preprint"},
        {"topicId":"ishow-speed","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"IShowSpeed China tour foreign audience attitudes national image cross-cultural identification","timeRange":"verified through 2026-12-01","purpose":"Foreign-influencer screening","status":"direct PLOS ONE paper was already registered; no unused replacement"},
        {"topicId":"x-translation","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"X Twitter built-in automatic translation cross-language replies reposts interaction relationships","timeRange":"verified through 2026-12-01","purpose":"Platform-translation screening","status":"no unused strict-relevance formal paper or preprint"},
        {"topicId":"ai-wellbeing","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"workplace generative AI employee well-being work engagement transparency anxiety empowerment","timeRange":"verified through 2026-12-01","purpose":"Workplace-AI screening","status":"one direct ESCI formal article; identical SSRN version excluded"},
    ],
    "periodicalChecks":[
        {"platform":"Oxford Academic","query":"Communication Theory Volume 36 Issue 4 November 2026","timeRange":"checked 2026-12-01","purpose":"Complete communication-top-journal issue","status":"official issue remains complete with eight Original Articles; all displayed with English summaries and prior recommendation links"},
        {"platform":"Scientific Data","query":"Scientific Data latest social-science Data Descriptors through 2026-11-30","timeRange":"checked 2026-12-01","purpose":"General top-journal rotation","status":"selected the newest verified unrecommended social-policy dataset published 2026-11-28"},
    ],
    "searchNote":"Formal topic papers were screened in the required SSCI/SCIE JCR order. The sole workplace-AI selection is an explicitly disclosed ESCI downgrade; no quartile was inferred. The preprint section remains separate, and cross-version deduplication excluded the SSRN copy of the formal article. English text is a detailed summary based on publisher or repository material unless a reusable license is expressly recorded; rewritten text is not presented as a verbatim abstract.",
    "shortfallReason":"The dissertation has two vacancies, IShowSpeed has two, X translation has two, workplace AI has one, and all four preprint slots are vacant after strict relevance and permanent deduplication.",
    "groups":groups, "coreTracking":[], "coreTrackingNote":"No new owner-submitted core-paper request was present.",
    "dissertation":{
        "title":"从被看见到被接收", "timeRange":"Current and high-relevance peer-reviewed research",
        "selectionNote":"No unused paper met both the direct Chinese-mythology reception threshold and the required evidentiary standard. Adjacent cultural-distance studies were not used to fill the two slots.",
        "historyCoverage":"Checked the public index and permanent recommendation registry after the 2026-11-17 reset; inaccessible private notes are outside this coverage.",
        "selectedPapers":[], "papers":[], "topPapers":[],
        "shortfallReason":"Both dissertation slots remain vacant after strict relevance and permanent-history deduplication."
    },
}

(root / f"{date}.json").write_text(json.dumps(issue, ensure_ascii=False, indent=2) + "\n")
index = json.loads((root / "index.json").read_text())
index = [row for row in index if row["date"] != date]
count = sum(len(g.get("papers", [])) for g in groups)
index.insert(0, {"date":date,"title":issue["title"],"summary":issue["summary"],"edition":"正式第58期","count":count,"file":f"{date}.json"})
(root / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n")

state = json.loads((root / "rotation-state.json").read_text())
state["updatedAt"] = date
state["communication"]["ct"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,reason="Official Volume 36 Issue 4 remains complete with eight Original Articles; all retain English summaries and prior recommendation links.")
state["general"]["scientific-data"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,reason="Official Scientific Data listing yielded an unrecommended social-policy Data Descriptor published 2026-11-28.")
(root / "rotation-state.json").write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n")

print(root / f"{date}.json")
