import json
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "site/data"
date = "2026-12-07"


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


jcmc_abstract = (
    "A cross-regional survey tests how AI literacy relates to intentions to adopt AI through two appraisal pathways: affective and cognitive risk perceptions, and perceived usefulness and ease of use. The study analyzes 9,057 respondents from Chinese Mainland, Hong Kong, Taiwan, Singapore, the United States, and the United Kingdom. Respondents in the three Chinese societies report descriptively greater benefits and lower risks than respondents in the United States and United Kingdom, while Singapore displays a mixed pattern. Across all six regions, AI literacy is directly associated with adoption intentions and indirectly associated through greater perceived benefits; in five regions it is also associated through lower affective risk. The results distinguish regional differences in perceived risks and benefits from broad consistency in the mechanisms linking literacy, appraisal, and adoption intention."
)
jcmc_new = paper(
    "Different perceptions, shared mechanisms: how AI literacy, risks and benefits may shape pathways to AI adoption across three continents",
    "Ruoheng Liu et al.", "Journal of Computer-Mediated Communication, 31(6), zmag026", "Oxford Academic",
    "https://doi.org/10.1093/jcmc/zmag026", "10.1093/jcmc/zmag026", None, jcmc_abstract,
    "Communication top journal · new issue research article",
    publicationDate="2026-12-04", publicationDateSource="Oxford Academic article record",
    journalEdition="SSCI", jifQuartile="Q1", indexSource="site/data/journals.json user-supplied SSCI list",
    quartileSource="site/data/journals.json user-supplied JCR quartile; metric year not inferred",
)

nber_summary = (
    "This theoretical working paper asks whether automation can reduce the meaning of work before replacing a worker. The model assumes that workers value both useful output and the extent to which their own performance is necessary for producing it. A credible automated capability weakens the second source of meaning even when the machine is not adopted. If wages fully adjust, employers must pay more to retain the worker; with incomplete adjustment, workers bear part of the loss. The model also shows how a developer can profit by making the automated alternative salient, thereby reducing the value of the human-production option and increasing demand for automation. It distinguishes improvements in technical quality from public salience: quality can increase output, whereas salience alone can weaken meaningful work. The paper was first issued in July 2026 and revised in December 2026; it has not completed journal peer review."
)
nber = paper(
    "Replaceable but Employed: Automation and the Meaning of Work", "Joshua S. Gans",
    "NBER Working Paper 35559", "NBER", "https://www.nber.org/papers/w35559", "10.3386/w35559",
    "ai-wellbeing", nber_summary, "Preprint · workplace automation and meaningful work · not peer reviewed",
    publicationType="preprint", peerReviewed=False, publicationStatus="working-paper",
    publicationDate="2026-12", publicationDatePrecision="month", publicationDateSource="NBER record; issue date July 2026, revision date December 2026",
    nberNumber="35559", tierNote="Direct workplace meaning mechanism; journal peer review not completed.",
)

sd_abstract = (
    "Policies to restore and conserve nature in alignment with United Nations Sustainable Development Goal 15, and Target 14 of the Kunming-Montreal Global Biodiversity Framework, require integrating nature’s multiple values into decision-making in policies, regulations, planning and development processes. Yet, uncertainty about the comparability of valuation methods and the drivers of heterogeneity of nature’s values across space and societal groups limits uptake and credibility of nature’s values. Here, we present a dataset from an online survey conducted in Germany in the first quarter of 2025 with about 15,000 respondents. The survey is designed to elicit values for changes in protected natural areas and high-nature-value farmland, using three major economic valuation approaches—discrete choice experiment, life satisfaction valuation, and travel cost analysis. In particular, we introduce a novel discrete choice experiment design that explicitly accounts for respondents’ current natural capital endowment. The survey also elicits information on regional natural capital endowment, socio-demographics, political affiliation, nature-relatedness, equity preferences, recreational visits to nature, preferences for nature restoration programs, and self-reported health and life satisfaction. This dataset enables systematic cross-method comparisons, identification of spatial and social determinants of heterogeneity in values, and linkage of monetary estimates to health and well-being indicators, providing policy-relevant evidence for natural-capital accounting and environmental cost-benefit analysis."
)
scientific_data = paper(
    "Spatially Explicit Economic Values of Natural Capital", "Maximilian Föhl, Nino Cavallaro, Katarzyna Zagórska, et al.",
    "Scientific Data, Online First", "Springer Nature", "https://doi.org/10.1038/s41597-026-08616-y",
    "10.1038/s41597-026-08616-y", None, sd_abstract,
    "General top journal · confirmed social-science data descriptor",
    publicationDate="2026-12-04", publicationDateSource="Scientific Data article page",
    abstractMode="full", originalAbstract=sd_abstract, abstractLicense="CC BY 4.0 verified on the publisher article page.", abstractUnavailableReason="",
    journalEdition="Scientific Data", jifQuartile="Not used for this rotation", indexSource="Official Scientific Data article page",
    tierNote="General-top-journal rotation; social-science classification confirmed from the survey, economic valuation, political affiliation, equity, health, and life-satisfaction variables.",
    socialScienceAssessment="confirmed", socialScienceReason="The dataset is designed for environmental economics, public policy, social heterogeneity, political affiliation, equity preferences, health, and life-satisfaction research.",
)

