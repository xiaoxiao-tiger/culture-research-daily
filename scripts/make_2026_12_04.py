import json
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "site/data"
date = "2026-12-04"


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


preprint = paper(
    "From Myth to Market: Lessons from Black Myth: Wukong's Success",
    "Flint Xiaofeng Fan", "SSRN Working Paper 5123353; accepted to DiGRA 2025", "SSRN",
    "https://doi.org/10.2139/ssrn.5123353", "10.2139/ssrn.5123353", "culture",
    "The paper interprets Black Myth: Wukong through representation theory, cultural hybridity, procedural rhetoric, and ludonarrative resonance. It argues that the combination of culturally specific mythology, global game conventions, and interactive design helps explain the title's international appeal and associated cultural-tourism interest. The analysis provides an adjacent account of how authenticity and familiar game forms may support cross-cultural reception, but it does not estimate individual-level understanding, identification, or sharing intention among foreign audiences.",
    "Preprint · dissertation adjacent mechanism · not peer reviewed",
    publicationType="preprint", peerReviewed=False, publicationStatus="working-paper",
    publicationDate="2025-06-06", publicationDateSource="SSRN record; posted 2025-02-07 and last revised 2025-06-06",
    ssrnId="5123353", tierNote="Adjacent mechanism: cultural hybridity and ludonarrative resonance rather than a direct audience-effects design.",
)

nature_abstract = (
    "Southwestern Europe has long been seen as the exemplar of a glacial refugium where humans have continuously survived climatic challenges. "
    "Consequently, the rich archaeological record of southwestern France is key to understanding European population dynamics in the Upper Palaeolithic. "
    "Here we present a genomic transect (23–13 thousand years (kyr) bp) that shows the persistence of a Franco-Iberian glacial refugium legacy, but one that is punctuated by pulses of non-local ancestry. "
    "The earliest, Badegoulian, genome contains unexpected Ancient North Eurasian ancestry of Siberian origin during the Last Glacial Maximum and separately provides the earliest evidence of Balko-Italian refugium ancestry. "
    "This three-way mix subsequently disappears. However, persistent Franco-Iberian ancestry is later perturbed by two separate influxes of Balko-Italian ancestry, each of which coincides with climate upturns—one during the Middle Magdalenian (around 19.2 kyr bp) and another at around 14.2 kyr bp that was part of a major population turnover at the end of the Upper Palaeolithic. "
    "These transient admixtures speak to the long-distance connectivity but ultimate fragility of human populations in glacial Europe. A higher level of Neanderthal ancestry persists in genomes with Franco-Iberian ancestry, suggesting that this refugium avoided a dilution of archaic heritage that affected other ancient Eurasian populations."
)

general = paper(
    "The dynamic genomic prehistory of glacial western Europe",
    "Emily M. Breslin, Valeria Mattiangeli, Emilia Huerta-Sanchez, et al.",
    "Nature, Online First", "Nature",
    "https://doi.org/10.1038/s41586-026-11193-0", "10.1038/s41586-026-11193-0", None,
    nature_abstract, "General top journal · social-science classification uncertain",
    publicationDate="2026-12-02", publicationDateSource="Nature article page; published 2026-12-02",
    abstractMode="full", originalAbstract=nature_abstract,
    abstractLicense="CC BY 4.0; verbatim publisher abstract reproduced with source attribution.",
    abstractUnavailableReason="", socialScienceAssessment="uncertain",
    socialScienceReason="The article reconstructs prehistoric human migration, population continuity, and long-distance connectivity using archaeological and genomic evidence. It is directly relevant to archaeology and population history but is methodologically anchored in ancient genomics, so its social-science classification is left for the reader to judge.",
)

