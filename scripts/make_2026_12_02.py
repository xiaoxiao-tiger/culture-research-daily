import json
import re
from pathlib import Path
from urllib.request import urlopen

from lxml import html

root = Path(__file__).resolve().parents[1] / "site/data"
date = "2026-12-02"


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


summaries = [
    "The issue introduction argues that alt-tech has expanded beyond fringe platforms into a broader infrastructure of political communication. Across cases from several regions, it highlights permissive governance, affective amplification, symbolic compression, and cross-platform circulation as forces that increasingly connect alternative and mainstream media environments.",
    "Using more than 1,500 events documenting Twitter's transformation into X, the article identifies simplification of trust-and-safety governance, concentration of authority around Elon Musk, and ideological repurposing of existing controls. It theorizes these changes as platform illiberalism with consequences for speech governance and democratic erosion.",
    "A content and network analysis traces highly engaged Rumble videos shared on Facebook during 2022–2023. The study distinguishes several kinds of cross-platform 'ports' and shows how central and peripheral actors jointly move far-right and conspiratorial material from alt-tech into mainstream circulation.",
    "Combining BERTopic modeling with qualitative discourse analysis, the study compares incel communication on Reddit and Incels.is. It finds recurring narratives of biologized rejection, dehumanizing gender categories, and glorified violence, arguing that alt-tech intensifies and stabilizes misogynistic grievance already present on mainstream platforms.",
    "Netnography and 32 interviews examine alternative practices inside China's legacy Tieba platform. Nostalgia, bulletin-board architecture, and local governance allow users to sustain nested forms of alternative community rather than simply exit mainstream platforms, extending theories of how alt-tech formations emerge.",
    "The study analyzes 5,384 unique images within 78,032 visual messages from 373 Brazilian far-right Telegram groups and channels on the 2022 presidential runoff day. Computer-vision clustering and qualitative interpretation reveal synchronized information flows, segmented emotional mobilization, and visually encoded conspiratorial nudges.",
    "A mixed-method analysis of 76,280 replies and related platform material examines Rumble during the 2024 U.S. presidential election. It shows that growth and infrastructural consolidation create tensions between users' anti-mainstream expectations and the platform's evolving moderation, advertising, and governance arrangements.",
    "Based on 454 Italian anti-mainstream Telegram channels, the study identifies nine monetization tools and five recurring appeals for financial support. Conventional payment systems remain common, but oppositional identity is produced chiefly through frames of independent knowledge, struggle, demanding labor, belonging, and insider advantage.",
    "The article studies migrations from 4chan to 8chan around Gamergate and later mass shootings. It develops the concept of 'passages' to explain how deplatforming events can relocate users and prohibited practices into infrastructures that deepen commitment and facilitate further radicalization.",
    "Algorithmic ethnography, observations, content analysis, and staff interviews investigate influencer-marketing agencies as the backstage of feminized social-media labor. Agency data practices organize anticipation, adaptation, and negotiation, usually aligning creators with platform and advertising logics rather than resisting them.",
    "A mixed-method case study follows the 250 most active commenters on RT German's Facebook page over six months in 2021. It assesses whether intensive audience participation disrupts or reinforces an anti-democratic counterpublic and clarifies the different roles highly active users play in such managed participatory spaces.",
    "A virtual-reality experiment with 262 U.S. participants varies avatar embodiment, virtual-human group membership, and positive versus negative contact. Stranger-face avatars increased acceptance of outgroup targets, identifiability mediated self-other overlap, and social-dominance orientation conditioned some effects, demonstrating boundaries on mediated intergroup contact.",
    "Interviews, focus groups, and direct observation in Kenya's Mau Forest examine co-designed, low-power AI messaging on feature phones for Ogiek communities. Trust, usability, Indigenous knowledge, and data sovereignty emerge as central conditions for using AI-supported SMS in land-rights, food-security, and climate-resilience work.",
    "Twenty-five interviews with people who used toxic language in political discussions on Facebook and Twitter show that participants often interpret hostility as political participation. Their justifications center on venting frustration, blunt truth-seeking, and attempts to persuade or mobilize others.",
    "A survey of 595 users in Italy and the Netherlands tests how People-Nearby Applications relate to local social capital, face-to-face encounters, community involvement, and sense of community. The results clarify when location-based platform use translates into stronger offline local ties rather than remaining purely digital.",
    "Interviews and online observation examine how youth collectives in low-income Brazilian communities relied on Instagram during the COVID-19 pandemic. The analysis links place, platform dependence, and activist practice, showing both the organizational value of social media and the inequalities that shaped access and visibility.",
    "A comparative analysis of 2,053 fact-checks from 16 Meta partners in eight European and Latin American countries, supplemented by 30 expert interviews, examines post-debunking platform responses. Most false content remained visible or was labeled, while fact-checkers generally favored counterspeech, transparency, and limits on algorithmic amplification.",
    "A survey of 967 Australian adults finds that smartphone access sharing is common within intimate relationships. The study maps its prevalence and relational dynamics, showing why security systems and policies that assume strictly individual device use leave important cybersecurity blind spots.",
    "AI-assisted visual analysis and large-scale topic modeling compare more than 90,000 Facebook posts from 51 leading news organizations in 24 European countries during early 2024. The study documents unequal attention to the wars in Ukraine and Gaza and contrasts how each conflict was visually constructed.",
    "A thematic analysis of 67 TikTok videos created by teenage survivors of captivity examines platformed trauma narration. Viral formats, point-of-view storytelling, dark humor, and digital memorialization help participants renegotiate identity and connect private grief with collective memory.",
    "Walkthroughs of Strava, Venmo, and Spotify show how non-social apps repackage backend behavioral data as expressive social content. The authors call this hyperdatafication and argue that it expands platform engagement and affective commodification beyond conventional social-media services.",
    "A mixed-method study analyzes Jimmy Donaldson's creator-led philanthropy as outsourced activism. Audiences transfer attention and charitable intent to a central influencer, who then delegates implementation to organizations and collaborators, producing a spectacle-oriented connective model of participation.",
    "Thirty-one interviews with diverse current and former dating-app users in Portugal examine swipes, likes, matches, and other gamified features. Participants' interpretations of these mechanics shape dating scripts, expectations, self-presentation, and the balance between play and relational seriousness.",
    "Twenty-seven interviews and four focus groups with 77 experts and non-experts identify twelve contributors to perceived realism in virtual reality. The factors cluster into five dimensions that extend beyond sensory fidelity and explain how narrative, interaction, embodiment, and context jointly produce realism judgments.",
    "A qualitative multimodal analysis of 1,000 GIFs from Giphy and Tenor examines how vocal reactions such as 'aww,' 'duh,' and 'wow' become silent visual expressions. The study identifies recurring transcoding conventions and demographic patterns in whose bodies are used to carry platformed emotion.",
    "Interviews with theater professionals and ethnographic observation in Oslo, London, and New York examine contested smartphone norms during live performance. The study proposes a hybrid feedback loop in which embodied audience response and digitally mediated attention jointly reshape liveness.",
    "A structural-equation model using 503 Chinese young adults reframes late-night smartphone use as strategic negotiation for personal leisure under social acceleration. Leisure freedom and satisfaction predict intentions, short-term risk discourages use, time pressure increases enactment, and social control can paradoxically reinforce it.",
    "The study analyzes 210,170 tweets connected to the Australian television program Q&A to test when moral language becomes collective-action talk. Topic, ideology, and issue condition which moral foundations matter, showing that moral mobilization varies across political groupings and discussion contexts.",
    "A mixed-method case study of mass mushroom-emoji posting on Reddit develops 'botting' as repetitive communication produced manually, semi-automatically, or automatically. The findings show how apparently bot-like behavior can function as in-group participatory culture and provoke a performative counterpublic response.",
    "The article reconstructs the disappearance of the U.S. Joint Task Force Guantánamo Twitter account and develops methods for recovering institutional social-media traces. It argues that deletion and disconnection, not only official speech, are techniques through which carceral authority manages networked visibility.",
    "An Analysis of Topic Model Networks examines 2,059 Dutch news items about virtual assistants from 2011–2022. Coverage peaked in 2019 and later declined, while framing shifted from personal-use consequences toward broader societal implications, informing research on public understanding and adoption.",
]


