LaclauGPT: Ideological Contestation Over AI 

Author: Tomi Toivio (tomi.toivio@helsinki.fi). This manuscript is human-written. Agents may proof-read, translate, format reference lists and add comments proposing improvements; they may not change the content. See human-in-the-loop and human-only editing. 

Abstract 

Artificial intelligence (AI) is both a heterogeneous set of sociotechnical arrangements and a contested political signifier. This paper develops a framework for analysing how competing political projects articulate AI in relation to social demands, collective identities, and imagined futures. Situated between Political Science, Social Data Science and the emerging field of Critical AI Studies, it uses the Anarcho-Computational/Discourse-Theoretical (AC/DT) approach which combines experimental computational methods and discourse theory.  

Accelerationism, existential-risk discourse, critical perspectives provide starting points for inquiry rather than a fixed ideological typology. The paper also develops LaclauGPT as an LLM-assisted methodology for identifying and comparing candidate discursive articulations in large textual datasets. Its central methodological principle is traceability: proposed interpretations must remain connected to source evidence, uncertainty, and human review.  

A prospective research design covers AI elites, grassroots mobilisation, and parliamentary and electoral politics. The paper contributes a conceptual framework and a validation-oriented research protocol; it does not report an empirical mapping of AI ideologies or establish the validity of the revised pipeline. Its broader aim is to make computational discourse analysis scalable without treating political meaning as a set of self-evident labels. 

Keywords: artificial intelligence; ideology; discourse theory; hegemony; sociotechnical imaginaries; large language models; critical AI studies; computational social science; social data science; multimodality; political science 

Author: Tomi Toivio, Helsinki Hub on Emotions, Populism and Polarisation (HEPPsinki), University of Helsinki. ORCID: 0000-0002-1335-0478. 

Funding acknowledgement: LaclauGPT has been developed in connection with CO3, ENDURE, and PLEDGE, supported by the European Union and the Research Council of Finland. 

1. Introduction 

Discourse about Artificial Intelligence has become increasingly important in parliamentary politics. The increasing technological capabilities of AI as a tool are undeniable, but there is debate about environmental and social costs, as well as questions about the long-term opportunities and threats of AI. 

Who should control technological development, whose interests it should serve, is it an opportunity or threat? AI can be articulated as a source of prosperity, an existential threat, an instrument of extraction, or a replacement for human labor. These descriptions connect technological change to competing political projects. They help establish which futures appear desirable, which risks deserve attention, and which actors participate in decision-making. 

The social consequences of AI cannot therefore be inferred from technological capabilities alone. They also depend on struggles over ownership, governance, labor, infrastructure, and the distribution of benefits and harms. Critical AI Studies provides a framework for examining these relationships by treating AI as a sociopolitical object shaped by ideology and power (Lindgren, 2023). Within this field, the present paper focuses on ideological contestation: the struggle to articulate AI within competing accounts of social order.  

Laclau and Mouffe’s discourse theory is particularly useful for this task because it examines how political identities and meanings are constituted through contingent relations (Laclau & Mouffe, 2001; Laclau, 2005).  

Rather than treating ideologies as stable containers into which texts can be sorted, this approach asks how actors connect demands, establish collective subjects, draw political frontiers, and seek to present particular projects as serving a wider community. It also distinguishes between the different roles that AI may acquire as a signifier. AI may organize a discourse as a nodal point, become contested between projects as a floating signifier, or represent a wider equivalential chain as a tendentially empty signifier. None of these roles follows automatically from the term’s ambiguity. 

The paper connects this conceptual problem to a methodological one: how can researchers investigate relational political meanings across datasets too large for exhaustive close reading? LaclauGPT addresses this problem through theory-guided, LLM-assisted pre-analysis. It proposes discursive interpretations and organises their supporting evidence for human evaluation. Its purpose is to extend the reach of interpretive research while retaining the possibility of rejecting the model’s reading. 

The research questions are: 

    What ideological formations and sociotechnical imaginaries compete to define AI and its social future? 

    How are these formations articulated across AI elite discourse, grassroots mobilisation, and parliamentary and electoral politics? 

    Under what conditions does AI function as a nodal point, a floating signifier, or a tendentially empty signifier? 

    How can LLM-assisted analysis operationalise discourse theoretical concepts, and how should its reliability, validity, and characteristic errors be evaluated? 

Questions 1–3 guide the prospective empirical programme. Question 4 structures the methodological contribution of this paper, which specifies an approach and an evaluation protocol rather than reporting completed validation.  

2. Anarcho-Computational/Discourse-Theoretical (AC/DT) Approach 

The Anarcho-Computational/Discourse-Theoretical (AC/DT) platform was developed for study of 2024 European Parliament elections by Palonen et al. (2026). The sofware implementation is available as open source software on GitHub (Toivio 2026). It consists of data collection, data analysis and data visualization modules, this paper focuses mostly on high-level description of the data analysis module. 

The AC/DT methodology and LaclauGPT software was originally developed in HEPP and HSSH for Pledge, CO3 and Endure projects. Endure and CO3 studied the 2024 European Parliament Elections while Endure focused on post-pandemic resilience and had older data from 2019 European Parliament elections. HEPP is the root in political science, HSSH is the root for social data science.  

The platform is called LaclauGPT as it uses the Discourse Theory (DT) developed by Ernesto Laclau and Chantal Mouffe as the core theory: Other theories and methods come from Data Science, Multimodal Social Semiotics, Critical Discourse Analysis.  

LaclauGPT keeps the parliamentary arena of the earlier research projects. This project adds the elite and grassroots arenas: elite is generating the ideology, parliamentary and grassroots arenas react to it.  

The earlier application of LaclauGPT to the 2024 European Parliament elections provides development context, not evidence that the revised methodology is valid for analysing AI discourse. 

 
 

This paper describes the research project, methodology and theory. It is divided into three sections: The research project belongs to the multidisciplinary field of Critical AI Studies, the project uses methodology of Computational Social Science, the core discipline is Political Science. It has grown out of HEPP and HSSH: The influences are clearly visible in theory and method. 

2. AI as a sociotechnical and ideological object 

2.1 Critical AI Studies, assemblage, and ideology 

Critical AI Studies brings together research on the social and political constitution of AI, including its relationships with labour, discrimination, surveillance, political economy, and governance.  

Simon Lindgren's Critical AI Studies ( 

Lindgren’s introduction to the Handbook of Critical Studies of Artificial Intelligence emphasises that AI technologies are socially shaped and that their apparently technical objectives embody choices about power and social priorities (Lindgren, 2023, pp. 17–18). Critical inquiry consequently extends beyond evaluating technical performance to examining how particular definitions of progress, intelligence, and efficiency become authoritative. 

An assemblage perspective helps establish the breadth of this object. DeLanda (2016, pp. 10–11) describes assemblages as emergent wholes whose components retain relative autonomy through relations of exteriority: components can participate in a whole without their identities being exhausted by it. Applied here as an analytical orientation, this perspective directs attention to the relationships among models, data, computational infrastructure, human labour, organisations, and users. AI is produced through these arrangements and cannot be adequately understood as an isolated algorithm. 

Assemblage theory and Laclaudian discourse theory are not treated as interchangeable ontologies. The former helps specify the heterogeneous sociotechnical object under investigation; the latter provides the principal concepts for analysing its political articulation. This division of analytical labour keeps material conditions in view without requiring a comprehensive synthesis of the two theories. It also avoids reducing AI either to discourse alone or to a technology whose political meaning is already settled by its technical properties. 

