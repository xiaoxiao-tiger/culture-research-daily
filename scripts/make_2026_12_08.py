import json
from copy import deepcopy
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "site/data"
date = "2026-12-08"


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


ssrn_summary = (
    "This working paper examines whether anxiety about future AI-driven job replacement is associated with work motivation, turnover intentions, and mental well-being among workers in Japan. The authors formalize anticipated replacement as a microeconomic friction and estimate a simultaneous ordered probit model, using the International Labour Organization's occupational exposure index for generative AI as an excluded instrument. Greater AI-replacement anxiety is associated with lower work engagement and lower work meaningfulness. It is also associated with higher turnover intention in the main specification, although that result is less stable in alternative specifications. The estimated pattern varies by age and employment status: middle-aged workers display a defensive lock-in pattern, while younger and older workers show greater mobility; among self-employed workers, anxiety is associated with higher engagement and lower turnover intentions. Worse mental health is concentrated among younger and self-employed workers. The paper was posted on 14 August 2026 and has not completed journal peer review."
)
ssrn = paper(
    "Anticipating Displacement: AI Job Replacement Anxiety, Work Motivation, and Mental Well-Being in Japan",
    "Hiroyuki Yamada, Linda Agnes Kursim, Midori Matsushima, Atsushi Nakagomi, and Takahiro Tabuchi",
    "SSRN Working Paper 7265791", "SSRN", "https://ssrn.com/abstract=7265791",
    "10.2139/ssrn.7265791", "ai-wellbeing", ssrn_summary,
    "Preprint · AI replacement anxiety and worker well-being · not peer reviewed",
    publicationType="preprint", peerReviewed=False, publicationStatus="working-paper",
    publicationDate="2026-08-14", publicationDatePrecision="day",
    publicationDateSource="SSRN record, posted 14 August 2026", ssrnId="7265791",
    tierNote="Direct workplace well-being evidence; journal peer review not completed.",
)

nature_abstract = (
    "Oases function as critical socio-ecological ecotopes sustaining the boom-and-bust dynamics of human civilizations in arid regions. Situated at the major crossroads of ancient trans-Eurasian exchange, the hyperarid Tarim Basin provides an ideal natural laboratory for exploring long-term climate–oasis–society co-evolution. However, the evolutionary history of the Tarim Oases and the relative roles of hydroclimatic and anthropogenic drivers remain poorly understood. Here, we reconstruct oasis dynamics over the past 15,000 years using 202 direct OSL/radiocarbon dates, identifying three phases of oasis expansion at 15,000–12,500, 9000–5500, and 3000–1000 BP. By integrating palaeoclimatic, archeological and historical data, we demonstrate that human activities have amplified oasis development despite constrained runoff since ~3000 BP, particularly through intensified irrigated agriculture and sociopolitical organization, triggering the expansion of artificial oases and forming favorable environmental conditions for the flourishing of the Silk Roads. Subsequent aridification and societal collapse likely contributed to oasis contraction after ~1000 BP."
)
nature = paper(
    "Anthropogenic Tarim Oases expansion beyond hydroclimate constraints enabled prosperity of the Silk Roads",
    "Aijun Sun, Menghan Qiu, Hui Zhao, et al.", "Nature Communications, Online First",
    "Springer Nature", "https://doi.org/10.1038/s41467-026-80011-y",
    "10.1038/s41467-026-80011-y", None, nature_abstract,
    "General top journal · social-science classification uncertain",
    publicationDate="2026-12-03", publicationDateSource="Nature Communications article page",
    abstractMode="full", originalAbstract=nature_abstract,
    abstractLicense="CC BY-NC-ND 4.0 verified on the publisher article page.", abstractUnavailableReason="",
    journalEdition="Nature Communications", jifQuartile="Not used for this rotation",
    indexSource="Official Nature Communications article page",
    tierNote="General-top-journal rotation; the official Nature Communications social-sciences listing includes the article.",
    socialScienceAssessment="uncertain",
    socialScienceReason="The study integrates archaeological and historical evidence about sociopolitical organization, irrigated agriculture, settlement, and trans-Eurasian exchange, but its primary environmental reconstruction makes its disciplinary classification cross-disciplinary rather than purely social scientific.",
)

old_issue = json.loads((root / "2026-12-01.json").read_text())
communication = deepcopy(next(g for g in old_issue["groups"] if g["id"] == "communication-issue"))
communication["collection"]["checkedAt"] = date
communication["collection"]["scopeNote"] = "Official Volume 36 Issue 4 remained the latest complete issue on 2026-12-08; all eight Original Articles were previously recommended and retain English summaries."
communication["papers"] = []
communication["target"] = 0

groups = [
    {"id":"ishow-speed","label":"甲亢哥访华","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused SSCI/SCIE JCR Q1-Q4 article directly tested IShowSpeed or a foreign influencer's China visit against fan attitude change, national image, or mediated intergroup contact. Previously registered direct and adjacent studies were not repeated."},
    {"id":"x-translation","label":"X自动翻译","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused peer-reviewed article directly tested X's built-in automatic translation and cross-language replies, reposts, interaction depth, or relationship formation. Translation-quality and unrelated translation-system studies were excluded."},
    {"id":"ai-wellbeing","label":"使用AI提升还是降低幸福感","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused direct workplace generative-AI journal article with independently verified Web of Science edition and JCR quartile passed screening today. Previously registered direct studies were not repeated."},
    {"id":"preprints","label":"Preprints · arXiv / SSRN / NBER","target":4,"sortBy":"topic-publication-date-desc","papers":[ssrn],"shortfallReason":"One unused SSRN paper directly studying AI-replacement anxiety, work motivation, meaningfulness, and mental well-being passed screening. No unused strict-relevance arXiv, SSRN, or NBER manuscript was verified for the dissertation, IShowSpeed, or X built-in translation topics."},
    communication,
    {"id":"general-science","label":"综合顶刊推荐","target":1,"sortBy":"publicationDate","rotationJournalId":"nature-communications","selectedJournalId":"nature-communications","papers":[nature]},
]

