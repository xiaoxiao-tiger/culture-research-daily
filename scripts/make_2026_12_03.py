import json
import re
from pathlib import Path
from urllib.request import Request, urlopen

from lxml import html

root = Path(__file__).resolve().parents[1] / "site/data"
date = "2026-12-03"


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


old_issue = json.loads((root / "2026-11-26.json").read_text())
old_toc = next(g for g in old_issue["groups"] if g["id"] == "communication-issue")["collection"]["toc"]
old_by_doi = {x["url"].split("doi.org/")[-1]: x for x in old_toc}

toc_url = "https://sage.cnpereading.com/toc/SMS/12/4"
doc = html.fromstring(urlopen(Request(toc_url, headers={"User-Agent": "Mozilla/5.0"}), timeout=45).read())
rows = []
for article in doc.xpath("//article"):
    links = article.xpath('.//h3[contains(@class,"journal-detail__article-title")]/a')
    if not links:
        continue
    link = links[0]
    doi = link.get("href").split("/doi/")[-1]
    article_type = " ".join(article.xpath('string(.//*[contains(@aria-label,"Article type:")][1])').split())
    if "Correction" in article_type or doi == "10.1177/20563051261497545":
        continue
    title = " ".join(link.text_content().split()).replace("Context: Community", "Context: Community")
    spans = article.xpath('.//span[contains(concat(" ",normalize-space(@class)," ")," journal-detail__author ")]')
    authors = []
    for span in spans:
        name = " ".join(span.text_content().split())
        name = re.sub(r"ORCID$", "", name).strip()
        if name:
            authors.append(name)
    rows.append({"doi": doi, "title": title, "authors": ", ".join(authors) or "See publisher record"})

assert len(rows) == 14, len(rows)

new_summaries = {
    "10.1177/20563051261467816": "A multimodal and thematic analysis examines how American users who moved from TikTok to Rednote during the 2025 U.S. TikTok ban used the #CatTax convention to negotiate cross-cultural adaptation. Cat images, mixed Chinese-English expression, and local platform symbols helped newcomers signal goodwill and gain acceptance, while the newcomers also broadened the convention into a more general pet-tax practice. The study treats this exchange as user-led cultural integration across a politically charged platform migration.",
    "10.1177/20563051261498067": "A case study of the Chinese AI role-play service XingYe develops the concept of scripted intimacy. The analysis argues that intimacy is jointly produced through platform-guided relationship configuration, collaborative human-AI role-play, and community circulation of emotional scripts. The contribution is to show that AI intimacy is not only a private dyadic experience but also an institutionally organized and communally reproduced relational practice.",
    "10.1177/20563051261502615": "Three studies test an emotional loop in LLM-based fact-checking. An audit of four public LLMs across 24,000 responses finds that emotional prompts, especially negative ones, can improve detection of partially false claims while intensifying the emotion of model replies. Two user studies with 400 and 299 participants show that negatively toned replies can reduce perceived credibility among users already experiencing negative emotion, revealing a trade-off between model correctness and audience trust.",
    "10.1177/20563051261505590": "Textual analysis of 2,093 original Weibo posts and participant observation of the 'naked child' incident introduce quasi-visibility as a condition between full visibility and invisibility. Users respond by shifting spaces, maneuvering discursively, constructing identities, marking group boundaries, and contesting platform control. The study reframes algorithmic resistance as continuing management of ambiguous visibility rather than a binary struggle against disappearance.",
    "10.1177/20563051261508912": "Autoethnography and semi-structured user interviews investigate sexually suggestive content in Chinese virtual-reality live-streaming after ByteDance's acquisition of PICO. The analysis argues that VR social presence enables voyeuristic experiences that blur privacy and intimacy, while the discourse surrounding such content reinforces classed and nonurban stigma. The article connects embodied platform experience with policy concerns about civility and morality in digital spaces.",
    "10.1177/20563051261510450": "Large-scale data from political communities on Reddit test how community-level toxicity conditions engagement with toxic and partisan-toxic comments. Toxic comments receive relatively more replies in highly toxic communities and consistently attract more toxic replies across community types. In high-toxicity settings, users engage more with attacks on their political ingroup than with attacks on the outgroup, whereas lower-toxicity norms appear to weaken this identity-defensive asymmetry.",
}

