import json
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "site/data"
date = "2026-12-06"


def paper(title, authors, doi, abstract, **extra):
    url = f"https://doi.org/{doi}"
    item = {
        "title": title, "titleZh": "Not displayed", "authors": authors, "year": 2026,
        "venue": "Frontiers in Psychology, 17", "source": "Frontiers in Psychology",
        "category": "Dissertation · direct or adjacent evidence · SSCI JCR Q1",
        "evidence": "Publisher record, peer-review status, DOI, and CC BY licence verified",
        "takeaway": abstract, "theory": "See the linked article.", "data": "See the linked article.",
        "method": "See the linked article.", "results": abstract,
        "relevance": "Direct or explicitly labeled adjacent evidence under the strict dissertation hierarchy.",
        "limitations": "See the linked source for design-specific limitations.",
        "url": url, "doi": doi, "topicIds": ["culture"], "abstractMode": "full",
        "originalAbstract": abstract, "abstractEn": abstract, "abstractSource": url,
        "abstractLicense": "CC BY; licence verified on the publisher article page.",
        "abstractUnavailableReason": "", "readingPriority": "normal",
        "priorityReason": "Strict relevance and quality screening.", "readingUse": "Compact evidence briefing.",
        "researchConnection": "Relevant to cross-cultural reception, cultural representation, identification, or dissemination intention.",
        "publicationType": "journal", "peerReviewed": True, "publicationStatus": "online-first",
        "journalEdition": "SSCI", "jifQuartile": "Q1",
        "indexSource": "Frontiers journal facts page verifies Web of Science Social Science Citation Index (SSCI)",
        "quartileSource": "Frontiers impact table following the 2026 release of JCR 2025 reports JIF rank quartile Q1; SJR and CAS rankings were not substituted",
        "tierNote": "Tier 1: SSCI JCR Q1; no downgrade used.",
    }
    item.update(extra)
    return item


nezha_abstract = (
    "This study draws on diaspora identity, uses and gratifications, and acculturation theory.to explore the mechanisms of cross-cultural communication in the traditional Chinese mythological animated film Ne Zha 2. "
    "Using a sample of Chinese-New Zealand primary school children (N=248) to construct a predictive pathway on audience psychology and behaviour. Audience viewing habits, comprehension levels, cultural cognition, and emotional resonance positively predict cultural identity. "
    "At the same time, linguistic barriers act as a negative constraint. However, although Ne Zha 2 achieved an extremely high level of passive exposure (98.0%) within the private sphere of Chinese families, the participating children displayed a moderate willingness to recommend the film to their friends in New Zealand (with a composite CE mean of 3.366 and a recommendation item mean of 3.315). "
    "The findings highlight the complex processes of identity negotiation exhibited by young people in the diaspora when exposed to their home country's animated films. However, it is worth noting that observed relationships represent statistical predictions and associative pathways rather than established causal mechanisms because of a cross-sectional design."
)

dai_abstract = (
    "Introduction: Cross-media versions can change how audiences perceive cultural details, judge their credibility, and relate to the represented culture. This study examined how the documented history and presentation of the Dai narrative Zhao Shutun correspond to these distinct audience responses. "
    "Methods: Study 1 reconstructed 14 publication and adaptation events from 1956 to 1965 and coded 75 source-locatable propositions across nine cultural-symbol categories and five transformation strategies. Study 2 used a within-participant design in which 359 university students viewed a 1958 textual edition, a 1957 pictorial adaptation, and a 1963 puppet animation in six prespecified orders; 347 participants were retained. Adjusted random-intercept mixed-effects models compared media vividness, narrative engagement, mental representation of Dai culture, perceived cultural authenticity, and identification with Dai culture. A second model estimated within-person and between-person associations with identification. "
    "Results: Historical strategies varied by cultural-symbol category (Cramer's V=.688, permutation p=.0028), with retention concentrated in ethnic identity and narrative form, reinterpretation in religious elements, and state embedding in institutional and national-circulation material. Relative to text, animation had higher adjusted scores for vividness (b=.797), engagement (b=.656), and mental representation (b=.673), and a lower authenticity score (b=−.300, 95% CI [−.384, −.216], p<.001). The pictorial condition had higher vividness (b=.469), engagement (b=.357), representation (b=.423), and identification (b=.356) than text. Its authenticity contrast was not statistically significant (b=−.056, 95% CI [−.140, .028], p=.193). Engagement, representation, and authenticity were positively associated with identification at both within-person and between-person levels. "
    "Discussion: Across these historical presentations, greater visual and audiovisual vividness coincided with stronger self-reported cultural representation and identification, while animation received lower authenticity ratings. The findings show that perceptual access, perceived cultural credibility, and identification can diverge, underscoring the value of examining these audience responses together when studying cross-media cultural heritage."
)

