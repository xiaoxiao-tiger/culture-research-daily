import json
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "site/data"
date = "2026-11-30"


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
                 indexSource="Web of Science edition and stated Journal Citation Reports year, or an explicitly disclosed non-WoS record",
                 tierNote=f"{tier}. {reason}".strip(), **kwargs)


dissertation = [
    formal(
        "From Cultural Discount to the Co-construction of Meaning: Overseas Audience Decoding of Ne Zha Film Series",
        "Bing Li and Jing Wen", "Intelligent Visuals and Communication, 2(2), 34–49", "Porcelain Publishing",
        "https://doi.org/10.47297/ppiivc2026020204", "https://doi.org/10.47297/ppiivc2026020204", "culture",
        "Using text mining and semantic analysis of overseas IMDb reviews of Ne Zha (2019) and Ne Zha 2 (2025), this study classifies dominant, negotiated, and oppositional audience decoding. Overseas viewers recognized production quality and emotional expression, while cultural unfamiliarity, geopolitical projection, and disputes about the interpretation of traditional spiritual values produced negotiated or oppositional readings. The paper directly addresses reception of a Chinese mythic character and distinguishes comprehension problems from favorable evaluation, but it does not independently measure character identification or transmission intention.",
        "Dissertation · direct overseas-audience decoding evidence",
        tier="Downgrade tier 4: other peer-reviewed journal", edition="Other peer-reviewed", quartile="No verified JCR quartile",
        reason="No unused SSCI/SCIE Q1–Q4 or ESCI article matched the same Chinese-mythology and overseas-audience object; the journal was not represented as JCR-indexed.",
        publicationDate="2026-06-12", publicationDateSource="Publisher article record",
        abstractLicense="CC BY 4.0; publisher abstract was used only as evidence for this English summary"),
    formal(
        "A Study on the Cross-cultural Communication of Chinese Animated Films Using Python Text Mining: Insights from International Audience Reviews on Ne Zha 2",
        "Mingyuan Zhao", "Journal of Humanities, Arts and Social Science, 10(7), 818–827", "Hill Publishing Group",
        "https://doi.org/10.26855/jhass.2026.07.013", "https://doi.org/10.26855/jhass.2026.07.013", "culture",
        "This study analyzes Chinese- and English-language YouTube comments associated with international promotion of Ne Zha 2, using sentiment analysis, high-frequency term extraction, and semantic co-occurrence networks. It reports that concrete visual symbols can reduce cultural discount and support comprehension and acceptance, while routes to emotional resonance differ across cultural contexts. The evidence is directly relevant to foreign reception and cultural familiarity, although the published abstract does not report the number of comments, sampling window, validation procedure, or separate measures of liking, character identification, and sharing intention.",
        "Dissertation · direct international-audience reception evidence",
        tier="Downgrade tier 4: other peer-reviewed journal", edition="Other peer-reviewed", quartile="No verified JCR quartile",
        reason="The second slot could not be filled by an unused WoS-indexed article meeting the strict Chinese-mythology reception threshold; database and quartile claims were therefore not inferred.",
        publicationDate="2026-07-30", publicationDateSource="Publisher article record",
        abstractLicense="CC BY-NC-ND 4.0; this card uses an English summary rather than modifying the original abstract"),
]


ai = [
    formal(
        "Associations of managers’ AI literacy with innovative work behavior and work well-being through AI job crafting and psychological needs satisfaction",
        "Yoojin Jun", "Scientific Reports, Article in Press", "Springer Nature",
        "https://doi.org/10.1038/s41598-026-81207-4", "https://doi.org/10.1038/s41598-026-81207-4", "ai-wellbeing",
        "Survey data from 322 managers experienced with generative AI were analyzed with partial least squares structural equation modeling. AI literacy was positively associated with AI job crafting, which was positively associated with satisfaction of autonomy and competence needs. AI literacy, job crafting, and need satisfaction were also positively associated with innovative work behavior and work well-being, with statistically significant indirect associations. The study identifies a resource pathway through learned competence and job redesign, but its cross-sectional self-report design does not establish causal effects.",
        "Workplace AI and well-being · direct generative-AI evidence", tier="Primary tier: SCIE JCR Q1 (2025)", edition="SCIE", quartile="JCR Q1 (2025)",
        publicationDate="2026-11-17", publicationDateSource="Springer Nature article record",
        abstractLicense="CC BY 4.0; publisher abstract summarized"),
    formal(
        "Employee–AI Collaboration and Work Well-Being: The Roles of AI-Related Perceived Organizational Support, Workload, and Leader AI Symbolization",
        "Zhen Liu, Xiying Wang, Shimin Tu, Quanxing Lin, and Meixin Xu", "Behavioral Sciences, 16(11), 2081", "MDPI",
        "https://doi.org/10.3390/bs16112081", "https://doi.org/10.3390/bs16112081", "ai-wellbeing",
        "A two-wave questionnaire study of 335 employees in China estimates competing pathways from employee–AI collaboration to work well-being. Collaboration was positively associated with both AI-related perceived organizational support and workload: perceived support carried a favorable indirect association with well-being, whereas workload carried an unfavorable one. Leader AI symbolization strengthened the support pathway and weakened the workload pathway. The total association was positive, but reverse-direction checks and the single-source nonexperimental design preclude causal ordering.",
        "Workplace AI and well-being · direct double-edged-pathway evidence", tier="Primary tier: SSCI JCR Q2 (2024)", edition="SSCI", quartile="JCR Q2 (2024)",
        publicationDate="2026-11-03", publicationDateSource="MDPI version-of-record page",
        abstractLicense="CC BY 4.0; publisher abstract summarized"),
]


