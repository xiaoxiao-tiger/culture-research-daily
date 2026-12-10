import json
from copy import deepcopy
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "site/data"
date = "2026-12-10"


def compact_paper(title, authors, venue, source, url, doi, topic, abstract, category, **extra):
    item = {
        "title": title, "titleZh": "Not displayed", "authors": authors, "year": 2026,
        "venue": venue, "source": source, "category": category,
        "evidence": "Publisher record, article text, and publication metadata verified",
        "takeaway": abstract, "theory": "See the linked article.",
        "data": "See the linked article.", "method": "See the linked article.",
        "results": abstract, "relevance": "Direct evidence under the strict topic hierarchy.",
        "limitations": "See the linked source for design-specific limitations.",
        "url": url, "doi": doi, "topicIds": [topic] if topic else [],
        "abstractMode": "full", "originalAbstract": abstract, "abstractEn": abstract,
        "abstractSource": url, "abstractUnavailableReason": "",
        "readingPriority": "normal", "priorityReason": "Strict relevance and quality screening.",
        "readingUse": "Compact evidence briefing.",
        "researchConnection": "Directly examines workplace generative-AI uncertainty and employee AI-use anxiety.",
        "publicationType": "journal", "peerReviewed": True, "publicationStatus": "published",
    }
    item.update(extra)
    return item


frontiers_abstract = (
    "Background: Workplace adoption of generative artificial intelligence (GenAI) can create uncertainty about tasks, skill requirements, and job continuity. "
    "AI use anxiety refers here to technology-specific apprehension about using AI at work; its clinical significance was not assessed. Drawing on transactional stress theory, this study examines whether generative AI-driven uncertainty is associated with subsequent AI use anxiety through technology complexity and technology insecurity and whether self-assessed AI knowledge conditions these associations.\n\n"
    "Methods: We tested the proposed model using a three-wave, time-lagged survey of 765 employees in China, with 15-day intervals between waves. Prior work-related GenAI use was an eligibility criterion, and eligibility relied on unverified self-selection.\n\n"
    "Results: Generative AI-driven uncertainty was positively associated with both technology complexity and technology insecurity, which were subsequently positively associated with AI use anxiety. The uncertainty–technology complexity association and the corresponding conditional indirect association with AI use anxiety were stronger at higher levels of self-assessed AI knowledge. Moderation of the technology insecurity pathway was not statistically significant.\n\n"
    "Conclusion: Generative AI-driven uncertainty showed positive indirect associations with later AI use anxiety through technology complexity and technology insecurity. The uncertainty–technology complexity association was stronger at higher levels of self-assessed AI knowledge. These findings concern technology-specific apprehension in this sample and should not be interpreted as responses to a documented organizational implementation."
)
frontiers = compact_paper(
    "Generative AI-driven uncertainty and employee AI use anxiety: a three-wave study",
    "Xiaokai Li, Yuhan Gu, and Juntao Wei", "Frontiers in Psychiatry, 17, 1984684",
    "Frontiers", "https://doi.org/10.3389/fpsyt.2026.1984684", "10.3389/fpsyt.2026.1984684",
    "ai-wellbeing", frontiers_abstract,
    "Workplace AI and well-being · SSCI · 2025 JCR Q2",
    abstractLicense="CC BY; verbatim author abstract reproduced from the publisher article.",
    journalEdition="SSCI", jifQuartile="Q2", jcrYear=2025,
    indexSource="Frontiers journal facts page and 2025 JCR metrics table published in 2026",
    tierNote="Tier 1: SSCI, 2025 JCR Q2; no downgrade used.",
    publicationDate="2026-12-04", publicationDatePrecision="day",
    publicationDateSource="Frontiers publisher record",
)


old_1126 = json.loads((root / "2026-11-26.json").read_text())
old_1203 = json.loads((root / "2026-12-03.json").read_text())
groups_1126 = {g["id"]: g for g in old_1126["groups"]}
groups_1203 = {g["id"]: g for g in old_1203["groups"]}
entries = {}
for group in (groups_1126["communication-issue"], groups_1203["communication-issue"]):
    for entry in group["collection"]["toc"]:
        entry = deepcopy(entry)
        if entry.get("status") == "new":
            entry["status"] = "previously-recommended"
            entry["recommendedDate"] = group["collection"].get("checkedAt", "2026-12-03")
            entry["reviewUrl"] = f"?date={entry['recommendedDate']}&view=daily"
        entries[entry["title"]] = entry