Building on Lindgren’s account of the reciprocal relationship between AI and ideology, the paper distinguishes three analytical dimensions. Ideologies shaping AI concern the priorities and assumptions informing its development and deployment. Ideologies reproduced through AI concern the social classifications and perspectives carried by AI systems and their outputs. Ideological contestation over AI concerns struggles to define what AI is, whom it should serve, and how it should be governed. The present study concentrates on the third dimension while recognising its connections to the first two. 

Here, ideological formations are understood as provisional configurations of meanings, demands, identities, and political projects. Their ideological significance lies partly in how they legitimise particular social arrangements and make contingent choices appear necessary or self-evident. This does not require assuming that participants are insincere or that ideology can be reduced to factual error. A technologically plausible forecast can still perform ideological work by presenting one distribution of power as the natural consequence of innovation. 

The study’s location within Critical AI Studies also requires reflexivity. Critical scholarship provides its analytical orientation, but critical interventions may themselves become objects of discourse analysis. The methodological task is to examine their articulations with the same evidentiary care applied to industry manifestos or existential-risk arguments, without assuming that these actors occupy equivalent positions of institutional power. 

2.2 Sociotechnical imaginaries 

Sociotechnical imaginaries connect visions of technological development to desirable forms of social life and social order (Jasanoff, 2015). Richter et al. (2023) show why this perspective is useful for AI: the term encompasses heterogeneous technologies, its public meaning remains negotiable, and substantial resources are committed to its anticipated consequences. Imagined futures matter because they can orient present investment, institutional priorities, and political action. 

This concept complements discourse theory by focusing attention on the social orders projected through accounts of technological change. An imaginary of abundance, for example, raises questions about who owns productive resources, how benefits are distributed, and whose agency is expanded. A discourse organised around catastrophic risk raises questions about who may define acceptable risk and exercise authority over development. 

The concepts should nevertheless remain distinct. A prediction or personal hope is not sufficient evidence of a collectively held, institutionally stabilised imaginary. Document-level analysis can identify candidate future visions, including diagnoses of the present, desirable outcomes, feared alternatives, and authorised agents of change. Their collective circulation and institutional expression require comparison across sources. Feared futures are examined in relation to the desirable orders they threaten, rather than automatically being equated with sociotechnical imaginaries in Jasanoff’s sense. 

2.3 An open field of competing formations 

 
The literature and the source texts suggest several useful starting points for examining AI contestation. Oldenburg and Papyshev (2025) examine accelerationist, existential-risk, and critical imaginaries. These are used as the basis for collection and analysis of ideological discourse.  

Accelerationist and techno-optimist discourse connects technological development to desirable social transformation. Andreessen’s (2023) The Techno-Optimist Manifesto provides a prominent source for studying articulations among technology, markets, growth, and human flourishing.  

Singularitarian visions, such as those advanced by Kurzweil (2005, 2024), likewise connect AI to radical future transformation. These traditions overlap in some respects, but techno-optimism, singularitarianism, and effective accelerationism should not be treated as synonyms. Nick Land is seen as a key influence of the current accelerationist movement.   

Existential-risk discourse centres the possibility that increasingly capable AI could threaten human survival. Yudkowsky and Soares (2025) provide an explicit statement of this position. The relevant analytical questions concern how such arguments construct threats, responsibilities, and legitimate interventions. Concern about AI safety alone does not establish adherence to an existential-risk formation, and “doomer” is better analysed as a situated political label than adopted as an unqualified description of all safety-oriented positions. 

Critical perspectives foreground the distribution of power and harm. DAIR’s research philosophy offers a source for examining alternative accounts of how AI research should be organised and whom it should benefit (Distributed AI Research Institute, 2022). It should be noted that Critical AI Studies are also included in this category.  (ADD AI CON) 
 
Gebru and Torres’s (2024) TESCREAL critique examines connections among transhumanism, extropianism, singularitarianism, cosmism, rationalism, effective altruism, and longtermism. TESCREAL is used here as their critical interpretation of overlapping intellectual traditions, not as a homogeneous identity shared by everyone associated with those traditions. 
 
This scheme is not complex enough to guide research. Accelerationism includes left-wing techno-optimists who complicate any simple opposition between technological enthusiasm and social critique. Srnicek and Williams (2015) and Bastani (2019) connect automation to post-work or postcapitalist futures. They see technological acceleration as a positive thing if it is under collective ownership. 

Donna Haraway, N.Katherine Hayles and Rosi Braidotti (Braidotti, 2013; Haraway, 1991; Hayles, 1999, 2017, 2025) offer posthuman cyborg politics and present a socialist-feminist challenge to established human–machine boundaries. These sources help make visible the possibility of supporting technological transformation while contesting capitalist ownership and control. They also dissolve the boundaries between a human and a machine. The result is an assemblage of collective intelligence. 

We use a four-quadrant model of AI ideology. The first dimension is attitude towards technological acceleration: This is the dimension from doomers to accelerationists and singularitarians who want to accelerate AI. The other dimension is the division between individualism and collectivism: left-wing accelerationism is traditional socialist collectivism, posthumanism dissolves the boundary between human and machine is dissolved into an assemblage of collective intelligence. 

So the four-quadrant model is AI Accelerationism, Left-Wing AI Accelerationism, AI X-Risk Doomerism and AI Critical. Initial data collection has shown it is difficult to find representatives of the left-wing accelerationist imaginary. So the model consists of: 

    AI Accelerationism: This includes Ray Kurweil’s and Ben Goertzel’s idealistic view of AI as a benefit to humanity. It includes the view AI is good for capitalist profits. A sub-group would be Nick Landian accelerationism which wants humanity to go extinct.  

    AI X-Risk Doomerism: This group believes AI is an existential risk to humanity. So it should be stopped at all costs.  

    Critical AI: This view includes Critical AI Studies. AI is not a magical technology but causes real-world problems. So it has to be regulated.   

    Left-Wing AI Accelerationism: This view ranges from left-wing accelerationism to posthuman cyborg politics.  

 
End Times Fascism (Klein & Taylor, 2026) and The Nerd Reich (Durán, 2026) are recent journalistic sources that show how AI has entered mainstream political discourse as a contested signifier. The imaginaries of AI are treated as part of the public imaginary. Therefore the academic dimension of Oldenburg and Papyshev (2025) is lost when the ideology enters parliamentary and grassroots arenas. The empty signifier “Artificial Intelligence” is treated as one part of a wider political ideology. 

Collected data is divided into three arenas: 

    Elite – this is the ideological elite of AI, including intellectuals shaping the discourse, CEOs of major AI corporations etc. 

    Parliamentary – parliamentary politics of democracies, including sources like parliamentarians, political parties, government agencies, mainstream media, universities etc. 

    Grassroots – anonymized discussions collected from social media, filtered by relevance for the research topic. Any discussion related to AI is relevant, AI protest groups are interesting sub-group.  

The research design includes mobilisation around employment, cultural production, surveillance, and data-centre development. Whether these concerns form a broader anti-AI political identity is an empirical question. Opposition to a particular application, infrastructure project, or ownership arrangement does not necessarily imply opposition to AI in general. The analysis should identify when heterogeneous grievances become linked and when they remain distinct. 