old = json.loads((root / "2026-11-30.json").read_text())["groups"]
old_toc = next(g for g in old if g["id"] == "communication-issue")["collection"]["toc"]
toc = old_toc + [{
    "title": jcmc_new["title"], "url": jcmc_new["url"], "doi": jcmc_new["doi"],
    "articleType": "Research Article", "status": "new", "abstractEn": jcmc_new["abstractEn"],
    "abstractSource": jcmc_new["abstractSource"],
}]

groups = [
    {"id":"ishow-speed","label":"甲亢哥访华","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused SSCI/SCIE JCR Q1-Q4 article directly tested IShowSpeed or a foreign influencer's China visit against fan attitude change, national image, or mediated intergroup contact. Previously registered direct studies were not repeated."},
    {"id":"x-translation","label":"X自动翻译","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused peer-reviewed article directly tested X's built-in automatic translation and cross-language replies, reposts, interaction depth, or relationship formation. Translation-quality studies were excluded."},
    {"id":"ai-wellbeing","label":"使用AI提升还是降低幸福感","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused direct workplace generative-AI journal article with independently verified Web of Science edition and JCR quartile passed screening today. Previously registered direct studies were not repeated."},
    {"id":"preprints","label":"Preprints · arXiv / SSRN / NBER","target":4,"sortBy":"topic-publication-date-desc","papers":[nber],"shortfallReason":"One NBER workplace-automation paper passed the strict relevance threshold after a December 2026 revision. No unused strict-relevance arXiv, SSRN, or NBER manuscript was verified for the dissertation, IShowSpeed, or X built-in translation topics."},
    {"id":"communication-issue","label":"传播学顶刊推荐","target":1,"sortBy":"issue","unit":"issue","collection":{"journalId":"jcmc","journalName":"Journal of Computer-Mediated Communication","kind":"issue","volume":"31","issue":"6","title":"Volume 31, Issue 6, November 2026 (In Progress)","url":"https://academic.oup.com/jcmc/issue/31/6","checkedAt":date,"complete":True,"toc":toc},"papers":[jcmc_new]},
    {"id":"general-science","label":"综合顶刊推荐","target":1,"sortBy":"publicationDate","rotationJournalId":"scientific-data","selectedJournalId":"scientific-data","papers":[scientific_data]},
]