joc_toc = [
    {"title":"Academic freedom: defending a public good","url":"https://doi.org/10.1093/joc/jqag017","articleType":"Presidential Address","status":"previously-recommended","abstractEn":"A survey of 546 International Communication Association members documents restrictions on academic freedom and occupational intimidation. Most respondents reported work-related hostility or intimidation, often through social media and personal insults, and nearly half reported changing teaching, research, or public expression. The address argues for institutional advocacy and collective protection of academic freedom as a public good.","abstractSource":"https://academic.oup.com/joc/issue/76/6","recommendedDate":"2026-11-20","reviewUrl":"?date=2026-11-20"},
    {"title":"Loneliness and the local news environment","url":"https://doi.org/10.1093/joc/jqag016","articleType":"Original Article","status":"previously-recommended","abstractEn":"The article connects individual loneliness with characteristics of local news environments. It tests whether access to and engagement with community information correspond to social connectedness while accounting for individual and contextual differences.","abstractSource":"https://academic.oup.com/joc/issue/76/6","recommendedDate":"2026-11-20","reviewUrl":"?date=2026-11-20"},
    {"title":"Do good chat groups make good neighbors? Continuity and change of norms in neighbor relations under digital co-presence","url":"https://doi.org/10.1093/joc/jqag013","articleType":"Original Article","status":"previously-recommended","abstractEn":"The study examines neighborhood chat groups as spaces of digital co-presence. It shows how existing norms of neighborliness persist, shift, or become contested when coordination, support, surveillance, and conflict are moved into persistent group communication.","abstractSource":"https://academic.oup.com/joc/issue/76/6","recommendedDate":"2026-11-20","reviewUrl":"?date=2026-11-20"},
    {"title":"Looking good, fitting in: co-trajectories of appearance- and friendship-related identity distress and positive online self-presentation in adolescence","url":"https://doi.org/10.1093/joc/jqag015","articleType":"Original Article","status":"previously-recommended","abstractEn":"Longitudinal data trace how appearance-related and friendship-related identity distress develop alongside positive online self-presentation during adolescence. The study identifies linked trajectories and clarifies which patterns of self-presentation coincide with greater or lower identity strain.","abstractSource":"https://academic.oup.com/joc/issue/76/6","recommendedDate":"2026-11-20","reviewUrl":"?date=2026-11-20"},
    {"title":"Rejection of cross-cutting news depends on content, sources, and cultural contexts: evidence from online trace data","url":"https://doi.org/10.1093/joc/jqag014","articleType":"Original Article","status":"previously-recommended","abstractEn":"Online trace data across cultural settings are used to examine when audiences reject politically cross-cutting news. The results show that avoidance cannot be reduced to ideological disagreement alone because content, source cues, and national context jointly shape exposure and rejection.","abstractSource":"https://academic.oup.com/joc/issue/76/6","recommendedDate":"2026-11-20","reviewUrl":"?date=2026-11-20"},
    {"title":"Pleading for journalism","url":"https://doi.org/10.1093/joc/jqag019","articleType":"Forum","status":"non-research","abstractEn":"Forum contribution; the publisher provides an extract rather than a research abstract.","abstractSource":"https://academic.oup.com/joc/issue/76/6"},
    {"title":"Front Matter","url":"https://academic.oup.com/joc/issue/76/6","articleType":"Front Matter","status":"non-research","abstractEn":"Non-research front matter; no research abstract is applicable.","abstractSource":"https://academic.oup.com/joc/issue/76/6"},
]