These perspectives are sensitising concepts rather than a closed typology. Actors may combine them, change position, distinguish between technologies, or decline to organise their politics around AI. Initial analysis therefore prioritises claims and relations over formation labels. Broader classifications follow comparison of the articulations present in the material. 

3. From discourse theory to computational analysis 

3.1. AC/DT and LaclauGPT 

This is a discussion of social data science and social science. AC/DT is a methodology developed in HEPP. It combines experimental, interpretive and iterative methods of computational social social science with discourse theory (DT). DT has been enriched with several methodologies and theories. This paper describes the core which provides the discourse theoretical analysis of multimodal social media data. Some methods remain experimental and are outside the scope of this paper.  

Jørgensen and Phillips (2002) advice researchers to combine Discourse Theory (DT) with Critical Discourse Analysis (CDA) since CDA has more developed methodologies. Günther Kress and Theo van Leeuwen (Kress, 2010; Kress & van Leeuwen, 2001, 2006; van Leeuwen, 2005) provide the multimodal methodology for analysis of videos and images. The multimodal methodologies include Social Semiotics and CDA. Multimodal Social Semiotics are connected to Discourse Theory using Moreno Barreneche (2023) as a source. 

Andersen (2003) suggests the use of several analytical strategies with discourse theory. Nico Carpentier’s (2017) Discursive-Material Knot enriches DT by connecting it to  Manuel DeLanda’s (2006/2019) Assemblage Theory. The result is an assemblage with two dimensions: Discursive – Material dimension and Agency – Structure dimension. Methodologies like Discourse Network Analysis, Controversy Mapping and Social Network Analysis are converted to this ontology to provide analytical strategies. These analytical strategies are experimental and outside the scope of this paper. 

3.2 Articulation and the political production of meaning 

Laclau and Mouffe (2001) understand articulation as a practice that establishes relations among elements and modifies their identities through those relations. A discourse is the structured totality produced through articulatory practice. Discourse in this sense is not limited to spoken or written language: it includes the meaningful organisation of social practices. Textual analysis can investigate aspects of that organisation, but cannot by itself exhaust the material and institutional processes through which it operates. 

For example, connecting AI to national competitiveness makes different political demands available than connecting it to labour exploitation. The analytical object is the relationship through which AI acquires a situated meaning. The co-occurrence of “AI” and “employment” is not sufficient: the text may promise job creation, anticipate displacement, dismiss such concerns, or quote someone else’s position. Coding must therefore identify the relation, its direction, and its attributed speaker. 

The distinction among nodal points, floating signifiers, and empty signifiers is central to this analysis. A nodal point partially fixes meaning within a discourse by organising relations among other signifiers. Its importance is relational rather than simply numerical. A floating signifier is subject to competing attempts at fixation across political projects. An empty signifier emerges when a particular signifier comes to represent a wider equivalential chain and an absent fullness that no particular demand can adequately embody (Laclau, 1996, 2005). 

These concepts describe different functions, not mutually exclusive kinds of word. AI could organise one discourse as a nodal point while also being contested between projects. Its tendential emptiness would require further evidence that it represents a broader project or community beyond its particular technological reference. Mere breadth, vagueness, or multiple meanings establishes none of these functions by itself. 

Equivalence links heterogeneous demands through a shared relationship to an obstacle or opposing order without eliminating their differences. Difference preserves or differentiates particular demands and positions; it may also describe their separate accommodation within an institutional order. It is not the name for the opposing side of a political frontier. Antagonism concerns a constitutive limit through which an identity is organised against what is represented as preventing its fulfilment (Laclau & Mouffe, 2001; Laclau, 2005). Policy disagreement, criticism, and negative sentiment are therefore insufficient on their own to demonstrate an antagonistic frontier. 

Collective subjects are likewise investigated as effects of articulation. “Workers,” “humanity,” or “innovators” may name a constituency, but their political significance depends on how the text constructs membership, common demands, and representation. Affective investment concerns the attachment through which a signifier, demand, or collective identity acquires political force. Sentiment analysis may assist with identifying evaluative language, but cannot establish this attachment. Fear, pride, anger, hope, or ambivalence must be interpreted in relation to their objects and the surrounding articulation. 

Palonen’s (2025) Formula of Populism provides a compact representation of collective identification, frontier construction, and affective investment. The notation is retained here as: 

$$ \text{Populism} = \text{Us}^{\text{Affects}{1}} + \text{Frontier}^{\text{Affects}{2}}. $$ 

The formula is an interpretive device, not a numerical model. “Us” concerns the collective subject being constituted; “Frontier” concerns the boundary through which that subject is defined. The workflow examines these relations when they are evidenced, while allowing for absent, ambiguous, or non-populist configurations. Finding an in-group and an opponent initiates a theoretical assessment; it does not mechanically establish that every conflict is populist. Affects are not assigned fixed positive and negative polarities in advance. 

Finally, hegemony concerns the contingent establishment of a particular articulation as a wider organising principle. Frequency, prominence, and repetition can guide inquiry but do not establish hegemony. Claims about hegemonic influence require evidence of uptake, stabilisation, exclusion of alternatives, or institutional consequences. They also require attention to whose speech has access to decision-making power. 

3.2 LLM structuralism as a methodological bridge 

The Anarcho-Computational / Discourse-Theoretical (AC/DT) framework combines Laclaudian discourse theory with methodological experimentation and computational social science (Koljonen et al., 2025). Its orientation draws on Feyerabend’s (1975) defence of methodological plurality and approaches to computational interpretation developed in Text as Data (Grimmer et al., 2022) and Data Theory (Lindgren, 2020). LaclauGPT extends this programme through the use of LLMs for multimodal preparation and theory-guided textual analysis. 

The connection between LLMs and structuralist theories of language provides one rationale for this approach. Kozlowski’s work on computational structuralism and Weatherby’s (2025) account of language machines connect contemporary language modelling to relational accounts of meaning. The relevant affinity with Saussure concerns linguistic value: a sign’s significance depends on its relations and differences within a system rather than on an intrinsic meaning possessed in isolation. 

Laclau and Mouffe extend this relational insight into an account of the political production and partial stabilisation of meaning. LLMs may be useful for identifying candidate relations because they process expressions in context and can propose connections among claims, identities, and evaluative language. This is a methodological affinity, not a claim that language modelling validates discourse theory. Statistical regularities in language do not, by themselves, establish political antagonism, affective attachment, or hegemony. 

The proposed division of labour is consequently interpretive and iterative. Models help locate passages, suggest relations, and support comparison; researchers evaluate those proposals against the source, its context, and alternative readings. Descriptive extraction is not a theory-free foundation beneath interpretation. Selecting a passage, identifying a speaker, or naming a demand already involves judgement. The workflow distinguishes outputs by their evidentiary requirements rather than imagining a clean separation between objective machine measurement and subjective human interpretation. 

Nelimarkka’s (2026) MarxistLLM provides a related example of making a theoretical orientation explicit through fine-tuning. LaclauGPT instead uses prompting and contextual material to specify its analytical protocol. This choice makes the protocol easier to inspect and revise without retraining the model. It does not make the analysis neutral or necessarily superior to fine-tuning. Both approaches require evaluation of how the theoretical orientation shapes what the model recognises and overlooks. 

3.4 Multimodal Social Semiotics 

