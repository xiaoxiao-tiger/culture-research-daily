import json
from copy import deepcopy
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "site/data"
date = "2026-12-09"


def paper(title, authors, venue, source, url, doi, topic, abstract, category, **extra):
    item = {
        "title": title, "titleZh": "Not displayed", "authors": authors, "year": 2026,
        "venue": venue, "source": source, "category": category,
        "evidence": "Authoritative repository record and manuscript verified",
        "takeaway": abstract, "theory": "See the linked manuscript.",
        "data": "See the linked manuscript.", "method": "See the linked manuscript.",
        "results": abstract,
        "relevance": "Direct workplace generative-AI evidence concerning colleague connection and social well-being.",
        "limitations": "This is a preprint based on an online experimental vignette study; it has not completed journal peer review.",
        "url": url, "doi": doi, "topicIds": [topic], "abstractMode": "full",
        "originalAbstract": abstract, "abstractEn": abstract, "abstractSource": url,
        "abstractLicense": "arXiv record links the manuscript licence; abstract reproduced from the author-submitted repository record.",
        "abstractUnavailableReason": "", "readingPriority": "normal",
        "priorityReason": "Newest unused strict-relevance preprint located for this topic.",
        "readingUse": "Compact evidence briefing.",
        "researchConnection": "Tests whether workplace LLM use displaces colleague help-seeking and connection.",
        "publicationType": "preprint", "peerReviewed": False, "publicationStatus": "preprint",
    }
    item.update(extra)
    return item


arxiv_abstract = (
    "Generative AI is becoming embedded in knowledge work as an intelligent collaborator to assist in completing tasks. "
    "However, this readily available assistance risks displacing key interactions through which colleague relationships are built and sustained at work. "
    "This paper leverages the concept of help-seeking behaviour to investigate whether and how AI usage shapes colleague relationships. "
    "We conducted an online experimental vignette study where 248 knowledge workers evaluated scenarios that systematically varied whether and how AI was used across different work tasks. "
    "Using linear mixed-effects models, we found that AI-enabled work reduced help-seeking intentions compared to non-AI work across tasks, and especially for brainstorming. "
    "Visible AI usage was associated with greater help-seeking intentions towards colleagues, and individual contributors' colleague relationships were more vulnerable than managers. "
    "Our findings identify opportunities for workplace AI tools, practices, and policies to preserve colleague relationships in increasingly AI-integrated workplaces."
)
arxiv = paper(
    "AI-Induced Social Erosion: Using LLMs for Work Tasks Reduces Help-Seeking Intentions Towards Colleagues",
    "Kevin Chow, Sophia Deng, Bowen He, Hanyi Min, Qiaosi Wang, Koustuv Saha, and Vedant Das Swain",
    "arXiv:2611.25269 [cs.HC]", "arXiv", "https://arxiv.org/abs/2611.25269",
    "10.48550/arXiv.2611.25269", "ai-wellbeing", arxiv_abstract,
    "Preprint · workplace AI and colleague connection · not peer reviewed",
    publicationDate="2026-11-18", publicationDatePrecision="day",
    publicationDateSource="arXiv submission record", arxivId="2611.25269",
    tierNote="Direct workplace social-well-being evidence; journal peer review not completed.",
)

old_issue = json.loads((root / "2026-12-02.json").read_text())
communication = deepcopy(next(g for g in old_issue["groups"] if g["id"] == "communication-issue"))
communication["collection"]["checkedAt"] = date
communication["collection"]["scopeNote"] = "The official SAGE current-issue and all-issues pages still identify Volume 28 Issue 12 as the complete current issue. All 31 research articles were introduced on 2026-12-02 and retain English summaries."
for entry in communication["collection"]["toc"]:
    entry["status"] = "previously-recommended"
    entry["recommendedDate"] = "2026-12-02"
    entry["reviewUrl"] = "?date=2026-12-02&view=daily"
communication["papers"] = []
communication["target"] = 0

groups = [
    {"id":"ishow-speed","label":"甲亢哥访华","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused SSCI/SCIE JCR Q1-Q4 article directly tested IShowSpeed or a foreign influencer's China visit against fan attitude change, national image, or mediated intergroup contact. The newly reported second China visit is not yet accompanied by qualifying peer-reviewed research, and previously registered studies were not repeated."},
    {"id":"x-translation","label":"X自动翻译","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused peer-reviewed article directly tested X's built-in automatic translation and cross-language replies, reposts, interaction depth, or relationship formation. Other-platform built-in-translation evidence already in the registry was not repeated; translation-quality studies were excluded."},
    {"id":"ai-wellbeing","label":"使用AI提升还是降低幸福感","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused direct workplace generative-AI journal article with independently verified Web of Science edition and JCR quartile passed screening today. Previously registered direct studies were not repeated."},
    {"id":"preprints","label":"Preprints · arXiv / SSRN / NBER","target":4,"sortBy":"topic-publication-date-desc","papers":[arxiv],"shortfallReason":"One unused arXiv preprint directly studying workplace LLM use, colleague help-seeking, and social connection passed screening. No unused strict-relevance arXiv, SSRN, or NBER manuscript was verified for the dissertation, IShowSpeed, or X built-in translation topics."},
    communication,
    {"id":"general-science","label":"综合顶刊推荐","target":1,"sortBy":"publicationDate","rotationJournalId":"pnas","selectedJournalId":"pnas","papers":[],"shortfallReason":"No unused PNAS social-science article newer than the last verified selection passed the publication-date and permanent-history checks."},
]