def preprint(title, authors, venue, url, doi, topic, abstract, posted, source_id):
    return paper(title, authors, venue, "SSRN", url, doi, topic, abstract,
                 f"Preprint · {topic} · 尚未完成期刊同行评审",
                 publicationType="preprint", peerReviewed=False, publicationStatus="preprint",
                 publicationDate=posted, publicationDateSource="SSRN record",
                 preprintId=source_id, tierNote="Preprint/working paper; JCR screening does not apply. 尚未完成期刊同行评审。",
                 abstractUnavailableReason="This is an English summary based on the SSRN abstract; it is not presented as the verbatim abstract.")


preprints = [
    preprint(
        "When Occupational Generative AI Exposure Becomes Replacement Threat: Worker Appraisal and Strain in Finland, Evidence from the Finnish ISSP 2025 Work Orientations Survey",
        "Samuel Bodunrin, Opeyemi Titus, and Henry Adeyemi Aluko", "SSRN working paper, 26 pages",
        "https://ssrn.com/abstract=7451460", "https://doi.org/10.2139/ssrn.7451460", "ai-wellbeing",
        "This working paper links an external ILO occupational generative-AI exposure index to the Finnish ISSP 2025 Work Orientations survey. Among 814 employed respondents, 739 had exact four-digit occupational matches and the fully adjusted analysis included 572 workers in 177 occupations. Greater occupational exposure was associated with stronger replacement worry, but not with affective job insecurity, cognitive job insecurity, or work stress in total-association models. The study separates objective task exposure from worker appraisal and shows that perceived replacement threat, rather than exposure alone, may be the more proximal strain mechanism.",
        "2026-09-12", "SSRN 7451460"),
]


old = json.loads((root / "2026-11-23.json").read_text())
jcmc = next(g for g in old["groups"] if g["id"] == "communication-issue")["collection"]
jcmc["checkedAt"] = date
for row in jcmc["toc"]:
    row["status"] = "previously-recommended"


groups = [
    {"id":"ishow-speed","label":"甲亢哥访华","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused formal paper directly examined IShowSpeed or a foreign influencer’s China visit as an intervention affecting foreign audiences’ attitudes toward China, national image, or intergroup contact. Domestic-audience foreign-wanghong studies and generic destination-image work were not substituted."},
    {"id":"x-translation","label":"X自动翻译","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused formal study directly tested X/Twitter built-in translation and cross-language replies, reposts, interaction depth, or relationship formation. Translation quality and general language-attitude studies were excluded."},
    {"id":"ai-wellbeing","label":"使用AI提升还是降低幸福感","target":2,"sortBy":"relevance-quality-date","papers":ai},
    {"id":"preprints","label":"Preprints · arXiv / SSRN / NBER","target":4,"sortBy":"topic-publication-date-desc","papers":preprints,"shortfallReason":"Only the workplace-AI topic produced an unused strict-relevance arXiv/SSRN/NBER candidate. The dissertation, IShowSpeed, and X-translation preprint slots remain vacant after cross-version and permanent-history deduplication; generic newer papers were excluded."},
    {"id":"communication-issue","label":"传播学顶刊推荐","target":0,"sortBy":"issue","unit":"issue","collection":jcmc,"papers":[]},
    {"id":"general-science","label":"综合顶刊推荐","target":1,"sortBy":"publicationDate","rotationJournalId":"science-advances","selectedJournalId":"science-advances","papers":[],"shortfallReason":"The current Science Advances issue was checked in full for social-science research. Its qualifying household-relocation study was already registered on 2026-11-18, and no newer unused social-science article was verified; the slot remains empty rather than duplicating it."},
]