new_papers = []
toc = []
for row in rows:
    doi = row["doi"]
    if doi in new_summaries:
        summary = new_summaries[doi]
        status = "new"
        new_papers.append(paper(
            row["title"], row["authors"], "Social Media + Society, 12(4)", "SAGE",
            "https://doi.org/" + doi, doi, None, summary,
            "Communication top journal · current complete issue addition",
            journalEdition="SSCI", jifQuartile="Q1",
            indexSource="Repository journals.json and official current-issue page",
            publicationDate="2026-10", publicationDateSource=toc_url,
            abstractLicense="No verbatim abstract is reproduced; English summary based on the publisher abstract.",
        ))
        item = {"title": row["title"], "url": "https://doi.org/" + doi,
                "articleType": "Research article", "status": status,
                "abstractEn": summary, "abstractSource": toc_url,
                "abstractNote": "English summary based on publisher abstract; not a verbatim abstract."}
    else:
        previous = old_by_doi[doi]
        item = dict(previous)
        item["status"] = "previously-recommended"
    toc.append(item)

formal_ai = paper(
    "Are We Automating the Joy Out of Work? Designing AI to Augment Work, Not Meaning",
    "Jaspreet Ranjit, Ke Zhou, Swabha Swayamdipta, and Daniele Quercia",
    "Proceedings of the ACM on Human-Computer Interaction / CHIWORK 2026", "ACM",
    "https://doi.org/10.1145/3772318.3791845", "10.1145/3772318.3791845", "ai-wellbeing",
    "The study asks whether tasks exposed to AI are experienced by workers as meaningful or merely as busywork, and whether current AI systems match the qualities workers want from workplace technology. Surveys of workers and developers cover a representative sample of 171 tasks, and language models extend the ratings to 10,131 computer-assisted tasks across U.S. occupations. The results motivate a worker-centered research agenda for designing AI that augments effort while preserving the dimensions of work that people value.",
    "Workplace AI and well-being · direct meaningful-work evidence · tier 4 downgrade",
    publicationDate="2026-04", publicationDateSource="ACM/SSRN record",
    journalEdition="High-quality peer-reviewed conference", jifQuartile="Not applicable",
    indexSource="ACM proceedings record", tierNote="Tier 4 downgrade: no unused SSCI/SCIE Q1-Q4 or ESCI article passed the strict relevance threshold; this peer-reviewed ACM paper directly measures meaningful-work implications.",
)

pre_dissertation = paper(
    "Movies", "Stelios Michalopoulos and Christopher Rauh", "NBER Working Paper 32220", "NBER",
    "https://doi.org/10.3386/w32220", "10.3386/w32220", "culture",
    "The working paper combines a global catalog of traditional tales, myths, and legends with international film screening and revenue data. Machine-learning measures compare movie plots with local folklore, and within-film cross-market analyses show that movies earn more and are more likely to screen where their themes align with ancestral narratives. U.S. Google Trends patterns provide parallel evidence. The study supplies direct macro-level evidence for cultural-schema and value-congruence mechanisms, although it does not measure identification with a specific Chinese mythological character.",
    "Preprint · dissertation adjacent mechanism · not peer reviewed",
    publicationType="preprint", peerReviewed=False, publicationStatus="working-paper",
    publicationDate="2024-03", publicationDateSource="NBER record; issued March 2024",
    nberId="w32220", tierNote="Adjacent mechanism: local folklore similarity and market reception rather than individual-level reception of a Chinese mythological character.",
)

