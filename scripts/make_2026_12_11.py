import json
from copy import deepcopy
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "site/data"
date = "2026-12-11"

source = json.loads((root / "2026-12-04.json").read_text())
communication = deepcopy(next(g for g in source["groups"] if g["id"] == "communication-issue"))
communication["target"] = 0
communication["papers"] = []
communication["collection"]["checkedAt"] = date
communication["collection"]["url"] = "https://academic.oup.com/joc/issue/76/6"
communication["collection"]["complete"] = True
communication["collection"]["scopeNote"] = (
    "Oxford Academic still identifies Volume 76 Issue 6 as the current complete issue. "
    "The issue contains one Presidential Address, four Original Articles, one Forum contribution, and front matter; "
    "all substantive entries retain English summaries and prior recommendation links."
)
for entry in communication["collection"]["toc"]:
    if entry.get("status") == "new":
        entry["status"] = "previously-recommended"
        entry["recommendedDate"] = "2026-12-04"
        entry["reviewUrl"] = "?date=2026-12-04&view=daily"

groups = [
    {"id":"ishow-speed","label":"甲亢哥访华","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused SSCI/SCIE article directly tested IShowSpeed or a foreign influencer's China visit against fan attitude change, national image, or mediated intergroup contact. No lower-relevance substitute was used."},
    {"id":"x-translation","label":"X自动翻译","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused peer-reviewed article directly tested X's built-in automatic translation and cross-language replies, reposts, interaction depth, or relationship formation. Translation-system design and machine-translation quality papers were excluded."},
    {"id":"ai-wellbeing","label":"使用AI提升还是降低幸福感","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused direct workplace generative-AI journal article with verified Web of Science edition, JCR quartile, and an employee well-being outcome passed screening today. Adoption-only and technical-design studies were excluded; previously registered direct studies were not repeated."},
    {"id":"preprints","label":"Preprints · arXiv / SSRN / NBER","target":4,"sortBy":"topic-publication-date-desc","papers":[],"shortfallReason":"No unused strict-relevance arXiv, SSRN, or NBER manuscript was found for any of the four topics. Newer workplace-AI records focused on adoption or task inventories rather than well-being, and cross-language system designs reported no interaction-outcome study; previously recommended manuscripts were not repeated."},
    communication,
    {"id":"general-science","label":"综合顶刊推荐","target":1,"sortBy":"publicationDate","rotationJournalId":"science","selectedJournalId":"science","papers":[],"shortfallReason":"Science's current and recent records did not yield an unused qualifying social-science original research article, research review, or social-science data paper. News, features, editorials, and pure natural-science items were excluded."},
]

weekly = {
    "weekStart":"2026-12-05", "weekEnd":"2026-12-11",
    "topPapers":[
        {"title":"Stress and self-efficacy under artificial intelligence disruption: A mixed-methods study on the usage of artificial intelligence among Finnish workers","url":"https://doi.org/10.1177/14614448261488700","reason":"The week's strongest direct formal evidence on how workplace AI disruption relates to stress and self-efficacy, useful for separating strain from efficacy mechanisms."},
        {"title":"High Reach and Moderate Dissemination: The Reception of Ne Zha 2 and Identity Negotiation Among Chinese-New Zealand Children Under Cultural Adaptation Pressures","url":"https://doi.org/10.3389/fpsyg.2026.1897590","reason":"The clearest dissertation-facing study this week because it directly concerns overseas reception of a Chinese myth-derived character and distinguishes reach from further dissemination."},
        {"title":"Generative AI-driven uncertainty and employee AI use anxiety: a three-wave study","url":"https://doi.org/10.3389/fpsyt.2026.1984684","reason":"A three-wave employee study connects GenAI-driven uncertainty to later AI-use anxiety through technology complexity and insecurity, providing a temporally ordered workplace strain model."},
    ],
    "designImplications":"For the dissertation, measure exposure or comprehension separately from liking, character identification, identity negotiation, and dissemination intention. For workplace AI, distinguish stress, AI-use anxiety, self-efficacy, technology complexity, technology insecurity, meaningful work, and burnout rather than collapsing them into a single well-being score. For the influencer and translation ideas, retain vacancies until exposure-specific or platform-feature-specific outcomes become available.",
    "literatureUses":"The Ne Zha 2 study belongs in the overseas reception and cultural-adaptation section. The Finnish worker study supports the stress and self-efficacy mechanism subsection. The three-wave GenAI study supports a transactional-stress account and motivates temporal separation of uncertainty, mediators, and employee outcomes.",
    "openQuestions":"Direct causal evidence is still missing for IShowSpeed's China visits changing foreign fan attitudes and for X's built-in translation changing cross-language replies, reposts, interaction depth, or relationship formation. The dissertation also still needs clean tests of whether value congruence predicts character reception beyond cultural proximity and moral evaluation."
}