Marianne Jorgensen and Louise J. Phillips advice researchers to combine the methods of Discourse Theory (DT) and Critical Discourse Analysis (CDA).  

Multimodal data includes video, images and text. Visual and audio content is converted to text using multimodal LLMs.  

I use the Multimodal theories of Gunther Kress and Theo van Leeuwen for the  

Ernesto Laclaun ja Chantal Mouffen diskurssiteoria on pääteoria. Ensin multimodaalinen data täytyy muuttaa tekstiksi, ja tähän käytän Gunther Kressin ja Theo van Leeuwenin multimodaalisuuden teorioita. 

Marianne Jorgensen ja Louise J. Phillips kehottavat kirjassaan Discourse Analysis as Theory and Method yhdistämään Ernesto Laclaun ja Chantal Mouffen diskurssiteorian ja Norman Fairclough'n kriittisen diskurssianalyysin teorioita ja menetelmiä. Kriittinen diskurssianalyysi on kehittänyt metodologiaa hyvin järjestelmällisesti, Laclau ja Mouffe ovat kehittäneet enemmän teoriaa. 

 

3.3 Development context 

LaclauGPT was developed by the author for research conducted at HEPPsinki in connection with CO3, ENDURE, and PLEDGE. An earlier version supported the collection and analysis of TikTok and Instagram material concerning the 2024 European Parliament elections. Collection ran from 1 May to 9 June 2024 using candidate accounts, election-related hashtags, and search queries, covering Bulgaria, Croatia, Finland, France, Germany, Hungary, Portugal, Spain, and Sweden. The earlier analysis and collection code are available in separate repositories (Toivio, 2025a, 2025b). 

That work motivated the use of multimodal models to produce textual representations of audiovisual material and the subsequent use of LLMs for preliminary discourse analysis. It also exposed practical difficulties in consolidating repeated entities, topics, and sentiment targets. These development experiences motivate the revised design, but they do not demonstrate its accuracy on a new corpus or its validity for a new research question. 

3.4 An evidence-linked workflow 

The primary unit of analysis is a source document or a context-preserving segment: for example, a post, manifesto section, parliamentary intervention, interview turn, or podcast segment. Each unit retains its source identifier, date, language, available speaker information, collection method, and relationship to any larger document. Segmentation must preserve enough surrounding material to interpret quotation, negation, argument structure, and speaker position. 

The proposed workflow has six stages: 

    Prepare and preserve sources. Retain the original text and record collection provenance. Where multimodal LLMs, speech recognition, OCR, video description, frame description, or translation is used, keep each derived representation identifiable and linked to the source. 

    Describe the document. Identify speakers, claims, topics, attributed positions, and relevant context. Distinguish the author’s position from quoted, rejected, hypothetical, or ironic statements. 

    Propose theoretical codes. Identify candidate articulations, demands, subject positions, signifier roles, equivalential relations, differences, frontiers, affective investments, and future visions. Attach supporting excerpts, uncertainty, and counter-evidence. Allow explicit abstention. 

    Resolve identities without erasing meanings. Match recurring names and expressions to a persistent codebook. Preserve original wording, contextual roles, and competing meanings. New entries and proposed merges remain provisional until reviewed. 

    Compare across the corpus. Organise candidate relations by actor, time, language, and arena. Examine how signifiers are contested, how demands become linked, and how articulations circulate. Repetition can support retrieval and comparison but cannot automatically validate a theoretical code. 

    Review and interpret. Researchers accept, revise, or reject coding proposals, document disagreements, and return to the underlying material. The resulting discourse analysis combines this reviewed evidence with contextual interpretation. 

The Formula of Populism is a conditional component of theoretical coding. Where relevant, it records the proposed collective subject, frontier, and affective investments together with their evidence. Other documents may support an articulation or imaginary code without supporting a populism assessment. 

Every theoretical code should retain the document identifier, exact evidence span, source field, proposed relation or role, model and prompt version, uncertainty, and review status. Mechanical checks establish whether a quotation occurs in the retained source representation; human review assesses whether it supports the proposed interpretation. A matching quotation can still be irrelevant, misattributed, or stripped of crucial context. Both forms of checking are therefore necessary. 

Persistent context should improve consistency without becoming a mechanism for reproducing earlier mistakes. Stable identifiers are useful for entities and recurring expressions, but semantic similarity is insufficient grounds for merging political meanings. The codebook should retain aliases, rejected matches, superseded identifiers, and the history of human decisions. Model-generated interpretations must not silently return as established contextual facts in later runs. 

The design is independent of a particular model family or hardware configuration. A study-specific run manifest should record the model version or digest, prompts, context inputs, generation parameters, serving software, and source-processing steps. Local inference is a practical option for controlling data access and recording computational conditions, but is not itself a guarantee of either reproducibility or valid interpretation. A temperature setting of zero likewise does not establish deterministic or theoretically superior results across systems. 

The revised pipeline is presented here as a methodological design informed by existing development. Claims about completed features, performance, and reproducibility require a versioned software release and reported evaluation. Detailed hardware routing, interface development, and implementation status belong in the accompanying software documentation. The main publication home for the next version and related papers is the LaclauGPT Discourse Analysis repository. 

4. Research design and validation 

4.1 Three arenas of AI contestation 

The empirical programme compares three arenas. The first is AI elite discourse, including entrepreneurs, researchers, and public intellectuals associated with influential companies, research organisations, and ideological movements. Sources include manifestos, blogs, interviews, podcasts, forums, and public social media posts. Actor selection should be justified through explicit criteria of institutional position, public visibility, or influence rather than assumed from ideological labels. 

The second is grassroots mobilisation around and against AI. This includes campaigns concerning safety, labour, surveillance, cultural production, infrastructure, and democratic control. The analysis asks whether and how particular demands become connected to broader political identities. Elite discourse and grassroots mobilisation are analytical arenas rather than mutually exclusive actor types: organisations and individuals may participate in both. 

The third is parliamentary and electoral politics. AI-related material can be selected from parliamentary debates, party programmes, campaign communications, and larger election datasets. This arena makes it possible to investigate how claims about AI become connected to established political cleavages and governance proposals. Institutional documents provide evidence of policy articulation, but links between public discourse and policy outcomes must be demonstrated rather than inferred from similar vocabulary. 

Collection combines digital ethnography with automated retrieval based on accounts, queries, and events. Ethnographic observation can identify relevant vocabulary, interpret local context, and reveal material missed by automated searches. Researcher fieldnotes remain a distinct source type: an observer’s interpretation cannot be treated as a direct statement by a participant. 

The initial scope is weighted towards the United States, the European Union, and Finland. This is a limitation of the sampling design, not a claim that these locations represent the global politics of AI. Analyses should remain attentive to whose labour, environments, and political agency appear within the sampled discourse, including references to communities outside these regions. The corpus cannot establish the perspectives of populations whose own discourse has not been collected. 

Each arena requires a declared observation period, inclusion criteria, language scope, and record of access constraints. Source lists and queries should be versioned, with exploratory collection distinguished from the primary analytical corpus. Reports should document duplication, missing material, uneven actor visibility, and the proportions obtained through different collection methods. Engagement metrics indicate platform activity; they do not directly measure public opinion or ideological support. 