issue = {
    "schemaVersion":7,"layoutVersion":"compact-ideas-v1","date":date,
    "title":"Research ideas: reception, influencer visits, platform translation, and workplace AI",
    "summary":"One new arXiv preprint directly examines how workplace LLM use can reduce colleague help-seeking; strict formal-paper vacancies are preserved, and the complete 31-article current issue of New Media & Society retains English summaries.",
    "historyPolicy":"exclude-recommended","journalPolicy":"jcr-q1-q2-then-q3-q4-then-esci-then-other-peer-reviewed",
    "searchPlatforms":["Google Scholar","NBER","SSRN","arXiv"],
    "themeSearches":[
        {"topicId":"culture","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"Chinese mythology foreign audience reception values identification analogy","timeRange":"verified through 2026-12-09","purpose":"Dissertation screening","status":"no unused qualifying formal article or strict-relevance preprint"},
        {"topicId":"ishow-speed","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"IShowSpeed China tour fan attitudes national image mediated intergroup contact","timeRange":"verified through 2026-12-09","purpose":"Foreign-influencer screening","status":"no unused qualifying formal article or strict-relevance preprint"},
        {"topicId":"x-translation","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"X Twitter built-in automatic translation cross-language replies reposts interaction depth relationship formation","timeRange":"verified through 2026-12-09","purpose":"Platform-translation screening","status":"no unused direct formal article or strict-relevance preprint"},
        {"topicId":"ai-wellbeing","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"workplace generative AI employee wellbeing job satisfaction work engagement technostress burnout meaningful work autonomy productivity pressure","timeRange":"verified through 2026-12-09","purpose":"Workplace-AI screening","status":"one unused direct arXiv preprint selected; no unused qualifying formal article"},
    ],
    "periodicalChecks":[
        {"platform":"SAGE official current-issue and all-issues pages","query":"New Media & Society current complete issue","timeRange":"checked 2026-12-09","purpose":"Complete communication-top-journal issue","status":"Volume 28 Issue 12 remains current and complete with 31 research articles; all were previously recommended and retain English summaries"},
        {"platform":"PNAS official article records and scholarly web index","query":"PNAS latest social-science research","timeRange":"checked 2026-12-09","purpose":"General top-journal rotation","status":"no unused qualifying social-science article newer than the last verified selection"},
    ],
    "verificationLog":[{"title":arxiv["title"],"identity":"arXiv:2611.25269","status":"verified","source":arxiv["url"]}],
    "searchNote":"Strict formal-topic slots were left vacant rather than filled with low-relevance, lower-tier, or repeated articles. The arXiv manuscript is displayed separately and explicitly marked as not peer reviewed; its English abstract is reproduced from the author-submitted repository record. The complete New Media & Society issue is retained with English summaries for every research article.",
    "shortfallReason":"Both dissertation slots, both IShowSpeed slots, both X-translation slots, both workplace-AI formal slots, three preprint slots, and the PNAS slot remain vacant after strict relevance, quality, publication-date, and permanent-history screening.",
    "groups":groups,"coreTracking":[],"coreTrackingNote":"No owner-submitted core-paper request is present in core-papers.json.",
    "dissertation":{"title":"从被看见到被接收","timeRange":"New and high-relevance research verified through 2026-12-09","selectionNote":"No unused direct formal article passed both the dissertation relevance threshold and permanent-history check today.","historyCoverage":"Checked the public index and permanent recommendation registry after the 2026-11-17 reset; inaccessible private notes remain outside this coverage.","selectedPapers":[],"papers":[],"topPapers":[],"shortfallReason":"Both formal dissertation slots remain vacant after strict relevance and permanent-history deduplication."},
}
(root / f"{date}.json").write_text(json.dumps(issue, ensure_ascii=False, indent=2) + "\n")

index = json.loads((root / "index.json").read_text())
index = [x for x in index if x["date"] != date]
index.insert(0,{"date":date,"title":issue["title"],"summary":issue["summary"],"edition":"正式第66期","count":1,"file":f"{date}.json"})
(root / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n")

state = json.loads((root / "rotation-state.json").read_text()); state["updatedAt"] = date
state["communication"]["nms"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,reason="Official SAGE current-issue and all-issues pages still identify Volume 28 Issue 12 as the complete current issue; all 31 research articles retain English summaries and prior links.")
state["communication"]["nms"].setdefault("issues",[]).append({"checkedAt":date,"url":"https://journals.sagepub.com/toc/nmsa/current","title":"Volume 28, Issue 12, December 2026","complete":True})
state["general"]["pnas"].update(lastAttemptAt=date,lastCheckedAt=date,status="checked-no-new",reason="No unused PNAS social-science article newer than the last verified selection passed screening.")
(root / "rotation-state.json").write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n")
print(root / f"{date}.json", len(communication["collection"]["toc"]))