groups = [
    {"id":"ishow-speed","label":"甲亢哥访华","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"All strict direct IShowSpeed China-tour articles verified today were already registered after the reset. No unused SSCI/SCIE JCR Q1-Q4 article or qualifying preprint directly testing foreign-audience attitudes, national image, or mediated contact was found."},
    {"id":"x-translation","label":"X自动翻译","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused peer-reviewed article directly tested X's built-in automatic translation and cross-language replies, reposts, interaction depth, or relationship formation. General multilingualism and translation-quality papers were excluded."},
    {"id":"ai-wellbeing","label":"使用AI提升还是降低幸福感","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"The recent direct workplace-AI and well-being articles returned by today's search were already in the permanent registry. No lower-relevance article was used to fill the section."},
    {"id":"preprints","label":"Preprints · arXiv / SSRN / NBER","target":4,"sortBy":"topic-publication-date-desc","papers":[preprint],"shortfallReason":"One unused dissertation-adjacent SSRN paper passed the relevance threshold. No unused strict-relevance arXiv, SSRN, or NBER manuscript was verified for IShowSpeed, X built-in translation, or workplace AI well-being; recent direct candidates in those topics were already registered."},
    {"id":"communication-issue","label":"传播学顶刊推荐","target":0,"sortBy":"issue","unit":"issue","collection":{"journalId":"joc","journalName":"Journal of Communication","kind":"issue","title":"Volume 76, Issue 6, December 2026","url":"https://academic.oup.com/joc/issue/76/6","checkedAt":date,"complete":True,"toc":joc_toc},"papers":[]},
    {"id":"general-science","label":"综合顶刊推荐","target":1,"sortBy":"publicationDate","rotationJournalId":"nature","selectedJournalId":"nature","papers":[general]},
]

issue = {
    "schemaVersion":7,"layoutVersion":"compact-ideas-v1","date":date,
    "title":"Research ideas: reception, influencer visits, platform translation, and workplace AI",
    "summary":"A dissertation-adjacent SSRN paper, the complete December issue of Journal of Communication with English summaries, and a new Nature article classified as cross-disciplinary social research with uncertainty explicitly retained.",
    "historyPolicy":"exclude-recommended","journalPolicy":"jcr-q1-q2-then-q3-q4-then-esci-then-other-peer-reviewed",
    "searchPlatforms":["Google Scholar","NBER","SSRN","arXiv"],
    "themeSearches":[
        {"topicId":"culture","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"Chinese mythology foreign audience reception identification values cultural hybridity Black Myth Wukong","timeRange":"verified through 2026-12-04","purpose":"Dissertation screening","status":"formal candidates were already registered; one unused dissertation-adjacent SSRN paper selected"},
        {"topicId":"ishow-speed","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"IShowSpeed China tour foreign audience attitudes national image mediated intergroup contact","timeRange":"verified through 2026-12-04","purpose":"Foreign-influencer screening","status":"direct candidates already registered; no unused qualifying formal paper or preprint"},
        {"topicId":"x-translation","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"X Twitter built-in auto-translation cross-language replies reposts relationship formation","timeRange":"verified through 2026-12-04","purpose":"Platform-translation screening","status":"no unused direct formal paper or qualifying platform-translation preprint"},
        {"topicId":"ai-wellbeing","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"workplace generative AI employee wellbeing burnout meaningful work autonomy productivity pressure","timeRange":"verified through 2026-12-04","purpose":"Workplace-AI screening","status":"direct recent candidates already registered; no unused qualifying formal paper or preprint"},
    ],
    "periodicalChecks":[
        {"platform":"Oxford Academic official issue and Advance Access records","query":"Journal of Communication Volume 76 Issue 6 and Advance Access","timeRange":"checked 2026-12-04","purpose":"Complete communication-top-journal issue","status":"complete December issue reconciled: one Presidential Address, four Original Articles, one Forum item, and front matter; all five substantive articles were already recommended on 2026-11-20"},
        {"platform":"Nature official social-sciences listing and article page","query":"Nature latest social-science and cross-disciplinary research through 2026-12-04","timeRange":"checked 2026-12-04","purpose":"General top-journal rotation","status":"selected an unrecommended open-access Article published 2026-12-02; social-science classification marked uncertain because it combines archaeology, population history, and ancient genomics"},
    ],
    "searchNote":"Formal candidates were screened under the required SSCI/SCIE JCR hierarchy and checked against the permanent registry. No formal downgrade was used today. The single working paper remains separate and explicitly non-peer-reviewed. Journal of Communication summaries are based on publisher abstracts; the Nature abstract is reproduced under CC BY 4.0.",
    "shortfallReason":"Formal dissertation and all three idea sections remain vacant after strict relevance and permanent deduplication; three of four preprint slots are also vacant.",
    "groups":groups,"coreTracking":[],"coreTrackingNote":"No new owner-submitted core-paper request was present.",
    "dissertation":{"title":"从被看见到被接收","timeRange":"Current and high-relevance peer-reviewed research","selectionNote":"All direct formal candidates found today were already in the reset-era registry. The unused Black Myth: Wukong paper appears only in the separate preprint section as an adjacent cultural-hybridity mechanism.","historyCoverage":"Checked the public index and permanent recommendation registry after the 2026-11-17 reset; inaccessible private notes remain outside this coverage.","selectedPapers":[],"papers":[],"topPapers":[],"shortfallReason":"Both formal dissertation slots remain vacant after strict relevance and permanent-history deduplication."},
    "weeklyReview":{
        "weekStart":"2026-11-28","weekEnd":"2026-12-04",
        "topPapers":[
            {"title":"Breadth vs. Depth: Impacts of Limited and Unlimited Access to Machine Translation in a Global Field Experiment","url":"https://doi.org/10.2139/ssrn.5314879","reason":"The week's clearest causal evidence that translation access changes both the breadth and depth of cross-language interaction, with direct implications for the X auto-translation design."},
            {"title":"The Impact of Artificial Intelligence Usage on Affective Work Well-Being: A Self-Determination Theory Perspective","url":"https://doi.org/10.3390/bs16050670","reason":"Directly connects workplace AI use with affective well-being through autonomy-related motivational mechanisms."},
            {"title":"Unveiling digital narratives of transnational migration to China: foreign wanghong on Douyin and Xiaohongshu","url":"https://doi.org/10.1080/17544750.2026.2614056","reason":"The closest formal evidence this week for foreign influencers representing China through platformed, cross-cultural narratives."}
        ],
        "designImplications":"For X auto-translation, separate breadth outcomes such as unique cross-language contacts from depth outcomes such as session length, repeated replies, and tie persistence. For workplace AI, model autonomy, competence, workload, performance pressure, and replacement threat as distinct mechanisms rather than a single positive or negative AI effect. For influencer visits, distinguish content exposure from actual foreign-audience attitude change.",
        "literatureUses":"The translation experiment supports the platform-affordance and causal-identification section; the workplace-AI studies belong in job demands-resources and self-determination literatures; foreign-wanghong research provides an adjacent mechanism for mediated contact and national-image formation.",
        "openQuestions":"Direct causal evidence remains scarce for X's own automatic-translation rollout and for IShowSpeed exposure changing foreign audiences' attitudes toward China. Dissertation research still needs individual-level tests that separate comprehension, liking, character identification, and sharing intention."
    },
}

(root/f"{date}.json").write_text(json.dumps(issue,ensure_ascii=False,indent=2)+"\n")
index=json.loads((root/"index.json").read_text()); index=[x for x in index if x["date"]!=date]
count=sum(len(g.get("papers",[])) for g in groups)
index.insert(0,{"date":date,"title":issue["title"],"summary":issue["summary"],"edition":"正式第61期","count":count,"file":f"{date}.json"})
(root/"index.json").write_text(json.dumps(index,ensure_ascii=False,indent=2)+"\n")
state=json.loads((root/"rotation-state.json").read_text()); state["updatedAt"]=date
state["communication"]["joc"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,reason="Official Volume 76 Issue 6 reconciled as one Presidential Address, four Original Articles, one Forum item, and front matter; substantive articles retain English summaries and prior links.")
state["communication"]["joc"].setdefault("completedIssues",[]).append({"checkedAt":date,"url":"https://academic.oup.com/joc/issue/76/6","title":"Volume 76, Issue 6, December 2026","complete":True,"dois":["https://doi.org/10.1093/joc/jqag017","https://doi.org/10.1093/joc/jqag016","https://doi.org/10.1093/joc/jqag013","https://doi.org/10.1093/joc/jqag015","https://doi.org/10.1093/joc/jqag014","https://doi.org/10.1093/joc/jqag019"]})
state["general"]["nature"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,lastRecommendedDoi="10.1038/s41586-026-11193-0",publicationDate="2026-12-02",socialScienceAssessment="uncertain",reason="Official Nature social-sciences listing yielded an unrecommended archaeology and population-history Article using ancient genomics; disciplinary uncertainty is displayed.")
(root/"rotation-state.json").write_text(json.dumps(state,ensure_ascii=False,indent=2)+"\n")
print(root/f"{date}.json",count,len(joc_toc))