Comparison proceeds from passages to documents, actor trajectories, competing articulations, and movement across arenas. A shared word is not sufficient evidence that an imaginary has travelled from an industry manifesto into parliamentary politics. Stronger evidence includes temporal sequence, explicit attribution, repeated relational patterns, and institutional uptake, considered alongside competing explanations. 

4.2 Validation as part of the method 

Validation evaluates whether the operational protocol produces useful and defensible interpretations, and where it fails. It does not assume that all discourse-theoretical judgements have one uncontested correct answer. Bounded coding tasks can be evaluated for agreement, while broader interpretations require attention to the quality of evidence, contextual adequacy, and plausible alternatives. 

A development sample should be used to refine prompts and clarify the codebook. A separate evaluation sample should then be held apart from those revisions. Its size and sampling strategy must be specified before performance claims are made. The held-out sample should represent all three arenas and deliberately include diverse source types, languages, predicted formations, uncertain outputs, and abstentions, subject to eligible cell sizes. The sampling manifest must preregister a minimum reportable cell size, document sparse and empty intersections, and distinguish allocation strata from descriptive coverage dimensions. Records without an evidenced arena assignment must be counted separately rather than silently assigned. Small cells may be pooled only under a stated theoretical justification; otherwise they remain exploratory or qualitative checks without separate agreement estimates. Cross-language and arena-by-language agreement claims require sufficient independently double-coded cases in every reported subgroup. For the pooled evaluation, elite, grassroots, and parliamentary records may be sampled together without arena quotas. All three arenas contribute evidence about how actors articulate AI as a political signifier. The manifest retains arena labels so readers can inspect the composition of the sample. In the 30 November 2026 frame audit, ETLA supplied 41 of the 42 Finnish-language elite records. This cell supports exploratory description only. Its concentration precludes a separate agreement estimate or generalisation to Finnish elite discourse. Evaluation must include documents on which the model proposes few or no theoretical codes, so that missed articulations can be detected as well as false positives. 

At least two trained researchers should independently code the evaluation material before seeing model outputs. Their initial judgements provide a basis for comparing human–human and model–human agreement without model-induced anchoring. Subsequent adjudication should preserve meaningful disagreements rather than erase them through a single consensus label. The human-coded dataset is an explicit interpretive benchmark, not an unquestionable ground truth. 

Evaluation should distinguish category presence, evidence accuracy, relation identification, speaker attribution, signifier role, collective-subject construction, frontier construction, and affective investment. Suitable measures include agreement statistics for bounded categories and precision, recall, or overlap measures for spans and sets. Results should report category prevalence and uncertainty, since high aggregate agreement can conceal poor performance on rare but theoretically important relations. 

Abstention requires its own assessment. Reports should state how much material receives a proposed interpretation and how error rates vary with that coverage. A model that avoids almost all coding may appear accurate while contributing little to the research. Conversely, confident coverage of nearly every document may signal theoretical forcing. Model-generated confidence should be treated as an output to evaluate, not as a calibrated probability of correctness. 

Robustness checks should compare the primary configuration with at least one alternative model and with prompts that remove ideological seed labels. This tests whether formation assignments depend excessively on the categories supplied by the researcher. Errors should be examined for their causes, including invented evidence, unsupported inference, missed context, irony, mistranslation, mistaken speaker attribution, and excessive entity merging. 

Controls must be specific to the construct under examination. A political text unrelated to AI can still contain antagonism and should not automatically receive no discourse-theoretical codes. A policy disagreement without a constitutive frontier should not receive an antagonism code merely because it is contentious. A text quoting an ideology to reject it should not be assigned that ideology as the author’s position. These cases test distinct failure modes rather than requiring blanket abstention. 

4.3 Limitations and reflexivity 

Theory-guided prompting can make a model produce plausible interpretations even when the framework fits the material poorly. Wachinger et al. (2025) document this problem in qualitative analysis, along with the need to check apparently credible quotations. For LaclauGPT, the consequence is practical: prompts must permit non-detection, require evidence, and invite counter-evidence, while evaluation tests whether these provisions actually work. 

Other limitations include ideological assumptions embedded in model training, fabrication, sensitivity to prompt wording, uneven language coverage, and loss of meaning during transcription or translation. These are related but distinct problems. They should not be combined into an unsupported claim that hallucination, bias, alignment, and theoretical forcing are all unsolvable. The relevant research question is how they affect this analytical task, how often they occur, and whether the proposed safeguards reduce their impact. 

Multimodal analysis introduces additional interpretive layers. A transcript, OCR output, or model-generated image description is a transformation of the source. It may omit intonation, editing, visual symbolism, or contradictions between speech and imagery. Textual evidence drawn from such representations must remain labelled accordingly. A validation sample should compare transformed material with the original media, and multilingual evaluation should examine source-language and translated readings where feasible. 

Human review does not automatically resolve these problems. Researchers can share model assumptions, overlook systematic omissions, or accept fluent outputs too readily. Independent initial coding, examination of negative cases, explicit disagreement records, and return to full source context are intended to limit these risks. The researcher’s role as both developer and analyst should also be acknowledged when interpreting favourable assessments of the tool. 

The resulting findings remain situated within a theoretical framework and a sampling design. LaclauGPT cannot establish the truth of discourse theory by finding categories supplied in its own prompts. It can support an empirically accountable use of that theory by making proposed relations visible, contestable, and traceable. Researchers can then develop substantive corpus-level interpretations, including arguments about hegemony, where the combined evidence warrants them. 

4.4 Research ethics and data stewardship 

Public accessibility does not remove the need for ethical judgement about collection, analysis, and publication. The study should document the purposes of processing, applicable permissions, sensitive-data risks, access arrangements, retention, and quotation practices. Searchable quotations can identify ordinary participants even when names are removed; reporting choices should take this risk into account. 

Data must be processed through infrastructure appropriate to the study’s data-management arrangements. Model selection or automatic routing should not override those arrangements. Reproducibility materials can include versioned code, prompts, schemas, and synthetic examples where source data cannot be shared. Synthetic examples can demonstrate software behaviour, but validation of political interpretation requires appropriately governed, naturally occurring material. 

5. Conclusion 

AI is a site of ideological contestation because its social meaning, purposes, and governance remain objects of political struggle. Laclaudian discourse theory provides concepts for examining how actors connect it to demands, identities, antagonisms, and claims to represent a wider social good. Sociotechnical imaginaries complement this analysis by identifying the forms of social order projected through technological futures, while an assemblage perspective keeps the heterogeneous material and organisational conditions of AI in view. 

LaclauGPT translates part of this inquiry into an evidence-linked computational workflow. Its contribution is to support the identification and comparison of candidate articulations while preserving source context, uncertainty, and opportunities for revision. This requires distinguishing co-occurrence from articulation, difference from antagonism, ambiguity from emptiness, sentiment from affective investment, and visibility from hegemony. 

The next empirical task is to evaluate that workflow and apply it across elite discourse, grassroots mobilisation, and parliamentary and electoral politics. The value of the approach will depend on the quality of the resulting interpretations, the errors it makes visible, and the extent to which it helps researchers investigate patterns that would otherwise be difficult to compare. The aim is a computationally assisted discourse analysis whose interpretive commitments are explicit and whose claims remain open to challenge. 

References 

Andersen, N. Å. (2003). Discursive analytical strategies: Understanding Foucault, Koselleck, Laclau, Luhmann. Policy Press. 