pre_translation = paper(
    "Breadth vs. Depth: Impacts of Limited and Unlimited Access to Machine Translation in a Global Field Experiment",
    "Ming Gao, Chen Liang, Tong Shen, and Zhou Zhou", "SSRN Working Paper 5314879", "SSRN",
    "https://doi.org/10.2139/ssrn.5314879", "10.2139/ssrn.5314879", "x-translation",
    "A randomized field experiment assigns 29,522 new users from more than 100 countries on a global matchmaking platform to unlimited machine translation, ten free translations per day, or no translation. Unlimited access increases the depth of cross-language interaction, including a 28.1% increase in session length, whereas limited access expands breadth with 22.3% more unique matches while preserving same-language engagement. Both treatments connect users across greater linguistic and political distance, but only limited access improves overall cross-country connectivity.",
    "Preprint · platform translation direct mechanism · not peer reviewed",
    publicationType="preprint", peerReviewed=False, publicationStatus="working-paper",
    publicationDate="2025-06-24", publicationDateSource="SSRN record; posted 2025-06-24",
    ssrnId="5314879", tierNote="Second-level relevance: a platform-native translation experiment on another social platform, not X's built-in translation.",
)

groups = [
    {"id":"ishow-speed","label":"甲亢哥访华","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"The direct IShowSpeed China-tour articles found in the live search were already registered after the 2026-11-17 reset. No unused SSCI/SCIE JCR Q1-Q4 article directly testing overseas audience attitudes, national image, or mediated intergroup contact was verified; lower-relevance work was not substituted."},
    {"id":"x-translation","label":"X自动翻译","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused peer-reviewed study directly tested X's built-in automatic translation and its effects on cross-language replies, reposts, interaction depth, or relationship formation. Machine-translation quality studies were excluded."},
    {"id":"ai-wellbeing","label":"使用AI提升还是降低幸福感","target":2,"sortBy":"relevance-quality-date","papers":[formal_ai],"shortfallReason":"One unused direct meaningful-work paper passed the final peer-reviewed-conference tier. No second unused SSCI/SCIE Q1-Q4 or ESCI article passed strict relevance and permanent deduplication."},
    {"id":"preprints","label":"Preprints · arXiv / SSRN / NBER","target":4,"sortBy":"topic-publication-date-desc","papers":[pre_dissertation,pre_translation],"shortfallReason":"Unused strict or explicitly adjacent working papers were found for the dissertation and platform-translation topics. No unused strict-relevance arXiv, SSRN, or NBER item was verified for IShowSpeed; the newest qualifying workplace-AI preprint was already recommended on 2026-12-02."},
    {"id":"communication-issue","label":"传播学顶刊推荐","target":6,"sortBy":"issue","unit":"issue",
     "collection":{"journalId":"sms","journalName":"Social Media + Society","kind":"issue","title":"Volume 12, Issue 4, October–December 2026","url":toc_url,"checkedAt":date,"complete":True,"toc":toc},"papers":new_papers},
    {"id":"general-science","label":"综合顶刊推荐","target":1,"sortBy":"publicationDate","rotationJournalId":"pnas","selectedJournalId":"pnas","papers":[],"shortfallReason":"No PNAS social-science research article newer than the last selected 2026-11-23 publication was verified in today's official-source search; no older item was used merely to fill the optional slot."},
]

issue = {
    "schemaVersion":7,"layoutVersion":"compact-ideas-v1","date":date,
    "title":"Research ideas: reception, influencer visits, platform translation, and workplace AI",
    "summary":"One peer-reviewed workplace-AI paper, two working papers, and six newly reconciled articles in the complete current issue of Social Media + Society; strict vacancies are shown rather than padded.",
    "historyPolicy":"exclude-recommended","journalPolicy":"jcr-q1-q2-then-q3-q4-then-esci-then-other-peer-reviewed",
    "searchPlatforms":["Google Scholar","NBER","SSRN","arXiv"],
    "themeSearches":[
        {"topicId":"culture","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"Chinese mythology foreign audience reception character identification value congruence folklore similarity","timeRange":"verified through 2026-12-03","purpose":"Dissertation screening","status":"no unused formal article; one older unused NBER working paper passed the adjacent-mechanism threshold"},
        {"topicId":"ishow-speed","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"IShowSpeed China tour overseas audience attitudes national image mediated intergroup contact","timeRange":"verified through 2026-12-03","purpose":"Foreign-influencer screening","status":"direct formal candidates already registered; no unused qualifying formal paper or preprint"},
        {"topicId":"x-translation","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"X Twitter built-in auto-translation cross-language replies reposts relationship formation","timeRange":"verified through 2026-12-03","purpose":"Platform-translation screening","status":"no unused direct X study; one unused second-level platform translation field experiment selected as a working paper"},
        {"topicId":"ai-wellbeing","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"workplace generative AI employee wellbeing engagement burnout meaningful work autonomy productivity pressure","timeRange":"verified through 2026-12-03","purpose":"Workplace-AI screening","status":"one peer-reviewed ACM meaningful-work paper selected under the final downgrade tier; newest qualifying preprint already registered"},
    ],
    "periodicalChecks":[
        {"platform":"SAGE official issue mirror","query":"Social Media + Society Volume 12 Issue 4","timeRange":"checked 2026-12-03","purpose":"Complete communication-top-journal issue","status":"14 current research articles verified; six were new to the reconciled issue record and all 14 display English summaries"},
        {"platform":"PNAS official records and social-sciences listing","query":"latest PNAS social-science research through 2026-12-03","timeRange":"checked 2026-12-03","purpose":"General top-journal rotation","status":"no verified social-science research article newer than the last selected 2026-11-23 publication"},
    ],
    "searchNote":"Formal topic candidates were screened under the required SSCI/SCIE JCR hierarchy and checked against the permanent registry. One direct peer-reviewed conference paper was used only after the journal tiers yielded no unused strict candidate, and its downgrade is explicit. Working papers remain separate and are labeled non-peer-reviewed. All communication-journal entries use English summaries based on publisher abstracts rather than verbatim republication.",
    "shortfallReason":"The dissertation, IShowSpeed, and X formal sections remain vacant; workplace AI has one of two formal slots, and two of four preprint topic slots remain vacant after strict relevance and permanent deduplication.",
    "groups":groups,"coreTracking":[],"coreTrackingNote":"No new owner-submitted core-paper request was present.",
    "dissertation":{"title":"从被看见到被接收","timeRange":"Current and high-relevance peer-reviewed research","selectionNote":"No unused formal paper directly testing foreign reception of Chinese mythological characters passed the strict quality and relevance threshold. An NBER working paper on folklore similarity and film reception appears only in the separate preprint section.","historyCoverage":"Checked the public index and permanent recommendation registry after the 2026-11-17 reset; inaccessible private notes remain outside this coverage.","selectedPapers":[],"papers":[],"topPapers":[],"shortfallReason":"Both formal dissertation slots remain vacant after strict relevance and permanent-history deduplication."},
}

(root/f"{date}.json").write_text(json.dumps(issue,ensure_ascii=False,indent=2)+"\n")
index=json.loads((root/"index.json").read_text()); index=[x for x in index if x["date"]!=date]
count=sum(len(g.get("papers",[])) for g in groups)
index.insert(0,{"date":date,"title":issue["title"],"summary":issue["summary"],"edition":"正式第60期","count":count,"file":f"{date}.json"})
(root/"index.json").write_text(json.dumps(index,ensure_ascii=False,indent=2)+"\n")
state=json.loads((root/"rotation-state.json").read_text()); state["updatedAt"]=date
state["communication"]["sms"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,reason="Verified the current 14-research-article issue; six newly reconciled articles have DOI links and English summaries.")
state["general"]["pnas"].update(lastAttemptAt=date,lastCheckedAt=date,status="checked-no-new",reason="No verified social-science research article newer than the last selected 2026-11-23 publication.")
(root/"rotation-state.json").write_text(json.dumps(state,ensure_ascii=False,indent=2)+"\n")
print(root/f"{date}.json",count,len(toc))