navigating_summary = (
    "A patchwork digital autoethnography combined with multimodal critical discourse analysis examines Instagram posts using #EcoAnxiety and #ClimateAnxiety. "
    "The study identifies three recurring repertoires: emotional confession by eco-influencers, psychoeducational slideshows that validate eco-anxiety while inviting political action, and satirical posts that challenge therapeutic framing and toxic positivity. "
    "These repertoires position viewers as mindful self-managers, empowered eco-worriers, or satirical critics. The findings reject a simple opposition between individualized coping and collective politics, showing how platformed affective pedagogy can both personalize distress and support political endurance and solidarity."
)
entries["Navigating Ecological Distress: A Multimodal Ethnography of #EcoAnxiety and #ClimateAnxiety on Instagram"] = {
    "title": "Navigating Ecological Distress: A Multimodal Ethnography of #EcoAnxiety and #ClimateAnxiety on Instagram",
    "url": "https://doi.org/10.1177/20563051261504498", "doi": "10.1177/20563051261504498", "articleType": "Research article", "status": "new",
    "abstractEn": navigating_summary,
    "abstractSource": "https://journals.sagepub.com/doi/abs/10.1177/20563051261504498",
    "abstractNote": "English summary based on publisher abstract; not a verbatim abstract.",
}
entries["Erratum to “Sharing the Alternative: The Role of Digital Platforms for Alternative News-Sharing Behavior”"] = {
    "title": "Erratum to “Sharing the Alternative: The Role of Digital Platforms for Alternative News-Sharing Behavior”",
    "url": "https://doi.org/10.1177/20563051261497545", "articleType": "Correction", "status": "non-research",
    "abstractEn": "This item is an erratum to the named article and is listed to preserve the complete official issue contents; it is not counted as a new research recommendation.",
    "abstractSource": "https://journals.sagepub.com/toc/SMS/current",
}
entries["Corrigendum to “Institutionalized Sharenting: Industry Dynamics Shaping Children’s Visibility in Influencer Content”"] = {
    "title": "Corrigendum to “Institutionalized Sharenting: Industry Dynamics Shaping Children’s Visibility in Influencer Content”",
    "url": "https://doi.org/10.1177/20563051261515475", "articleType": "Correction", "status": "non-research",
    "abstractEn": "This item is a corrigendum to the named article and is listed to preserve the complete official issue contents; it is not counted as a new research recommendation.",
    "abstractSource": "https://journals.sagepub.com/toc/SMS/current",
}

official_order = [
    "Digital Migration and Cross-Cultural Adaptation: #CatTax Culture as a Bridge for TikTok Refugees on Rednote",
    "Seeing Is Believing? Most People Struggle to Detect AI-Generated Images",
    "Webs of Ainu Mosir: Indigenous Creative Networks on YouTube",
    "Social Media Platform Repertoires in Everyday Life: Measuring Social Media Use With Passive Metering",
    "Algorithms of Injustice: An Ethnographic Content Analysis of Black Youth’s Experiences with Racial Trauma Online",
    "Automated Influence: How Social Bots Reshape Discursive Opportunities in Online Activism",
    "Careful Dis/Connection: Bringing Digital (Inter)Dependent Relations Out From the Shadows of Autonomy",
    "Do Experts Agree About Misinformation? Evidence From Three Annual Surveys",
    "Exploring the Predictors and Outcomes of Perceived Algorithm Responsiveness in Social Media Feeds: Combining Longitudinal and Computational Methods",
    "Women Sustaining TikTok as Supplementary Information Infrastructure for Flexible Work Arrangements: Gendered Conditions, Community and Surveillance",
    "Erratum to “Sharing the Alternative: The Role of Digital Platforms for Alternative News-Sharing Behavior”",
    "Scripted Intimacy: Constructing Human–AI Intimacy on the Chinese Role-Play Platform XingYe",
    "“I Share Your Sentiment”—A Longitudinal Study of Facebook Post Sentiment and Sharing",
    "Correctness Costs Credibility? The Emotional Loop in AI-Powered Fact-Checking",
    "Fandom Rupture in the Movement Society: Reactive Collective Participation Through Affective Practices",
    "Navigating Ecological Distress: A Multimodal Ethnography of #EcoAnxiety and #ClimateAnxiety on Instagram",
    "Managing Visibility in the Gray Zone: Quasi-Visibility and the Relational Practice of Algorithmic Resistance",
    "Virtual Reality Live-Streaming in China: Mandated Social Presence and Civilised Body",
    "Toxicity in Context: Community Toxicity,Partisan Identity,and Political Engagement on Reddit",
    "Corrigendum to “Institutionalized Sharenting: Industry Dynamics Shaping Children’s Visibility in Influencer Content”",
]
missing = [title for title in official_order if title not in entries]
if missing:
    raise RuntimeError(f"Missing SMS entries: {missing}")