Andreessen, M. (2023, October 16). The techno-optimist manifesto. Andreessen Horowitz. https://a16z.com/the-techno-optimist-manifesto/ 

Bastani, A. (2019). Fully automated luxury communism. Verso. 

Bennett, J. (2010). Vibrant matter: A political ecology of things. Duke University Press. 

Braidotti, R. (2013). The posthuman. Polity Press. 

Carpentier, N. (2019). Enriching discourse theory: The discursive-material knot as a non-hierarchical ontology. Global Discourse, 9(2), 369–384. https://doi.org/10.1332/204378919X15526540593633 

Carpentier, N. (2021). Doing justice to the agential material: A reflection on a non-hierarchical repositioning of the discursive and the material. Journal of Language and Politics, 20(1), 112–128. https://doi.org/10.1075/jlp.20045.car 

Carpentier, N. (2017). The discursive-material knot: Cyprus in conflict and community media participation. Peter Lang. https://doi.org/10.3726/978-1-4331-3754-9 

Carrilho, K., Fontolan, M., Hernández, E., Silva, G., Horsmanheimo, L., Linnamäki, K., Political Science, & Helsinki Hub on Emotions, P. and P. (2024). Polarisation and Disinformation in Brazil&apos;s COVID19 Vaccination Onset on X (former Twitter). 

DeLanda, M. (2016). Assemblage theory. Edinburgh University Press. 

DeLanda, M. (2019). A new philosophy of society: Assemblage theory and social complexity. Bloomsbury Academic. (Original work published 2006) 

Distributed AI Research Institute. (2022). DAIR research philosophy, version 1.0. https://dair-institute.org/research-philosophy/ 

Durán, G. (2026). The nerd reich: Silicon Valley fascism and the war on democracy. Avid Reader Press. 

Ejsing, M., & Tønder, L. (2022). Enriching discourse theory: The discursive-material knot as a non-hierarchical ontology: A reply to Nico Carpentier. In S. Sim (Ed.), Reflections on post-Marxism: Laclau & Mouffe's project of radical democracy in the 21st century (pp. 123–127). Policy Press. https://doi.org/10.1332/policypress/9781529221831.003.0011 

Feyerabend, P. (1975). Against method: Outline of an anarchistic theory of knowledge. New Left Books. 

Gebru, T., & Torres, É. P. (2024). The TESCREAL bundle: Eugenics and the promise of utopia through artificial general intelligence. First Monday, 29(4). https://doi.org/10.5210/fm.v29i4.13636 

Grimmer, J., Roberts, M. E., & Stewart, B. M. (2022). Text as data: A new framework for machine learning and the social sciences. Princeton University Press. 

Hayles, N. K. (1999). How we became posthuman: Virtual bodies in cybernetics, literature, and informatics. University of Chicago Press. How We Became Posthuman.pdf 

Hayles, N. K. (2017). Unthought: The power of the cognitive nonconscious. University of Chicago Press. https://doi.org/10.7208/chicago/9780226447919.001.0001 Unthought.pdf 

Hayles, N. K. (2025). Bacteria to AI: Human futures with our nonhuman symbionts. University of Chicago Press. https://doi.org/10.7208/chicago/9780226837468.001.0001 

Jasanoff, S. (2015). Future imperfect: Science, technology, and the imaginations of modernity. In S. Jasanoff & S.-H. Kim (Eds.), Dreamscapes of modernity: Sociotechnical imaginaries and the fabrication of power (pp. 1–33). University of Chicago Press. https://doi.org/10.7208/chicago/9780226276663.001.0001 
 
Jørgensen, M. W., & Phillips, L. J. (2002). Discourse analysis as theory and method. SAGE Publications. 

Koljonen, J., Carrilho, K., & Palonen, E. (2025). The struggle over masks on Twitter: An AC/DT approach to Finnish pandemic governance. In E. Kerr, E. Bužinkić, & J. Foley (Eds.), The organisation of irresponsibility? Reassessing COVID-19 in Europe (pp. 132–163). Brill. https://doi.org/10.1163/9789004747784_007 

Kozlowski, A. C. (2026). Computational structuralism: Toward a formal theory of meaning in the age of digital intelligence. Theory and Society. https://doi.org/10.1007/s11186-025-09585-z 

Klein, N., & Taylor, A. (2026). End times fascism and the fight for the living world. Farrar, Straus and Giroux. 

Kress, G. (2010). Multimodality: A social semiotic approach to contemporary communication. Routledge. Multimodality(2).pdf 

Kress, G., & van Leeuwen, T. (2001). Multimodal discourse: The modes and media of contemporary communication. Arnold. Multimodal Discourse The Modes.pdf 

Kress, G., & van Leeuwen, T. (2006). Reading images: The grammar of visual design (2nd ed.). Routledge. 

Kurzweil, R. (2005). The singularity is near: When humans transcend biology. Viking. 

Kurzweil, R. (2024). The singularity is nearer: When we merge with AI. Viking. 

Laclau, E. (1996). Emancipation(s). Verso. 

Laclau, E. (2005). On populist reason. Verso. 

Laclau, E., & Mouffe, C. (2001). Hegemony and socialist strategy: Towards a radical democratic politics (2nd ed.). Verso. 
 
Lindgren, S. (2024). Critical theory of AI. Polity Press. 

Lindgren, S. (2020). Data theory: Interpretive sociology and computational methods. Polity. 

Lindgren, S. (2023). Introducing critical studies of artificial intelligence. In S. Lindgren (Ed.), Handbook of critical studies of artificial intelligence (pp. 1–19). Edward Elgar Publishing. https://doi.org/10.4337/9781803928562 

Moreno Barreneche, S. (2023). The social semiotics of populism. Bloomsbury Academic. 

Nelimarkka, M. (2026). MarxistLLM: Fine-tuning a language model with a Marxist worldview. Big Data & Society, 13(2). https://doi.org/10.1177/20539517261447831 

Oldenburg, N., & Papyshev, G. (2025). The stories we govern by: AI, risk, and the power of imaginaries. Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society, 8(2), 1939–1950. https://doi.org/10.1609/aies.v8i2.36686 

Palonen, E. (2025). The birth and death of liberal democracy in Hungary: The populist logic of polarisation as hegemony. Helsinki University Press. https://doi.org/10.33134/pro-et-contra-4 

Palonen, E., Alekseev, A., Toivio, T., Koljonen, J., Carrilho, K., & Agarwal, V. (2026). Studying the 2024 European elections through short videos: An AC/DT approach. Anali Hrvatskog politološkog društva, 23(1), 167–198. https://doi.org/10.20901/an.23.06 

Richter, V., Katzenbach, C., & Schäfer, M. S. (2023). Imaginaries of artificial intelligence. In S. Lindgren (Ed.), Handbook of critical studies of artificial intelligence (pp. 209–223). Edward Elgar Publishing. https://doi.org/10.4337/9781803928562.00024 

Srnicek, N., & Williams, A. (2015). Inventing the future: Postcapitalism and a world without work. Verso. 

Toivio, T. (2026). LaclauGPT: A Computational Discourse Analysis Framework (Version 0.1.0) [Computer software]. https://doi.org/10.5281/zenodo.24714838 

Toivio, T. (2025a). LaclauGPT multimodal analysis [Computer software]. GitHub. https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis 