def fetch_nms():
    url = "https://sage.cnpereading.com/toc/NMS/28/12"
    doc = html.fromstring(urlopen(url, timeout=45).read())
    rows = []
    for article in doc.xpath("//article"):
        links = article.xpath('.//h3[contains(@class,"journal-detail__article-title")]/a')
        if not links:
            continue
        link = links[0]
        title = " ".join(link.text_content().split()).replace(",X,", ", X, ")
        href = link.get("href")
        doi = href.split("/doi/")[-1]
        authors = [" ".join(x.text_content().split()) for x in article.xpath('.//span[contains(@class,"journal-detail__author")]/span[1]')]
        rows.append({"title": title, "doi": doi, "url": "https://doi.org/" + doi, "authors": ", ".join(authors) or "See publisher record"})
    assert len(rows) == len(summaries) == 31
    return url, rows


toc_url, nms_rows = fetch_nms()
nms_papers = []
toc = []
for row, summary in zip(nms_rows, summaries):
    p = paper(row["title"], row["authors"], "New Media & Society, 28(12)", "SAGE",
              row["url"], row["doi"], None, summary,
              "Communication top journal · complete issue",
              journalEdition="SSCI", jifQuartile="Q1", indexSource="Repository journals.json and official issue page",
              publicationDate="2026-12", publicationDateSource=toc_url,
              abstractLicense="No verbatim abstract is reproduced; English summary based on the publisher abstract.")
    nms_papers.append(p)
    toc.append({"title": row["title"], "url": row["url"], "articleType": "Research article", "status": "new",
                "abstractEn": summary, "abstractSource": row["url"],
                "abstractNote": "English summary based on publisher abstract; not a verbatim abstract."})