issue = {
    "schemaVersion":7,"layoutVersion":"compact-ideas-v1","date":date,
    "title":"Research ideas: reception, influencer visits, platform translation, and workplace AI",
    "summary":"One unused SSRN working paper directly links AI-replacement anxiety to worker motivation and well-being; Communication Theory's complete latest issue is retained with eight English summaries, and Nature Communications contributes one cross-disciplinary social-science selection.",
    "historyPolicy":"exclude-recommended","journalPolicy":"jcr-q1-q2-then-q3-q4-then-esci-then-other-peer-reviewed",
    "searchPlatforms":["Google Scholar","NBER","SSRN","arXiv"],
    "themeSearches":[
        {"topicId":"culture","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"Chinese mythology foreign audience reception values identification analogy","timeRange":"verified through 2026-12-08","purpose":"Dissertation screening","status":"no unused qualifying formal article or strict-relevance preprint"},
        {"topicId":"ishow-speed","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"IShowSpeed China tour fan attitudes national image mediated intergroup contact","timeRange":"verified through 2026-12-08","purpose":"Foreign-influencer screening","status":"no unused qualifying formal article or strict-relevance preprint"},
        {"topicId":"x-translation","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"X Twitter built-in automatic translation cross-language replies reposts interaction depth relationship formation","timeRange":"verified through 2026-12-08","purpose":"Platform-translation screening","status":"no unused direct formal article or strict-relevance preprint"},
        {"topicId":"ai-wellbeing","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"workplace generative AI employee wellbeing job satisfaction work engagement technostress burnout meaningful work autonomy productivity pressure","timeRange":"verified through 2026-12-08","purpose":"Workplace-AI screening","status":"one unused direct SSRN working paper selected; no unused qualifying formal article"},
    ],
    "periodicalChecks":[
        {"platform":"Oxford Academic official issue and Advance Access records","query":"Communication Theory latest complete issue and Advance Access","timeRange":"checked 2026-12-08","purpose":"Complete communication-top-journal issue","status":"Volume 36 Issue 4 remains the latest complete issue with eight Original Articles; all were previously recommended and retain English summaries"},
        {"platform":"Nature Communications official social-sciences listing and article record","query":"Nature Communications latest social-science research","timeRange":"checked 2026-12-08","purpose":"General top-journal rotation","status":"one open-access cross-disciplinary article published 2026-12-03 selected; social-science classification uncertainty displayed"},
    ],
    "verificationLog":[
        {"title":ssrn["title"],"identity":ssrn["doi"],"status":"verified","source":ssrn["abstractSource"]},
        {"title":nature["title"],"identity":nature["doi"],"status":"verified","source":nature["abstractSource"]},
    ],
    "searchNote":"Strict formal-topic slots were left vacant rather than filled with low-relevance or repeated articles. The SSRN paper is displayed separately and is not treated as peer-reviewed evidence; its English text is a substantial summary based on the repository abstract because reuse permission for verbatim republication was not established. The Nature Communications abstract is reproduced from the publisher under the verified CC BY-NC-ND 4.0 licence.",
    "shortfallReason":"Both dissertation slots, both IShowSpeed slots, both X-translation slots, both workplace-AI formal slots, and three preprint slots remain vacant after strict relevance, quality, and permanent-history screening.",
    "groups":groups,"coreTracking":[],"coreTrackingNote":"No new owner-submitted core-paper request was present.",
    "dissertation":{"title":"从被看见到被接收","timeRange":"New and high-relevance research verified through 2026-12-08","selectionNote":"No unused direct formal article passed both the dissertation relevance threshold and permanent-history check today.","historyCoverage":"Checked the public index and permanent recommendation registry after the 2026-11-17 reset; inaccessible private notes remain outside this coverage.","selectedPapers":[],"papers":[],"topPapers":[],"shortfallReason":"Both formal dissertation slots remain vacant after strict relevance and permanent-history deduplication."},
}

(root/f"{date}.json").write_text(json.dumps(issue,ensure_ascii=False,indent=2)+"\n")
index=json.loads((root/"index.json").read_text()); index=[x for x in index if x["date"]!=date]
count=sum(len(g.get("papers",[])) for g in groups)
index.insert(0,{"date":date,"title":issue["title"],"summary":issue["summary"],"edition":"正式第65期","count":count,"file":f"{date}.json"})
(root/"index.json").write_text(json.dumps(index,ensure_ascii=False,indent=2)+"\n")

state=json.loads((root/"rotation-state.json").read_text()); state["updatedAt"]=date
state["communication"]["ct"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,reason="Official Volume 36 Issue 4 remained the latest complete issue with eight Original Articles; all retain English summaries and prior recommendation links.")
state["communication"]["ct"].setdefault("issues",[]).append({"checkedAt":date,"url":"https://academic.oup.com/ct/issue/36/4","title":"Volume 36, Issue 4, November 2026","complete":True})
state["general"]["nature-communications"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,lastRecommendedDoi=nature["doi"],publicationDate="2026-12-03",socialScienceAssessment="uncertain",reason="Official Nature Communications social-sciences listing yielded a new cross-disciplinary archaeology, history, and human-environment Article published 2026-12-03; classification uncertainty is displayed.")
(root/"rotation-state.json").write_text(json.dumps(state,ensure_ascii=False,indent=2)+"\n")
print(root/f"{date}.json",count,len(communication["collection"]["toc"]))