Toivio, T. (2025b). LaclauGPT TikTok scraper [Computer software]. GitHub. https://github.com/TomiToivio/LaclauGPT-TikTok-Scraper 
 
van Leeuwen, T. (2005). Introducing social semiotics. Routledge. 

Wachinger, J., Bärnighausen, K., Schäfer, L. N., Scott, K., & McMahon, S. A. (2025). Prompts, pearls, imperfections: Comparing ChatGPT and a human researcher in qualitative data analysis. Qualitative Health Research, 35(9), 951–966. https://doi.org/10.1177/10497323241244669 

Weatherby, L. (2025). Language machines: Cultural AI and the end of remainder humanism. University of Minnesota Press. 

Yudkowsky, E., & Soares, N. (2025). If anyone builds it, everyone dies: Why superhuman AI would kill us all. Little, Brown and Company. 

 
 
AC/DT 

Anarcho-Computational/Discourse-Theoretical (AC/DT) framework was developed in HEPP for computational processing of text-based social media like Twitter. 
Anarcho-Computational refers to Simon Lindgren’s 2020 book Data Theory: Interpretive Sociology and Computational Methods. This book is the main source of inspiration for development of computational methods. Lindgren writes there is a need for creative and anarchistic computational methods and refers to Feyerabend’s epistemological anarchy.  

Discourse-Theoretical refers to the discourse theory of Ernesto Laclau and Chantal Mouffe. DT is the methodological and theoretical core of AC/DT.  

LaclauGPT updates AC/DT in two ways: It adds Multimodality and LLMs. It processes multimodal social media like TikTok and Instagram. LaclauGPT was originally developed for 2024 European parliament elections. It is for collection, analysis and visualization of political short videos collected from TikTok and Instagram. It was possible to create a transcript of the video’s audio content and analyze it using old text analysis tools. Analysis of the actual video content was not possible using older data science tools and multimodal LLMs using Ollama were the best available method. They were also used to analyze the text data. 

 

Analyyttinen  Strategia 

Ernesto Laclaun ja Chantal Mouffen diskurssiteoria on pääteoria. Ensin multimodaalinen data täytyy muuttaa tekstiksi, ja tähän käytän Gunther Kressin ja Theo van Leeuwenin multimodaalisuuden teorioita. 

Marianne Jorgensen ja Louise J. Phillips kehottavat kirjassaan Discourse Analysis as Theory and Method yhdistämään Ernesto Laclaun ja Chantal Mouffen diskurssiteorian ja Norman Fairclough'n kriittisen diskurssianalyysin teorioita ja menetelmiä. Kriittinen diskurssianalyysi on kehittänyt metodologiaa hyvin järjestelmällisesti, Laclau ja Mouffe ovat kehittäneet enemmän teoriaa.  

a.  

Niels Åkerstrøm Andersen kehottaa kirjassaan Discursive analytical strategies - Understanding Foucault, Koselleck, Laclau, Luhmann yhdistämään Michel Foucaultin diskurssianalyysin, Ernesto Laclaun diskurssiteorian ja Niklas Luhmannin järjestelmäteorian. Yhdistelen vaiheessa 2 yhdistelen Foucaultin diskurssianalyysia (DA), Ernesto Laclaun diskurssiteoriaa (DT) ja Norman Faircloughin kriittistä diskurssianalyysiä (CDA). Niklas Luhmannin järjestelmäteoriaa käsittelen vaiheessa 3. 

Jacob Torfing laskee kirjassaan New Theories of Discourse Laclau, Mouffe and Žižek myös Slavoj Žižekin diskurssiteorian edustajaksi. Nico Carpentier on todennut että Laclaun ja Mouffen diskurssi on materiaalista ja laajentaa teoriaa vielä radikaalimmin Manuel DeLandan ja Jane Bennettin assemblaasiteorioiden suuntaan. 

Olen käyttänyt Laclaun ja Mouffen diskurssiteoriaa pääteoriana ja laajentanut sitä tarvittaessa muiden menetelmien suuntaan. Selkeimmin tämä näkyy osan yksi multimodaalisen sosiaalisen semiotiikan menetelmissä.   

Osassa kolme laajennan Laclaun ja Mouffen teoriaa paljon radikaalimmin. Diskurssi on materiaalista: Tässä näkyy samankaltaisuus Manuel DeLandan assemblaasiteorian, Bruno Latourin aktanttiverkostoanalyysin kanssa.  
 
Suurin osa näistä kokeellisemmista menetelmistä rajautuu tämän paperin ulkopuolelle. 
 
LaclauGPT:ssä on kolme erillistä komponenttia joilla on erilaiset tehtävät. Nämä on järkevää jakaa komponentteihin myös siksi, että vaihe 1 vaatii multimodaalisia kielimalleja jotka vaativat tehokkaamman ympäristön kuin vaihe 2 johon riittävät pienemmät ei-multimodaaliset kielimallit. Vaihe 3 on kokeellinen eikä sitä käsitellä tarkemmin tässä paperissa.  

    Multimodaalinen sosiaalinen semiotiikka ja multimodaalinen (kriittinen) diskurssianalyyysi - Gunther Kress ja Theo van Leeuwen 

    Diskurssiteoria - Ernesto Laclau ja Chantal Mouffe 

    Analyyttiset Strategiat – monia teorioita 

Vaihe 1: Multimodaalinen Sosiaalinen Semiotiikka 

 

Aluksi multimodaalinen data täytyy muuttaa tekstiksi jotta sitä voidaan analysoida diskurssianalyysin menetelmillä. Alkuperäinen päätarkoitus on käsitellä poliittisia TikTok ja Instagram -videoita. Videoiden lisäksi voidaan käsitellä kuvatiedostot, äänitiedostot, tekstisisältö ja metadata. Kuva ja ääni siis muutetaan tekstimuotoon.  

Sisältöä myös analysoidaan multimodaalisen sosiaalisen semiotiikan menetelmällä. Menetelmän ensisijainen lähde on Gunther Kressin kirja Multimodality: A Social Semiotic Approach to Contemporary Communication.    

Poliittinen sisältöanalyysi perustuu Sebastian Morreno Barrachen kirjaan The Social Semiotics of Populism. Teos on sopiva juuri Ernesto Laclaun teoriaan. 

 
Multimodaalinen aineisto muutetaan tekstiksi.  

    Esikäsittely: Videon ääniraita muutetaan tekstiksi Whisper-puheentunnistuksen avulla. Videon kohtaukset tunnistetaan OpenCV-ohjelmistolla ja jokaisesta kohtauksesta otetaan yksi avainkehys erilliseksi kuvatiedostoksi. 

    Koko video käsitellään multimodaalisen videomallin avulla. Multimodaalinen videomalli kuvaa videon narratiivin aikaleimojen kanssa. Kielimallin kehote perustuu multimodaalisen sosiaalisen semiotiikan malliin. Tuloksena on kuvaus ja analyysi videon visuaalisesta sisällöstä ja ääniraidasta. Videomalli osaa käsitellä myös ääniraidan. 

    Multimodaalinen kielimalli käsittelee videon avainkehykset kuvatiedostoina. Kehote perustuu multimodaalisen sosiaaliseen semiotiikkaan. Tuloksena on kuvaus ja analyysi kuvan visuaalisesta sisällöstä.  

    Multimodaalinen tekstimalli tekee yhteenvedon videon metatietojen, kohdan 1 tuottaman ääniraidan transkription, kohdan 2 tuottaman videoanalyysin ja kohdan 3 tuottaman kuva-analyysin perusteella. Kehote perustuu jälleen multimodaalisen sosiaalisen semiotiikan teoriaan.  

    Kielimalli muuttaa ihmisille suunnatun vapaamuotoisen tekstin strukturoiduksi dataksi. Ulostulo muutetaan siis JSON-tiedostomuotoon jotta se voidaan jäsentää data-analyysiä ja visualisointia varten. 
     
    Yhteiskuntatieteissä mielenkiintoni on jakautunut kolmeen teoreettiseen jatkumoon joiden keskeisimmät teoreetikot ovat Ernesto Laclau, Gilles Deleuze ja Niklas Luhmann. Näistä Ernesto Laclau on tässä tutkimuksessa kaikkein keskeisin metodologinen ja teoreettinen vaikute. 
     
    Gilles Deleuze –haarassa keskeisiä hahmoja ovat Gilles Deleuze ja Felix Guattari, Antonio Negri ja Michael Hardt. Tähän lasken mukaan myös posthumanistiset ajattelijat: Jane Bennett,  

 