preprint = paper(
    "The Fabricated Front: Generative AI and the Opacity of Workplace Performance",
    "Tom van Nuenen, Pratik S. Sachdeva, Sahiba Chopra", "arXiv:2608.18369", "arXiv",
    "https://arxiv.org/abs/2608.18369", "10.48550/arXiv.2608.18369", "ai-wellbeing",
    "Using 1,250 interview transcripts from Anthropic's AI Interviewer dataset, the paper studies how generative AI makes effort and involvement less visible in workplace interaction. It identifies opacity around voice, provenance, vulnerability, attention, and investment, and argues that professionals protect identity-related signals more strongly than labor-related ones. The paper links these changes to collaborative trust, recognition, and the governance of inspectable human involvement, but it remains a preprint and does not estimate effects on a validated well-being outcome.",
    "Preprint · workplace AI and well-being adjacent mechanism · not peer reviewed",
    publicationType="preprint", peerReviewed=False, publicationStatus="preprint",
    publicationDate="2026-08-18", publicationDateSource="arXiv record; first posted 2026-08-18",
    arxivId="2608.18369", tierNote="Adjacent mechanism: workplace trust, recognition, and meaningful human involvement rather than a direct well-being scale.",
)

general = [paper(
    "Higher-achieving Norwegian schools show smaller gender gaps and weaker non-cognitive genetic associations with grades",
    "Sverre Ofstad, Perline A. Demange, Qi Qin, Rosa Cheesman, Fartein Ask Torvik, and Eivind Ystrom",
    "Nature Communications, Online First", "Springer Nature",
    "https://doi.org/10.1038/s41467-026-79919-2", "10.1038/s41467-026-79919-2", None,
    "Using data from 36,800 sixteen-year-old students in Norway and a within-family genetic design, the study examines how school context relates to gender gaps and associations between grades and polygenic indexes for cognitive and non-cognitive educational traits. Higher-average schools showed a 0.07-standard-deviation smaller gender gap per school-level standard deviation and weaker non-cognitive genetic associations, especially for boys. Schools with higher parental income and teacher education also showed weaker non-cognitive associations for both genders, identifying environments in which achievement differences are reduced.",
    "General top journal · confirmed social-science article",
    publicationDate="2026-11-28", publicationDateSource="Nature Communications article page",
    abstractLicense="Open-access article; this card uses an English summary.",
    socialScienceAssessment="confirmed",
    socialScienceReason="The study concerns educational inequality, school environments, gender, and socioeconomic context using population social-science data.",
)]