issue = {
    "schemaVersion":7,"layoutVersion":"compact-ideas-v1","date":date,
    "title":"Research ideas: reception, influencer visits, platform translation, and workplace AI",
    "summary":"One revised NBER paper on automation and meaningful work, one new JCMC article completing a three-article issue snapshot, and one Scientific Data social-science dataset.",
    "historyPolicy":"exclude-recommended","journalPolicy":"jcr-q1-q2-then-q3-q4-then-esci-then-other-peer-reviewed",
    "searchPlatforms":["Google Scholar","NBER","SSRN","arXiv"],
    "themeSearches":[
        {"topicId":"culture","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"Chinese mythology foreign audience reception values identification analogy","timeRange":"verified through 2026-12-07","purpose":"Dissertation screening","status":"no unused qualifying formal article or strict-relevance preprint"},
        {"topicId":"ishow-speed","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"IShowSpeed China tour fan attitudes national image mediated intergroup contact","timeRange":"verified through 2026-12-07","purpose":"Foreign-influencer screening","status":"no unused qualifying formal article or strict-relevance preprint"},
        {"topicId":"x-translation","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"X Twitter built-in automatic translation cross-language replies reposts interaction depth relationship formation","timeRange":"verified through 2026-12-07","purpose":"Platform-translation screening","status":"no unused direct formal article or strict-relevance preprint"},
        {"topicId":"ai-wellbeing","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"workplace generative AI employee wellbeing meaningful work burnout autonomy productivity pressure","timeRange":"verified through 2026-12-07","purpose":"Workplace-AI screening","status":"one revised NBER working paper selected; no unused qualifying formal article"},
    ],
    "periodicalChecks":[
        {"platform":"Oxford Academic official issue and article records","query":"Journal of Computer-Mediated Communication Volume 31 Issue 6","timeRange":"checked 2026-12-07","purpose":"Complete communication-top-journal issue","status":"complete three-article in-progress issue; zmag026 published 2026-12-04 is new, two earlier articles link to prior recommendations"},
        {"platform":"Scientific Data official article listing","query":"Scientific Data latest social-science Data Descriptor","timeRange":"checked 2026-12-07","purpose":"General top-journal rotation","status":"one new social-science Data Descriptor published 2026-12-04 selected"},
    ],
    "verificationLog":[
        {"title":p["title"],"identity":p.get("doi") or p.get("nberNumber"),"status":"verified","source":p["abstractSource"]}
        for p in [nber,jcmc_new,scientific_data]
    ],
    "searchNote":"Strict formal-topic slots were left vacant rather than filled with low-relevance or repeated articles. The NBER paper is displayed separately and is not treated as peer-reviewed evidence. JCMC's new article uses a substantial English summary based on the publisher abstract because a specific reuse licence for verbatim abstract republication was not relied upon. The Scientific Data abstract is reproduced under a verified CC BY 4.0 licence.",
    "shortfallReason":"Both dissertation slots, both IShowSpeed slots, both X-translation slots, both workplace-AI formal slots, and three preprint slots remain vacant after strict relevance, quality, and permanent-history screening.",
    "groups":groups,"coreTracking":[],"coreTrackingNote":"No new owner-submitted core-paper request was present.",
    "dissertation":{"title":"从被看见到被接收","timeRange":"New and high-relevance research verified through 2026-12-07","selectionNote":"No unused direct formal article passed both the dissertation relevance threshold and permanent-history check today.","historyCoverage":"Checked the public index and permanent recommendation registry after the 2026-11-17 reset; inaccessible private notes remain outside this coverage.","selectedPapers":[],"papers":[],"topPapers":[],"shortfallReason":"Both formal dissertation slots remain vacant after strict relevance and permanent-history deduplication."},
}

(root/f"{date}.json").write_text(json.dumps(issue,ensure_ascii=False,indent=2)+"\n")
index=json.loads((root/"index.json").read_text()); index=[x for x in index if x["date"]!=date]
count=sum(len(g.get("papers",[])) for g in groups)
index.insert(0,{"date":date,"title":issue["title"],"summary":issue["summary"],"edition":"正式第64期","count":count,"file":f"{date}.json"})
(root/"index.json").write_text(json.dumps(index,ensure_ascii=False,indent=2)+"\n")
state=json.loads((root/"rotation-state.json").read_text()); state["updatedAt"]=date
state["communication"]["jcmc"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,reason="Official Volume 31 Issue 6 reconciled as three research articles; zmag026 is new and two earlier articles retain prior links and English summaries.")
state["communication"]["jcmc"].setdefault("completedIssues",[]).append({"checkedAt":date,"url":"https://academic.oup.com/jcmc/issue/31/6","title":"Volume 31, Issue 6, November 2026 (In Progress)","complete":True,"dois":["https://doi.org/10.1093/jcmc/zmag024","https://doi.org/10.1093/jcmc/zmag025","https://doi.org/10.1093/jcmc/zmag026"]})
state["general"]["scientific-data"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,lastRecommendedDoi=scientific_data["url"],publicationDate="2026-12-04",socialScienceAssessment="confirmed",reason="Official Scientific Data listing yielded a new German natural-capital economic valuation survey Data Descriptor published 2026-12-04.")
(root/"rotation-state.json").write_text(json.dumps(state,ensure_ascii=False,indent=2)+"\n")
print(root/f"{date}.json",count,len(toc))