Vaihe 2: Diskurssianalyysi, diskurssiteoria ja kriittinen diskurssianalyysi 

Marianne Jorgensen ja Louise J. Phillips kehottavat kirjassaan Discourse Analysis as Theory and Method yhdistämään Ernesto Laclaun ja Chantal Mouffen diskurssiteorian ja Norman Fairclough'n kriittisen diskurssianalyysin teorioita ja menetelmiä. Kriittinen diskurssianalyysi on kehittänyt metodologiaa hyvin järjestelmällisesti, Laclau ja Mouffe ovat kehittäneet enemmän teoriaa.  

Niels Åkerstrøm Andersen kehottaa kirjassaan Discursive analytical strategies - Understanding Foucault, Koselleck, Laclau, Luhmann yhdistämään Michel Foucaultin diskurssianalyysin, Ernesto Laclaun diskurssiteorian ja Niklas Luhmannin järjestelmäteorian. Yhdistelen vaiheessa 2 yhdistelen Foucaultin diskurssianalyysia (DA), Ernesto Laclaun diskurssiteoriaa (DT) ja Norman Faircloughin kriittistä diskurssianalyysiä (CDA). Niklas Luhmannin järjestelmäteoriaa käsittelen vaiheessa 3. 

Jacob Torfing laskee kirjassaan New Theories of Discourse Laclau, Mouffe and Žižek myös Slavoj Žižekin diskurssiteorian edustajaksi. Nico Carpentier on todennut että Laclaun ja Mouffen diskurssi on materiaalista ja laajentaa teoriaa vielä radikaalimmin Manuel DeLandan ja Jane Bennettin assemblaasiteorioiden suuntaan. 

Olen käyttänyt Laclaun ja Mouffen diskurssiteoriaa pääteoriana ja laajentanut sitä tarvittaessa muiden menetelmien suuntaan. Selkeimmin tämä näkyy osan yksi multimodaalisen sosiaalisen semiotiikan menetelmissä.   

Osassa kolme laajennan Laclaun ja Mouffen teoriaa paljon radikaalimmin. Diskurssi on materiaalista: Tässä näkyy samankaltaisuus Manuel DeLandan assemblaasiteorian, Bruno Latourin aktanttiverkostoanalyysin kanssa.  
 
Suurin osa näistä kokeellisemmista menetelmistä rajautuu tämän paperin ulkopuolelle.  

Vaihe 3: Assemblaasiteoria, graafiteoria ja posthumanismi 

Vaihe 3 on kokeellinen yhdistelmä teorioita ja metodologioita. Tavoitteena on muuttaa diskurssianalyysin tulokset graafiksi joka voidaan visualisoida. Samalla graafin tuottamiseksi sisältöä analysoidaan uudelleen eri menetelmillä. 

Assemblaasiteorian kanoninen versio on esitetty Manuel DeLandan kirjassa Assemblage Theory. Se sopii hyvin yhteen laskennallisten menetelmien kanssa, koska graafien käsittelyyn ja visualisointiin on erittäin kehittyneitä työkaluja. Yleisin graafeja käyttävä menetelmä on sosiaalinen verkostoanalyysi (SNA). Manuel DeLandan assemblaasiteoriassa sosiaaliset verkostot ovat vain yksi assemblaasin muoto. 

Näen assemblaasiteorian jatkumona joka perustuu Benedictus de Spinozan panteistisesta filosofiasta, jossa koko maailmankaikkeus kuvataan assemblaasiksi. Teorian moderni syntypiste on Gilles Deleuzen ja Felix Guattarin Anti-Oidipus ja A Thousand Plateaus. Antonio Negrin ja Michael Hardtin Empire on teorian poliittinen huippupiste. Assemblaasiteoria on näkyvillä posthumanismissa ja uusmaterialismissa: Jane Bennett, N.Katherine Hayles ja Karen Barad esittävät mielenkiintoisia assemblaaseja.   

 

Lähteet 

Baruch de Spinoza: Ethics 

Lindgren, S. (2020). Data Theory: Interpretive Sociology and Computational Methods (1st ed.). Polity Press. 

 
Antonio Negri ja Michael Hardt: Empire 

Gilles Deleuze ja Felix Guattari: Anti-Oidipus 

Gilles Deleuze ja Felix Guattari: A Thousand Plateaus 

Laclau, E., & Mouffe, C. (2014). Hegemony and socialist strategy: Towards a radical democratic politics. Verso. (Original work published 1985) 

 
Marianne Jorgensen ja Louise J. Phillips: Discourse Analysis as Theory and Method 

Niels Åkerstrøm Andersen: Discursive analytical strategies - Understanding Foucault, Koselleck, Laclau, Luhmann 

Manuel DeLanda: Assemblage Theory 

Kress, G. (2010). Multimodality: A Social Semiotic Approach to Contemporary Communication. Routledge. ISBN 978-0-415-32061-0. 

Kress, G., & van Leeuwen, T. (2001). Multimodal Discourse: The Modes and Media of Contemporary Communication. Arnold. ISBN 0-340-60877-3. 

van Leeuwen, T. (2005). Introducing Social Semiotics. Routledge. ISBN 0-415-24944-9. 

Kress, G., & van Leeuwen, T. (2006). Reading Images: The Grammar of Visual Design (2nd ed.). Routledge. ISBN 978-0-415-31915-7. 

Moreno Barreneche, S. (2023). The Social Semiotics of Populism. Bloomsbury Academic. Particularly chapters 3–6 (existing political extension; not one of the four supplied texts). 

Stuart Sim: Reflections on Post-Marxism Laclau and Mouffe’s Project of Radical Democracy in the 21st Century 

Nico Carpentier: The Discursive-Material Knot 

Jason Glynos and David Howarth: Logics of Critical Explanation in Social and Political Theory 

Oliver Marchart: Thinking Antagonism 

Slavoj Žižek: Hegel in a Wired Brain 

Slavoj Žižek: The Sublime Object of Ideology 

 
 

Slavoj Žižek:  

Laclau and Mouffe: The Radical Democratic Imaginary 

Jacob Torfing: New Theories of Discourse Laclau, Mouffe and Žižek - cool, Žižek is DT too! 

   