issue = {
    "schemaVersion":7,"layoutVersion":"compact-ideas-v1","date":date,
    "title":"Research ideas: reception, influencer visits, platform translation, and workplace AI",
    "summary":"No unused paper passed today's strict relevance, quality, publication-type, and permanent-history checks. The complete current Journal of Communication issue retains English summaries, and the Friday review synthesizes the strongest three papers from the past seven days.",
    "historyPolicy":"exclude-recommended","journalPolicy":"jcr-q1-q2-then-q3-q4-then-esci-then-other-peer-reviewed",
    "searchPlatforms":["Google Scholar","NBER","SSRN","arXiv"],
    "themeSearches":[
        {"topicId":"culture","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"Chinese mythology foreign audience reception values identification analogy","timeRange":"verified through 2026-12-11","purpose":"Dissertation screening","status":"no unused qualifying formal article or strict-relevance preprint"},
        {"topicId":"ishow-speed","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"IShowSpeed China visit fan attitudes national image mediated intergroup contact","timeRange":"verified through 2026-12-11","purpose":"Foreign-influencer screening","status":"no unused qualifying formal article or strict-relevance preprint"},
        {"topicId":"x-translation","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"X Twitter built-in automatic translation cross-language replies reposts interaction depth relationship formation","timeRange":"verified through 2026-12-11","purpose":"Platform-translation screening","status":"no unused direct formal article or strict-relevance preprint; non-evaluated technical designs excluded"},
        {"topicId":"ai-wellbeing","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"workplace generative AI employee wellbeing job satisfaction work engagement technostress burnout meaningful work autonomy productivity pressure","timeRange":"verified through 2026-12-11","purpose":"Workplace-AI screening","status":"no unused qualifying formal article or strict-relevance preprint; adoption-only records excluded"},
    ],
    "periodicalChecks":[
        {"platform":"Oxford Academic official issue page","query":"Journal of Communication current complete issue","timeRange":"checked 2026-12-11","purpose":"Complete communication-top-journal issue","status":"Volume 76 Issue 6 remains current and complete with one Presidential Address, four Original Articles, one Forum contribution, and front matter; all substantive items retain English summaries"},
        {"platform":"Science official journal records and recent issue index","query":"Science latest social-science research","timeRange":"checked 2026-12-11","purpose":"General top-journal rotation","status":"no unused qualifying social-science original research, review, or data paper"},
    ],
    "verificationLog":[
        {"title":"Journal of Communication, Volume 76, Issue 6, December 2026","identity":"official issue","status":"complete issue reverified","source":"https://academic.oup.com/joc/issue/76/6"},
        {"title":"Science current and recent records","identity":"official journal rotation","status":"checked; no qualifying unused candidate","source":"https://www.science.org/journal/science"},
    ],
    "searchNote":"Strict vacancies were preserved instead of adding lower-relevance or repeated papers. Journal of Communication Volume 76 Issue 6 was rechecked on Oxford Academic and retains English summaries for every substantive entry. The Friday weekly review is based only on papers published in the site's 2026-12-05 through 2026-12-11 archive.",
    "shortfallReason":"Both dissertation slots, both IShowSpeed slots, both X-translation slots, both workplace-AI formal slots, all four preprint slots, and the Science slot remain vacant after strict relevance, quality, publication-type, and permanent-history screening.",
    "groups":groups,"coreTracking":[],"coreTrackingNote":"No owner-submitted core-paper request is present in core-papers.json.",
    "dissertation":{"title":"从被看见到被接收","timeRange":"New and high-relevance research verified through 2026-12-11","selectionNote":"No unused direct formal article passed both the dissertation relevance threshold and permanent-history check today.","historyCoverage":"Checked the public index and permanent recommendation registry after the 2026-11-17 reset; inaccessible private notes remain outside this coverage.","selectedPapers":[],"papers":[],"topPapers":[],"shortfallReason":"Both formal dissertation slots remain vacant after strict relevance and permanent-history deduplication."},
    "weeklyReview":weekly,
}
(root / f"{date}.json").write_text(json.dumps(issue, ensure_ascii=False, indent=2) + "\n")

index = json.loads((root / "index.json").read_text())
index = [x for x in index if x["date"] != date]
index.insert(0,{"date":date,"title":issue["title"],"summary":issue["summary"],"edition":"正式第68期","count":0,"file":f"{date}.json"})
(root / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n")

state = json.loads((root / "rotation-state.json").read_text()); state["updatedAt"] = date
state["communication"]["joc"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,reason="Oxford Academic still identifies Volume 76 Issue 6 as the current complete issue; all substantive entries retain English summaries and prior recommendation links.")
state["communication"]["joc"].setdefault("issues",[]).append({"checkedAt":date,"url":"https://academic.oup.com/joc/issue/76/6","title":"Volume 76, Issue 6, December 2026","complete":True})
state["general"]["science"].update(lastAttemptAt=date,lastCheckedAt=date,status="checked-no-new",reason="Science current and recent records did not yield an unused qualifying social-science original research article, research review, or data paper.")
(root / "rotation-state.json").write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n")
print(root / f"{date}.json", len(communication["collection"]["toc"]))