groups = [
    {"id":"ishow-speed","label":"甲亢哥访华","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"The direct IShowSpeed China-tour articles identified in current searches were already registered after the reset. No unused SSCI/SCIE JCR Q1–Q4 article directly testing overseas audience attitudes, national image, or mediated intergroup contact was verified; generic influencer and destination-image studies were not substituted."},
    {"id":"x-translation","label":"X自动翻译","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"No unused peer-reviewed study directly tested the worldwide Grok-powered X auto-translation rollout and its effects on cross-language replies, reposts, interaction depth, or relationship formation. Machine-translation quality papers were excluded."},
    {"id":"ai-wellbeing","label":"使用AI提升还是降低幸福感","target":2,"sortBy":"relevance-quality-date","papers":[],"shortfallReason":"All directly relevant formal workplace-GenAI and well-being articles verified in this run were already present in the permanent registry. No lower-relevance paper was used to fill the two slots."},
    {"id":"preprints","label":"Preprints · arXiv / SSRN / NBER","target":4,"sortBy":"topic-publication-date-desc","papers":[preprint],"shortfallReason":"One unused workplace-GenAI preprint passed the adjacent-mechanism threshold. No unused strict-relevance arXiv, SSRN, or NBER manuscript was verified for the dissertation, IShowSpeed, or X built-in translation topics."},
    {"id":"communication-issue","label":"传播学顶刊推荐","target":31,"sortBy":"issue","unit":"issue",
     "collection":{"journalId":"nms","journalName":"New Media & Society","kind":"issue","title":"Volume 28, Issue 12, December 2026","url":toc_url,"checkedAt":date,"complete":True,"toc":toc},"papers":nms_papers},
    {"id":"general-science","label":"综合顶刊推荐","target":1,"sortBy":"publicationDate","rotationJournalId":"nature-communications","selectedJournalId":"nature-communications","papers":general},
]

issue = {
    "schemaVersion":7,"layoutVersion":"compact-ideas-v1","date":date,
    "title":"Research ideas: reception, influencer visits, platform translation, and workplace AI",
    "summary":"Strict formal-paper vacancies, one workplace-GenAI preprint, the complete 31-article December issue of New Media & Society with English summaries, and one new Nature Communications social-science article.",
    "historyPolicy":"exclude-recommended","journalPolicy":"jcr-q1-q2-then-q3-q4-then-esci-then-other-peer-reviewed",
    "searchPlatforms":["Google Scholar","NBER","SSRN","arXiv"],
    "themeSearches":[
        {"topicId":"culture","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"Chinese mythology foreign audience reception character identification value congruence analogy","timeRange":"verified through 2026-12-02","purpose":"Dissertation screening","status":"all qualifying direct candidates found were already registered; no unused strict candidate"},
        {"topicId":"ishow-speed","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"IShowSpeed China tour overseas audience attitudes national image mediated intergroup contact","timeRange":"verified through 2026-12-02","purpose":"Foreign-influencer screening","status":"direct candidates already registered; no unused qualifying replacement"},
        {"topicId":"x-translation","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"X Twitter Grok built-in auto-translation cross-language replies reposts relationships","timeRange":"verified through 2026-12-02","purpose":"Platform-translation screening","status":"no unused strict-relevance formal paper or preprint"},
        {"topicId":"ai-wellbeing","platform":"Publisher sites, scholarly indexes, arXiv, SSRN, NBER","query":"workplace generative AI employee wellbeing engagement burnout meaningful work trust effort opacity","timeRange":"verified through 2026-12-02","purpose":"Workplace-AI screening","status":"formal candidates already registered; one unused adjacent-mechanism arXiv preprint selected"},
    ],
    "periodicalChecks":[
        {"platform":"SAGE Journals official issue mirror","query":"New Media & Society Volume 28 Issue 12 December 2026","timeRange":"checked 2026-12-02","purpose":"Complete communication-top-journal issue","status":"31 research articles verified with DOI and publisher abstract; all shown with non-verbatim English summaries"},
        {"platform":"Nature Communications","query":"latest social-science articles through 2026-12-02","timeRange":"checked 2026-12-02","purpose":"General top-journal rotation","status":"selected the newest verified unrecommended social-science article published 2026-11-28"},
    ],
    "searchNote":"Formal topic candidates were screened under the required SSCI/SCIE JCR hierarchy and then checked against the permanent registry. No formal downgrade was used because no unused lower-tier item passed the strict relevance threshold. The preprint section remains separate and explicitly non-peer-reviewed. All New Media & Society entries use concise English summaries based on publisher abstracts rather than verbatim republication.",
    "shortfallReason":"The dissertation, IShowSpeed, X translation, and formal workplace-AI sections remain vacant after strict relevance and permanent deduplication; three of four preprint topic slots are also vacant.",
    "groups":groups,"coreTracking":[],"coreTrackingNote":"No new owner-submitted core-paper request was present.",
    "dissertation":{"title":"从被看见到被接收","timeRange":"Current and high-relevance peer-reviewed research","selectionNote":"Direct Chinese-mythology audience-reception candidates found today were already in the reset-era registry. Adjacent cultural-distance work was not used merely to fill the section.","historyCoverage":"Checked the public index and permanent recommendation registry after the 2026-11-17 reset; inaccessible private notes remain outside this coverage.","selectedPapers":[],"papers":[],"topPapers":[],"shortfallReason":"Both dissertation slots remain vacant after strict relevance and permanent-history deduplication."},
}

(root/f"{date}.json").write_text(json.dumps(issue,ensure_ascii=False,indent=2)+"\n")
index=json.loads((root/"index.json").read_text()); index=[x for x in index if x["date"]!=date]
count=sum(len(g.get("papers",[])) for g in groups)
index.insert(0,{"date":date,"title":issue["title"],"summary":issue["summary"],"edition":"正式第59期","count":count,"file":f"{date}.json"})
(root/"index.json").write_text(json.dumps(index,ensure_ascii=False,indent=2)+"\n")
state=json.loads((root/"rotation-state.json").read_text()); state["updatedAt"]=date
state["communication"]["nms"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,reason="Verified the complete December 2026 issue with 31 research articles, DOI links, and English summaries.")
state["general"]["nature-communications"].update(lastAttemptAt=date,lastCheckedAt=date,status="completed",lastCompletedAt=date,lastRecommendedDoi="10.1038/s41467-026-79919-2",publicationDate="2026-11-28",socialScienceAssessment="confirmed",reason="Official social-sciences listing yielded an unrecommended education-inequality article.")
(root/"rotation-state.json").write_text(json.dumps(state,ensure_ascii=False,indent=2)+"\n")
print(root/f"{date}.json",count)