dissertation_papers = [
    paper(
        "High Reach and Moderate Dissemination: The Reception of Ne Zha 2 and Identity Negotiation Among Chinese-New Zealand Children Under Cultural Adaptation Pressures",
        "Guangyu Xie", "10.3389/fpsyg.2026.1897590", nezha_abstract,
        publicationDate="2026-11-30", publicationDateSource="Publisher record; accepted 2026-11-30 and online record verified 2026-12-06",
        relevance="Direct evidence on reception of a Chinese mythological character narrative, separating comprehension, cultural cognition, emotional resonance, identity, and recommendation intention; the sample is diasporic Chinese children rather than non-Chinese foreign audiences.",
    ),
    paper(
        "How Different Versions and Cross-Media Presentations Shape Audiences' Mental Representations of Dai Culture, Authenticity Judgments, and Identification with Dai Culture",
        "Ruiqi Li and Sang Seong Goh", "10.3389/fpsyg.2026.1968280", dai_abstract,
        publicationDate="2026-12-02", publicationDateSource="Publisher record; accepted 2026-12-02 and online record verified 2026-12-06",
        category="Dissertation · adjacent mechanism evidence · SSCI JCR Q1",
        relevance="Adjacent mechanism evidence that explicitly separates cultural mental representation, authenticity judgment, and identification across textual, pictorial, and animated versions; it does not test foreign reception of Chinese mythology.",
    ),
]

old_cr = json.loads((root / "2026-11-22.json").read_text())["groups"]
old_cr = next(g for g in old_cr if g["id"] == "communication-issue")["collection"]["toc"]
cr_toc = [dict(x, status="previously-recommended", recommendedDate="2026-11-22", reviewUrl="?date=2026-11-22") for x in old_cr]

groups = [
    {"id":"ishow-speed","label":"甲亢哥访华","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused SSCI/SCIE JCR Q1-Q4 article directly tested IShowSpeed or a foreign influencer's China visit against fan attitude change, national image, or mediated intergroup contact. Previously registered direct studies were not repeated."},
    {"id":"x-translation","label":"X自动翻译","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused peer-reviewed article directly tested X's built-in automatic translation and cross-language replies, reposts, interaction depth, or relationship formation. Translation-quality and generic multilingual-computing studies were excluded."},
    {"id":"ai-wellbeing","label":"使用AI提升还是降低幸福感","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused direct workplace generative-AI article with independently verified Web of Science edition and JCR quartile passed screening today. Previously registered direct studies were not repeated."},
    {"id":"preprints","label":"Preprints · arXiv / SSRN / NBER","target":4,"sortBy":"topic-publication-date-desc","papers":[],"shortfallReason":"No unused arXiv, SSRN, or NBER manuscript passed the strict topic threshold for the dissertation, IShowSpeed, X built-in translation, or workplace AI well-being. Generic national-image, multilingual-computing, and already registered workplace-AI manuscripts were excluded."},
    {"id":"communication-issue","label":"传播学顶刊推荐","target":0,"sortBy":"issue","unit":"issue","collection":{"journalId":"cr","journalName":"Communication Research","kind":"issue","title":"Volume 53, Issue 8, December 2026 · Pro-Social Media Effects","url":"https://journals.sagepub.com/toc/crx/current","checkedAt":date,"complete":True,"toc":cr_toc},"papers":[]},
    {"id":"general-science","label":"综合顶刊推荐","target":1,"sortBy":"publicationDate","rotationJournalId":"science-advances","selectedJournalId":"science-advances","papers":[],"shortfallReason":"Science Advances Volume 12 Issue 49 was checked. No unused qualifying social-science original research article or review was verified; the language-coordination Focus item was not treated as a research article."},
]