communication = {
    "id": "communication-issue", "label": "传播学顶刊推荐", "target": 1, "sortBy": "issue", "unit": "issue",
    "collection": {
        "journalId": "sms", "journalName": "Social Media + Society", "kind": "issue",
        "title": "Volume 12, Issue 4, October–December 2026",
        "url": "https://journals.sagepub.com/toc/SMS/current", "checkedAt": date, "complete": True,
        "scopeNote": "Official SAGE current issue verified as 18 research articles plus two corrections. Every entry carries an English abstract summary or correction note; one previously omitted research article is newly registered.",
        "toc": [entries[title] for title in official_order],
    },
    "papers": [compact_paper(
        official_order[15], "Christian A. Palacios Haugestad", "Social Media + Society, 12(4)", "SAGE",
        "https://doi.org/10.1177/20563051261504498", "10.1177/20563051261504498", "", navigating_summary,
        "Communication top journal · current complete issue reconciliation",
        abstractMode="summary", originalAbstract="",
        abstractLicense="No verbatim abstract is reproduced; English summary based on the publisher abstract.",
        abstractUnavailableReason="English summary based on publisher abstract; no verbatim republication is claimed.",
        journalEdition="SSCI", jifQuartile="Q1", indexSource="Repository journals.json and official SAGE current-issue page",
        publicationDate="2026-11-26", publicationDateSource="SAGE publisher record",
        researchConnection="Newly reconciled research article in the complete rotating communication-journal issue.",
    )],
}

groups = [
    {"id":"ishow-speed","label":"甲亢哥访华","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused SSCI/SCIE article directly tested IShowSpeed or a foreign influencer's China visit against fan attitude change, national image, or mediated intergroup contact; no lower-relevance substitute was used."},
    {"id":"x-translation","label":"X自动翻译","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused peer-reviewed article directly tested X's built-in automatic translation and cross-language replies, reposts, interaction depth, or relationship formation; machine-translation quality studies were excluded."},
    {"id":"ai-wellbeing","label":"使用AI提升还是降低幸福感","target":2,"sortBy":"relevance-quality-date","papers":[frontiers],"shortfallReason":"One direct Tier-1 article passed screening. The second slot remains vacant because no other unused direct article passed both relevance and independently stated Web of Science/JCR requirements."},
    {"id":"preprints","label":"Preprints · arXiv / SSRN / NBER","target":4,"sortBy":"topic-publication-date-desc","papers":[],"shortfallReason":"No unused strict-relevance arXiv, SSRN, or NBER manuscript was found for any of the four topics after permanent-history deduplication; previously recommended manuscripts were not repeated."},
    communication,
    {"id":"general-science","label":"综合顶刊推荐","target":1,"sortBy":"publicationDate","rotationJournalId":"nature","selectedJournalId":"nature","papers":[],"shortfallReason":"Nature's current social-sciences page contained no unused qualifying social-science research article. A public-opinion Perspective was excluded because this slot requires research, research review, or social-science data, and a dog palaeogenomics article was not used as social-science evidence."},
]