issue = {
    "schemaVersion":7, "layoutVersion":"compact-ideas-v1", "date":date,
    "title":"Research ideas: reception, influencer visits, platform translation, and workplace AI",
    "summary":"Two direct Ne Zha reception papers with disclosed tier-4 downgrades, explicit IShowSpeed and X-translation vacancies, two Q1/Q2 workplace-AI papers, one strict preprint, the complete JCMC issue, and an explicit Science Advances vacancy.",
    "historyPolicy":"exclude-recommended", "journalPolicy":"jcr-q1-q2-then-q3-q4-then-esci-then-other-peer-reviewed",
    "searchPlatforms":["Google Scholar","NBER","SSRN","arXiv"],
    "themeSearches":[
        {"topicId":"culture","platform":"Publisher sites and scholarly indexes","query":"Ne Zha overseas audience decoding reception cultural discount emotional resonance","timeRange":"verified through 2026-11-30","purpose":"Dissertation screening","status":"two direct peer-reviewed papers; both tier-4 downgrades disclosed"},
        {"topicId":"ishow-speed","platform":"Publisher sites, arXiv, SSRN, NBER","query":"IShowSpeed China visit foreign audience attitudes national image parasocial contact","timeRange":"verified through 2026-11-30","purpose":"Foreign-influencer screening","status":"no unused strict-relevance formal paper or preprint"},
        {"topicId":"x-translation","platform":"Publisher sites, arXiv, SSRN, NBER","query":"X Twitter built-in translation cross-language replies reposts interaction relationships","timeRange":"verified through 2026-11-30","purpose":"Platform-translation screening","status":"no unused strict-relevance formal paper or preprint"},
        {"topicId":"ai-wellbeing","platform":"Publisher sites, PubMed, arXiv, SSRN, NBER","query":"workplace generative AI work well-being job crafting workload stress replacement threat","timeRange":"verified through 2026-11-30","purpose":"Workplace AI screening","status":"two Q1/Q2 formal papers and one separate SSRN working paper"},
    ],
    "periodicalChecks":[
        {"platform":"Oxford Academic","query":"Journal of Computer-Mediated Communication Volume 31 Issue 6","timeRange":"checked 2026-11-30","purpose":"Complete communication-top-journal issue","status":"complete issue remains two research articles; both displayed with English summaries and linked to prior recommendation dates"},
        {"platform":"Science Advances and PubMed","query":"Science Advances Volume 12 Issue 46 social-science research","timeRange":"checked 2026-11-30","purpose":"General top-journal rotation","status":"qualifying relocation study already registered; no unused replacement"},
    ],
    "searchNote":"Formal papers were screened in the required Web of Science/JCR order. Both dissertation selections are disclosed tier-4 downgrades because no unused WoS-indexed paper met the same direct mythology-reception threshold. The preprint section remains separate and explicitly identifies work that has not completed journal peer review. English text is a detailed summary based on publisher or repository abstracts unless an open license is stated; no rewritten text is presented as a verbatim original abstract.",
    "shortfallReason":"IShowSpeed has two vacancies, X translation has two, three preprint topic slots are vacant, and Science Advances has one vacancy after strict relevance and permanent deduplication.",
    "groups":groups, "coreTracking":[], "coreTrackingNote":"No new owner-submitted core-paper request was present.",
    "dissertation":{
        "title":"从被看见到被接收", "timeRange":"Current and high-relevance peer-reviewed research",
        "selectionNote":"Both papers directly analyze overseas or international audience reception of Ne Zha 2 and distinguish interpretive barriers from positive emotional or production evaluations. Both are tier-4 downgrades because no unused WoS-indexed direct alternative was verified.",
        "historyCoverage":"Checked the public index and permanent recommendation registry after the 2026-11-17 reset; inaccessible private notes are outside this coverage.",
        "selectedPapers":[p["doi"] for p in dissertation], "papers":dissertation,
        "topPapers":[{"doi":p["doi"],"reason":"Direct Ne Zha overseas-reception evidence; downgrade and evidence limitations are explicit."} for p in dissertation],
    },
}

(root / f"{date}.json").write_text(json.dumps(issue, ensure_ascii=False, indent=2) + "\n")
index = json.loads((root / "index.json").read_text())
index = [row for row in index if row["date"] != date]
count = len(dissertation) + sum(len(g.get("papers", [])) for g in groups)
index.insert(0, {"date":date,"title":issue["title"],"summary":issue["summary"],"edition":"正式第57期","count":count,"file":f"{date}.json"})
(root / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n")

state = json.loads((root / "rotation-state.json").read_text())
state["updatedAt"] = date
state["communication"]["jcmc"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,reason="Official Volume 31 Issue 6 remains complete with two research articles; both retain English summaries and prior recommendation links.")
state["general"]["science-advances"].update(lastAttemptAt=date,lastCheckedAt=date,status="no-new",reason="The current issue's qualifying social-science article was already registered on 2026-11-18; no newer unused item was verified.")
(root / "rotation-state.json").write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n")

print(root / f"{date}.json")