issue = {
    "schemaVersion":7, "layoutVersion":"compact-ideas-v1", "date":date,
    "title":"Research ideas: reception, influencer visits, platform translation, and workplace AI",
    "summary":"Two new SSCI JCR Q1 dissertation papers, strict vacancies for the three research ideas and preprints, a complete Communication Research issue check, and no qualifying Science Advances selection.",
    "historyPolicy":"exclude-recommended", "journalPolicy":"jcr-q1-q2-then-q3-q4-then-esci-then-other-peer-reviewed",
    "searchPlatforms":["Google Scholar","NBER","SSRN","arXiv"],
    "themeSearches":[
        {"topicId":"culture","platform":"Publisher sites and scholarly indexes","query":"Chinese mythology foreign audience reception comprehension identity recommendation cross-media authenticity","timeRange":"verified through 2026-12-06","purpose":"Dissertation screening","status":"two new SSCI JCR Q2 online-first articles selected"},
        {"topicId":"ishow-speed","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"IShowSpeed China tour fan attitudes national image mediated intergroup contact","timeRange":"verified through 2026-12-06","purpose":"Foreign-influencer screening","status":"no unused strict-relevance formal article or preprint"},
        {"topicId":"x-translation","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"X Twitter built-in automatic translation cross-language replies reposts interaction depth relationship formation","timeRange":"verified through 2026-12-06","purpose":"Platform-translation screening","status":"no unused direct formal article or strict-relevance preprint"},
        {"topicId":"ai-wellbeing","platform":"Publisher sites, indexes, arXiv, SSRN, NBER","query":"workplace generative AI employee wellbeing job satisfaction burnout meaningful work autonomy productivity pressure","timeRange":"verified through 2026-12-06","purpose":"Workplace-AI screening","status":"no unused direct formal article or strict-relevance preprint"},
    ],
    "periodicalChecks":[
        {"platform":"SAGE official issue page","query":"Communication Research current issue","timeRange":"checked 2026-12-06","purpose":"Complete communication-top-journal issue","status":"Volume 53 Issue 8 remains complete with five substantive research or review articles; all link to prior recommendations and retain English summaries"},
        {"platform":"Science Advances official current issue","query":"Science Advances Volume 12 Issue 49 social-science research","timeRange":"checked 2026-12-06","purpose":"General top-journal rotation","status":"no newly verified unrecommended qualifying social-science article"},
    ],
    "verificationLog":[{"title":p["title"],"identity":p["doi"],"status":"verified","source":p["abstractSource"]} for p in dissertation_papers],
    "searchNote":"Both formal selections are Tier 1 SSCI JCR Q1 under the 2026 release of JCR 2025 and did not require downgrade. Their publisher pages identify original research, peer review, DOI records, and CC BY reuse terms. The first is direct but uses a Chinese-diaspora child sample; the second is explicitly adjacent mechanism evidence. All other topic slots remain vacant rather than being filled with low-relevance material.",
    "shortfallReason":"Both IShowSpeed slots, both X-translation slots, both workplace-AI slots, all four preprint slots, and the Science Advances slot remain vacant after strict relevance, quality, and permanent-history screening.",
    "groups":groups, "coreTracking":[], "coreTrackingNote":"No new owner-submitted core-paper request was present.",
    "dissertation":{"title":"从被看见到被接收","timeRange":"Newly accepted or online-first records verified through 2026-12-06","selectionNote":"Two new SSCI JCR Q1 papers passed strict relevance and permanent-history checks; directness limits are stated on each card.","historyCoverage":"Checked the public index and permanent recommendation registry after the 2026-11-17 reset; inaccessible private notes remain outside this coverage.","selectedPapers":[p["doi"] for p in dissertation_papers],"papers":dissertation_papers,"topPapers":[{"doi":p["doi"],"reason":"New SSCI JCR Q1 evidence for the dissertation's reception and identification distinctions"} for p in dissertation_papers]},
}

(root/f"{date}.json").write_text(json.dumps(issue,ensure_ascii=False,indent=2)+"\n")
index=json.loads((root/"index.json").read_text()); index=[x for x in index if x["date"]!=date]
index.insert(0,{"date":date,"title":issue["title"],"summary":issue["summary"],"edition":"正式第63期","count":2,"file":f"{date}.json"})
(root/"index.json").write_text(json.dumps(index,ensure_ascii=False,indent=2)+"\n")
state=json.loads((root/"rotation-state.json").read_text()); state["updatedAt"]=date
state["communication"]["cr"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,reason="Official Volume 53 Issue 8 remained the complete current issue with five substantive articles; all were previously recommended and are linked with English summaries rather than duplicated.")
state["general"]["science-advances"].update(lastAttemptAt=date,lastCheckedAt=date,status="no-new",reason="Volume 12 Issue 49 contained no unused qualifying social-science original research article or review; a Focus item was excluded from research recommendations.")
(root/"rotation-state.json").write_text(json.dumps(state,ensure_ascii=False,indent=2)+"\n")
print(root/f"{date}.json", len(dissertation_papers), len(cr_toc))