issue = {
    "schemaVersion":7,"layoutVersion":"compact-ideas-v1","date":date,
    "title":"Research ideas: reception, influencer visits, platform translation, and workplace AI",
    "summary":"One new SSCI Q2 workplace-AI article and one previously omitted Social Media + Society research article are added; strict topic and preprint vacancies remain explicit, and the complete 18-article plus two-correction communication-journal issue is displayed with English summaries.",
    "historyPolicy":"exclude-recommended","journalPolicy":"jcr-q1-q2-then-q3-q4-then-esci-then-other-peer-reviewed",
    "searchPlatforms":["Google Scholar","NBER","SSRN","arXiv"],
    "themeSearches":[
        {"topicId":"culture","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"Chinese mythology foreign audience reception values identification analogy","timeRange":"verified through 2026-12-10","purpose":"Dissertation screening","status":"no unused qualifying formal article or strict-relevance preprint"},
        {"topicId":"ishow-speed","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"IShowSpeed China visit fan attitudes national image mediated intergroup contact","timeRange":"verified through 2026-12-10","purpose":"Foreign-influencer screening","status":"no unused qualifying formal article or strict-relevance preprint"},
        {"topicId":"x-translation","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"X Twitter built-in automatic translation cross-language replies reposts interaction depth relationship formation","timeRange":"verified through 2026-12-10","purpose":"Platform-translation screening","status":"no unused direct formal article or strict-relevance preprint"},
        {"topicId":"ai-wellbeing","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"workplace generative AI employee wellbeing job satisfaction work engagement technostress burnout meaningful work autonomy productivity pressure","timeRange":"verified through 2026-12-10","purpose":"Workplace-AI screening","status":"one unused direct SSCI 2025 JCR Q2 article selected; no downgrade used"},
    ],
    "periodicalChecks":[
        {"platform":"SAGE official current-issue page","query":"Social Media + Society current complete issue","timeRange":"checked 2026-12-10","purpose":"Complete communication-top-journal issue","status":"Volume 12 Issue 4 verified complete with 18 research articles and two corrections; one omitted research article newly registered"},
        {"platform":"Nature official social-sciences page","query":"Nature latest social-science research","timeRange":"checked 2026-12-10","purpose":"General top-journal rotation","status":"no unused qualifying social-science research article"},
    ],
    "verificationLog":[
        {"title":frontiers["title"],"identity":"DOI:10.3389/fpsyt.2026.1984684","status":"verified","source":frontiers["url"]},
        {"title":official_order[15],"identity":"DOI:10.1177/20563051261504498","status":"verified","source":"https://journals.sagepub.com/doi/abs/10.1177/20563051261504498"},
    ],
    "searchNote":"Strict vacancies were preserved instead of adding lower-relevance papers. Frontiers in Psychiatry is identified by the publisher as SSCI and 2025 JCR Q2; its CC BY abstract is reproduced with attribution. The Social Media + Society issue was reconciled against the official current-issue page and now displays all 18 research articles plus two corrections, each with an English summary or correction note.",
    "shortfallReason":"Both dissertation slots, both IShowSpeed slots, both X-translation slots, one workplace-AI slot, all four preprint slots, and the Nature slot remain vacant after strict relevance, quality, publication-type, and permanent-history screening.",
    "groups":groups,"coreTracking":[],"coreTrackingNote":"No owner-submitted core-paper request is present in core-papers.json.",
    "dissertation":{"title":"从被看见到被接收","timeRange":"New and high-relevance research verified through 2026-12-10","selectionNote":"No unused direct formal article passed both the dissertation relevance threshold and permanent-history check today.","historyCoverage":"Checked the public index and permanent recommendation registry after the 2026-11-17 reset; inaccessible private notes remain outside this coverage.","selectedPapers":[],"papers":[],"topPapers":[],"shortfallReason":"Both formal dissertation slots remain vacant after strict relevance and permanent-history deduplication."},
}
(root / f"{date}.json").write_text(json.dumps(issue, ensure_ascii=False, indent=2) + "\n")

index = json.loads((root / "index.json").read_text())
index = [x for x in index if x["date"] != date]
index.insert(0,{"date":date,"title":issue["title"],"summary":issue["summary"],"edition":"正式第67期","count":2,"file":f"{date}.json"})
(root / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n")

state = json.loads((root / "rotation-state.json").read_text()); state["updatedAt"] = date
state["communication"]["sms"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,reason="Official SAGE current issue verified as Volume 12 Issue 4 with 18 research articles plus two corrections; all entries carry English summaries or correction notes, and one previously omitted research article was registered.")
state["communication"]["sms"].setdefault("issues",[]).append({"checkedAt":date,"url":"https://journals.sagepub.com/toc/SMS/current","title":"Volume 12, Issue 4, October–December 2026","complete":True})
state["general"]["nature"].update(lastAttemptAt=date,lastCheckedAt=date,status="checked-no-new",reason="No unused qualifying social-science research article passed screening on Nature's official social-sciences page; non-eligible Perspective and natural-science items were excluded.")
(root / "rotation-state.json").write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n")
print(root / f"{date}.json", len(communication["collection"]["toc"]))
