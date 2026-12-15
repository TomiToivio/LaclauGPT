# LaclauGPT: Ideological Contestation Over AI

> **Author: Tomi Toivio (tomi.toivio@helsinki.fi).** This manuscript is human-written. Agents may proof-read, translate, format reference lists and add comments proposing improvements; they may not change the content. See [human-in-the-loop and human-only editing](docs/HUMAN_IN_THE_LOOP.md).

## Abstract

Artificial intelligence (AI) is both a heterogeneous set of sociotechnical arrangements and a contested political signifier. This paper develops a framework for analysing how competing political projects articulate AI in relation to social demands, collective identities, and imagined futures. Situated between Political Science, Social Data Science and the emerging field of Critical AI Studies, it uses the Anarcho-Computational/Discourse-Theoretical (AC/DT) approach which combines experimental computational methods and discourse theory.

Accelerationism, existential-risk discourse, and critical perspectives provide starting points for inquiry rather than a fixed ideological typology. The paper also develops LaclauGPT as an LLM-assisted methodology for identifying and comparing candidate discursive articulations in large textual datasets. Its central methodological principle is traceability: proposed interpretations must remain connected to source evidence, uncertainty, and human review.

A prospective research design covers AI elites, grassroots mobilisation, and parliamentary and electoral politics. The paper contributes a conceptual framework and a validation-oriented research protocol; it does not report an empirical mapping of AI ideologies or establish the validity of the revised pipeline. Its broader aim is to make computational discourse analysis scalable without treating political meaning as a set of self-evident labels.

**Keywords:** artificial intelligence; ideology; discourse theory; hegemony; sociotechnical imaginaries; large language models; critical AI studies; computational social science; social data science; multimodality; political science

**Author:** Tomi Toivio, Helsinki Hub on Emotions, Populism and Polarisation (HEPPsinki), University of Helsinki. ORCID: 0000-0002-1335-0478.

**Funding acknowledgement:** LaclauGPT has been developed in connection with CO3, ENDURE, and PLEDGE, supported by the European Union and the Research Council of Finland.

## 1. Introduction

Discourse about Artificial Intelligence has become increasingly important in parliamentary politics. The increasing technological capabilities of AI as a tool are undeniable, but there is debate about environmental and social costs, as well as questions about the long-term opportunities and threats of AI.

Who should control technological development, whose interests it should serve, is it an opportunity or threat? AI can be articulated as a source of prosperity, an existential threat, an instrument of extraction, or a replacement for human labor. These descriptions connect technological change to competing political projects. They help establish which futures appear desirable, which risks deserve attention, and which actors participate in decision-making.

The social consequences of AI cannot therefore be inferred from technological capabilities alone. They also depend on struggles over ownership, governance, labor, infrastructure, and the distribution of benefits and harms. Critical AI Studies provides a framework for examining these relationships by treating AI as a sociopolitical object shaped by ideology and power (Lindgren, 2023). Within this field, the present paper focuses on ideological contestation: the struggle to articulate AI within competing accounts of social order.

Laclau and Mouffe’s discourse theory is particularly useful for this task because it examines how political identities and meanings are constituted through contingent relations (Laclau & Mouffe, 2001; Laclau, 2005).

Rather than treating ideologies as stable containers into which texts can be sorted, this approach asks how actors connect demands, establish collective subjects, draw political frontiers, and seek to present particular projects as serving a wider community. It also distinguishes between the different roles that AI may acquire as a signifier. AI may organize a discourse as a nodal point, become contested between projects as a floating signifier, or represent a wider equivalential chain as a tendentially empty signifier. None of these roles follows automatically from the term’s ambiguity.

The paper connects this conceptual problem to a methodological one: how can researchers investigate relational political meanings across datasets too large for exhaustive close reading? LaclauGPT addresses this problem through theory-guided, LLM-assisted pre-analysis. It proposes discursive interpretations and organises their supporting evidence for human evaluation. Its purpose is to extend the reach of interpretive research while retaining the possibility of rejecting the model’s reading.

The research questions are:

1. What ideological formations and sociotechnical imaginaries compete to define AI and its social future?

2. How are these formations articulated across AI elite discourse, grassroots mobilisation, and parliamentary and electoral politics?

3. Under what conditions does AI function as a nodal point, a floating signifier, or a tendentially empty signifier?

4. How can LLM-assisted analysis operationalise discourse theoretical concepts, and how should its reliability, validity, and characteristic errors be evaluated?

Questions 1–3 guide the prospective empirical programme. Question 4 structures the methodological contribution of this paper, which specifies an approach and an evaluation protocol rather than reporting completed validation.
## 2. Ideological contestation over AI
### 3.1 Critical AI Studies 
Critical AI Studies (Lindgren 2023) brings together research on the social and political constitution of AI, including its relationships with labour, discrimination, surveillance, political economy, and governance.

Lindgren’s introduction to the Handbook of Critical Studies of Artificial Intelligence emphasises that AI technologies are socially shaped and that their apparently technical objectives embody choices about power and social priorities (Lindgren, 2023, pp. 17–18). Critical inquiry consequently extends beyond evaluating technical performance to examining how particular definitions of progress, intelligence, and efficiency become authoritative.

An assemblage perspective helps establish the breadth of this object. DeLanda (2016, pp. 10–11) describes assemblages as emergent wholes whose components retain relative autonomy through relations of exteriority: components can participate in a whole without their identities being exhausted by it. Applied here as an analytical orientation, this perspective directs attention to the relationships among models, data, computational infrastructure, human labour, organisations, and users. AI is produced through these arrangements and cannot be adequately understood as an isolated algorithm.

Assemblage theory and Laclaudian discourse theory are not treated as interchangeable ontologies. The former helps specify the heterogeneous sociotechnical object under investigation; the latter provides the principal concepts for analysing its political articulation. This division of analytical labour keeps material conditions in view without requiring a comprehensive synthesis of the two theories. It also avoids reducing AI either to discourse alone or to a technology whose political meaning is already settled by its technical properties. This theoretical extension is provided by Nico

Building on Lindgren’s account of the reciprocal relationship between AI and ideology, the paper distinguishes three analytical dimensions. Ideologies shaping AI concern the priorities and assumptions informing its development and deployment. Ideologies reproduced through AI concern the social classifications and perspectives carried by AI systems and their outputs. Ideological contestation over AI concerns struggles to define what AI is, whom it should serve, and how it should be governed. The present study concentrates on the third dimension while recognising its connections to the first two.

Here, ideological formations are understood as provisional configurations of meanings, demands, identities, and political projects. Their ideological significance lies partly in how they legitimise particular social arrangements and make contingent choices appear necessary or self-evident. This does not require assuming that participants are insincere or that ideology can be reduced to factual error. A technologically plausible forecast can still perform ideological work by presenting one distribution of power as the natural consequence of innovation.

The study’s location within Critical AI Studies also requires reflexivity. Critical scholarship provides its analytical orientation, but critical interventions may themselves become objects of discourse analysis. The methodological task is to examine their articulations with the same evidentiary care applied to industry manifestos or existential-risk arguments, without assuming that these actors occupy equivalent positions of institutional power.

### 2.2 Sociotechnical imaginaries

Sociotechnical imaginaries connect visions of technological development to desirable forms of social life and social order (Jasanoff, 2015). Richter et al. (2023) show why this perspective is useful for AI: the term encompasses heterogeneous technologies, its public meaning remains negotiable, and substantial resources are committed to its anticipated consequences. Imagined futures matter because they can orient present investment, institutional priorities, and political action.

This concept complements discourse theory by focusing attention on the social orders projected through accounts of technological change. An imaginary of abundance, for example, raises questions about who owns productive resources, how benefits are distributed, and whose agency is expanded. A discourse organised around catastrophic risk raises questions about who may define acceptable risk and exercise authority over development.

The concepts should nevertheless remain distinct. A prediction or personal hope is not sufficient evidence of a collectively held, institutionally stabilised imaginary. Document-level analysis can identify candidate future visions, including diagnoses of the present, desirable outcomes, feared alternatives, and authorised agents of change. Their collective circulation and institutional expression require comparison across sources. Feared futures are examined in relation to the desirable orders they threaten, rather than automatically being equated with sociotechnical imaginaries in Jasanoff’s sense.

### 2.3 Competing ideological formations

The literature and the source texts suggest several useful starting points for examining AI contestation. Oldenburg and Papyshev (2025) examine accelerationist, existential-risk, and critical imaginaries. These are used as the basis for collection and analysis of ideological discourse.

Accelerationist and techno-optimist discourse connects technological development to desirable social transformation. Andreessen’s (2023) The Techno-Optimist Manifesto provides a prominent source for studying articulations among technology, markets, growth, and human flourishing.

Singularitarian visions, such as those advanced by Kurzweil (2005, 2024), likewise connect AI to radical future transformation. These traditions overlap in some respects, but techno-optimism, singularitarianism, and effective accelerationism should not be treated as synonyms. Nick Land is seen as a key influence of the current accelerationist movement.

Existential-risk discourse centres the possibility that increasingly capable AI could threaten human survival. Yudkowsky and Soares (2025) provide an explicit statement of this position. The relevant analytical questions concern how such arguments construct threats, responsibilities, and legitimate interventions. Concern about AI safety alone does not establish adherence to an existential-risk formation, and “doomer” is better analysed as a situated political label than adopted as an unqualified description of all safety-oriented positions.

Critical perspectives foreground the distribution of power and harm. DAIR’s research philosophy offers a source for examining alternative accounts of how AI research should be organised and whom it should benefit (Distributed AI Research Institute, 2022). It should be noted that Critical AI Studies is also included in this category.  (ADD AI CON)

Gebru and Torres’s (2024) TESCREAL critique examines connections among transhumanism, extropianism, singularitarianism, cosmism, rationalism, effective altruism, and longtermism. TESCREAL is used here as their critical interpretation of overlapping intellectual traditions, not as a homogeneous identity shared by everyone associated with those traditions.

This scheme is not complex enough to guide research. Accelerationism includes left-wing techno-optimists who complicate any simple opposition between technological enthusiasm and social critique. Srnicek and Williams (2015) and Bastani (2019) connect automation to post-work or postcapitalist futures. They see technological acceleration as a positive thing if it is under collective ownership.

Donna Haraway, N. Katherine Hayles and Rosi Braidotti (Braidotti, 2013; Haraway, 1991; Hayles, 1999, 2017, 2025) offer posthuman cyborg politics and present a socialist-feminist challenge to established human–machine boundaries. These sources help make visible the possibility of supporting technological transformation while contesting capitalist ownership and control. They also dissolve the boundaries between a human and a machine. The result is an assemblage of collective intelligence.

We use a four-quadrant model of AI ideology. The first dimension is attitude towards technological acceleration: This is the dimension from doomers to accelerationists and singularitarians who want to accelerate AI. The other dimension is the division between individualism and collectivism: left-wing accelerationism is traditional socialist collectivism, posthumanism dissolves the boundary between human and machine into an assemblage of collective intelligence.

So the four-quadrant model is AI Accelerationism, Left-Wing AI Accelerationism, AI X-Risk Doomerism and AI Critical. Initial data collection has shown it is difficult to find representatives of the left-wing accelerationist imaginary. So the model consists of:

- AI Accelerationism: This includes Ray Kurzweil’s and Ben Goertzel’s idealistic view of AI as a benefit to humanity. It includes the view AI is good for capitalist profits. A sub-group would be Nick Landian accelerationism which wants humanity to go extinct.

- AI X-Risk Doomerism: This group believes AI is an existential risk to humanity. So it should be stopped at all costs.

- Critical AI: This view includes Critical AI Studies. AI is not a magical technology but causes real-world problems. So it has to be regulated.

- Left-Wing AI Accelerationism: This view ranges from left-wing accelerationism to posthuman cyborg politics.

End Times Fascism (Klein & Taylor, 2026) and The Nerd Reich (Durán, 2026) are recent journalistic sources that show how AI has entered mainstream political discourse as a contested signifier. The imaginaries of AI are treated as part of the public imaginary. Therefore the academic dimension of Oldenburg and Papyshev (2025) is lost when the ideology enters parliamentary and grassroots arenas. The empty signifier “Artificial Intelligence” is treated as one part of a wider political ideology.

Collected data is divided into three arenas:

- Elite – this is the ideological elite of AI, including intellectuals shaping the discourse, CEOs of major AI corporations etc.

- Parliamentary – parliamentary politics of democracies, including sources like parliamentarians, political parties, government agencies, mainstream media, universities etc.

- Grassroots – anonymized discussions collected from social media, filtered by relevance for the research topic. Any discussion related to AI is relevant, AI protest groups are an interesting subgroup.

The research design includes mobilisation around employment, cultural production, surveillance, and data-centre development. Whether these concerns form a broader anti-AI political identity is an empirical question. Opposition to a particular application, infrastructure project, or ownership arrangement does not necessarily imply opposition to AI in general. The analysis should identify when heterogeneous grievances become linked and when they remain distinct.

These perspectives are sensitising concepts rather than a closed typology. Actors may combine them, change position, distinguish between technologies, or decline to organise their politics around AI. Initial analysis therefore prioritises claims and relations over formation labels. Broader classifications follow comparison of the articulations present in the material.
## 4. The Anarcho-Computational / Discourse-Theoretical (AC/DT) approach
### 4.1 Articulation and the political production of meaning
Laclau and Mouffe (2001) understand articulation as a practice that establishes relations among elements and modifies their identities through those relations. A discourse is the structured totality produced through articulatory practice. Discourse in this sense is not limited to spoken or written language: it includes the meaningful organisation of social practices. Textual analysis can investigate aspects of that organisation, but cannot by itself exhaust the material and institutional processes through which it operates.

For example, connecting AI to national competitiveness makes different political demands available than connecting it to labour exploitation. The analytical object is the relationship through which AI acquires a situated meaning. The co-occurrence of “AI” and “employment” is not sufficient: the text may promise job creation, anticipate displacement, dismiss such concerns, or quote someone else’s position. Coding must therefore identify the relation, its direction, and its attributed speaker.

The distinction among nodal points, floating signifiers, and empty signifiers is central to this analysis. A nodal point partially fixes meaning within a discourse by organising relations among other signifiers. Its importance is relational rather than simply numerical. A floating signifier is subject to competing attempts at fixation across political projects. An empty signifier emerges when a particular signifier comes to represent a wider equivalential chain and an absent fullness that no particular demand can adequately embody (Laclau, 1996, 2005).

These concepts describe different functions, not mutually exclusive kinds of word. AI could organise one discourse as a nodal point while also being contested between projects. Its tendential emptiness would require further evidence that it represents a broader project or community beyond its particular technological reference. Mere breadth, vagueness, or multiple meanings establishes none of these functions by itself.

Equivalence links heterogeneous demands through a shared relationship to an obstacle or opposing order without eliminating their differences. Difference preserves or differentiates particular demands and positions; it may also describe their separate accommodation within an institutional order. It is not the name for the opposing side of a political frontier. Antagonism concerns a constitutive limit through which an identity is organised against what is represented as preventing its fulfilment (Laclau & Mouffe, 2001; Laclau, 2005). Policy disagreement, criticism, and negative sentiment are therefore insufficient on their own to demonstrate an antagonistic frontier.

Collective subjects are likewise investigated as effects of articulation. “Workers,” “humanity,” or “innovators” may name a constituency, but their political significance depends on how the text constructs membership, common demands, and representation. Affective investment concerns the attachment through which a signifier, demand, or collective identity acquires political force. Sentiment analysis may assist with identifying evaluative language, but cannot establish this attachment. Fear, pride, anger, hope, or ambivalence must be interpreted in relation to their objects and the surrounding articulation.

Palonen’s (2025) Formula of Populism provides a compact representation of collective identification, frontier construction, and affective investment. The notation is retained here as:

$
\text{Populism} = \text{Us}^{\text{Affects}{1}} + \text{Frontier}^{\text{Affects}{2}}.
$

The formula is an interpretive device, not a numerical model. “Us” concerns the collective subject being constituted; “Frontier” concerns the boundary through which that subject is defined. The workflow examines these relations when they are evidenced, while allowing for absent, ambiguous, or non-populist configurations. Finding an in-group and an opponent initiates a theoretical assessment; it does not mechanically establish that every conflict is populist. Affects are not assigned fixed positive and negative polarities in advance.

Finally, hegemony concerns the contingent establishment of a particular articulation as a wider organising principle. Frequency, prominence, and repetition can guide inquiry but do not establish hegemony. Claims about hegemonic influence require evidence of uptake, stabilisation, exclusion of alternatives, or institutional consequences. They also require attention to whose speech has access to decision-making power.
### 4.2 LLM structuralism as a methodological bridge
The Anarcho-Computational/Discourse-Theoretical (AC/DT) platform was developed for the study of the 2024 European Parliament elections by Palonen et al. (2026). The software implementation is called LaclauGPT and is available as open source software on GitHub (Toivio, 2026). It consists of data collection, data analysis and data visualization modules. 

AC/DT combines the discourse theory of Laclau and Mouffe (1985) with methodological experimentation and computational social science (Koljonen et al., 2025). Its orientation draws on Feyerabend’s (1975) defence of methodological plurality and approaches to computational interpretation developed in Text as Data (Grimmer et al., 2022) and Data Theory (Lindgren, 2020). LaclauGPT extends this programme through the use of LLMs for multimodal preparation and theory-guided textual analysis.  Leif Weatherby’s Language Machines (2025) presents LLMs as validation and implementation of Ferdinand de Saussure’s (1916/2011)) structuralist theory of language. The meaning of a sign is determined by the relationships within a network of signifiers. Kozlowski (2026) proposes LLMs operationalize Saussure’s concept of langue. Gastaldi (2021) connects word embeddings used by LLMs to structuralist linguistics. Mickus (2024) provides experimental evidence for structuralism.  Gunkel (2026) argues LLMs they actualize Derrida’s poststructuralist concept of différance. Vromen (2024) combines structuralism and poststructuralism to conceptualize LLMs as semiotic machines.

AC/DT combines the discourse theory of Laclau and Mouffe (1985) with methodological experimentation and computational social science (Koljonen et al., 2025). Its orientation draws on Feyerabend’s (1975) defence of methodological plurality and approaches to computational interpretation developed in Text as Data (Grimmer et al., 2022) and Data Theory (Lindgren, 2020). LaclauGPT extends this programme through the use of LLMs for multimodal preparation and theory-guided textual analysis.  Leif Weatherby’s Language Machines (2025) presents LLMs as validation and implementation of Ferdinand de Saussure’s (1916/2011) structuralist theory of language. The meaning of a sign is determined by the relationships within a network of signifiers. **Gastaldi (2021) connects word embeddings used by LLMs to structuralist linguistics. Kozlowski (2026) argues that LLMs operationalize Saussure’s concept of langue.**  **Gunkel (2026) renames LLMs différance engines and argues they actualize Derrida’s poststructuralist concept. Vromen (2024) combines structuralism and poststructuralism to conceptualize LLMs as semiotic machines.**

Platonic Representation Hypothesis (Huh et al., 2024) shows LLMs are learning the same cultural patterns across modalities which can be interpreted as support for structuralism instead of Platonism. Elena Esposito’s Articial Communication (2022) uses Niklas Luhmann’s theory of Social Systems (Luhmann 1995) to show how LLMs do not have to be intelligent to participate in communication as communication consists only of information encoded in language and does not require biological embodiment or consciousness.

These theories support the argument that LLMs are reliable models of human languages and can be used to analyze discourse. They also support the use of discourse theory which is based on poststructuralism’s relational theory of meaning.  Glynos and Howarth (2007) show how discourse theory relational theory of meaning with postmarxist theory to explain hegemony, ideology and antagonism.

LLMs are used to identify candidate relations because they process expressions in context and can propose connections among claims, identities, and evaluative language. This is a methodological affinity, not a claim that language modelling validates discourse theory. Statistical regularities in language do not, by themselves, establish political antagonism, affective attachment, or hegemony.

The proposed division of labour is consequently interpretive and iterative. Models help locate passages, suggest relations, and support comparison; researchers evaluate those proposals against the source, its context, and alternative readings. Descriptive extraction is not a theory-free foundation beneath interpretation. Selecting a passage, identifying a speaker, or naming a demand already involves judgement. The workflow distinguishes outputs by their evidentiary requirements rather than imagining a clean separation between objective machine measurement and subjective human interpretation.

Nelimarkka’s (2026) MarxistLLM provides a related example of making a theoretical orientation explicit through fine-tuning. LaclauGPT instead uses prompting and contextual material to specify its analytical protocol. This choice makes the protocol easier to inspect and revise without retraining the model. It does not make the analysis neutral or necessarily superior to fine-tuning. Both approaches require evaluation of how the theoretical orientation shapes what the model recognises and overlooks.
### 4.3 Multimodal social semiotics and assemblage theory
Jørgensen and Phillips (2002) advise researchers to combine discourse theory with methodologies developed for other branches of theory. Gunther Kress and Theo van Leeuwen (Kress, 2010; Kress & van Leeuwen, 2001, 2006; van Leeuwen, 2005) provide the methodology of multimodal social semiotics which is used for analysis of videos and images. Multimodal Social Semiotics is connected to Discourse Theory using Moreno Barreneche (2023) as a source.

Andersen (2003) suggests the use of several analytical strategies with discourse theory.  Simon Lindgren (2023) uses the assemblage theory of Manuel DeLanda (2006/2019) to analyze the assemblage of AI.  Nico Carpentier’s (2017) Discursive-Material Knot enriches discourse theory by combining it with assemblage theory. Experimental analytical strategies will not be described in this paper. 
## 5. LaclauGPT: AC/DT Discourse Machine
### 5.1 Data collection and digital ethnography
AC/DT uses a social data science framework called LaclauGPT in honor of Ernesto Laclau (1935-2014). This framework is published on Github (Toivio 2026) and consists of independent Data Collection, Data Analysis and Data Visualization modules. LaclauGPT adds multimodal LLMs to the original toolkit which focused on processing text data collected from X. This paper discusses the data collection and data analysis modules in general terms. 

AC/DT uses two methods for data collection: digital ethnography (Pink et al., 2016) and automatic data collection. LaclauGPT collects data from post-API sources including X, TikTok and Instagram using a web scraper. Collection-friendly sources include Finnish parliamentary API offering access to parliamentary sources and RSS feeds of AI influencer blogs and other sources. The collected data is divided into three arenas: Ideological elite of AI, grassroots polarization around AI, parliamentary and electoral politics.

The AI elite includes leading entrepreneurs, influential researchers and intellectual leaders of ideological movements. This collection includes various sources such as X, blog feeds, podcast interviews and ideological manifestos.  The inclusion of actors in the elite arena data collection is based on status in the AI industry, research community or ideological movements. This collection is unfortunately too centered on the western AI core in the USA as the eastern AI core in China is more difficult to collect and interpret.

The parliamentary arena includes X, TikTok and Instagram feeds of politicians, parties and election candidates. It also includes parliamentary speeches, political programs, proposed legislation and similar texts. Inclusion to this arena is determined by recognizable status as participant in parliamentary politics: beyond parties and politicians it includes both government sources, as well as mainstream media coverage and publications of independent scientific organizations and NGOs. This arena is filtered for AI-related topics.

The grassroots arena focuses on collecting protest movements against or for AI. It also collects public opinion related to AI in general. This data is anonymized unless the actor has a clear role in parliamentary politics or ideological elite. This data is filtered as it would basically include all AI-related discourse of citizens. 
### 5.2 Data Analysis with multimodal LLMs
LaclauGPT analyzes the collected data using multimodal LLMs. It uses Ollama **(Ollama, n.d.)** and VLLM **(vLLM** **Project, n.d.)** to run local open source models on CSC Roihu **(CSC – IT Center for Science, n.d.)**. It can also run on a laptop using commercial APIs if the data privacy rules of the research project permit it. This is a generic description of the core steps of the data analysis pipeline and does not cover advanced analysis methods and technical details. 

The collected data is processed in the following steps. This uses a political election campaign video from a source like TikTok or Instagram Reels as an example. 

1. Preprocessing

2. Video processing

3. Frame processing

4. Multimodal social semiotics

5. Discourse theory

6. Postprocessing

The preprocessing step receives a video file, metadata and text content related to the social media. It also receives the information from our codebooks: why is this data collected in the first place? The first step generates a transcripts of the video file using Whisper speech-to-text model (Radford et al., 2023). OpenCV computer vision tool (Bradski, 2000) is used to recognize scenes and keyframes are extracted from the video. Preprocessing prepares the video for analysis using multimodal LLMs. 

The following steps of the pipeline use prompt engineering (Berryman & Ziegler, 2025) to provide LLMs with detailed instructions. The system prompts are based on multimodal social semiotics by Kress and van Leeuven (Kress, 2010; Kress & van Leeuwen, 2001, 2006; van Leeuwen, 2005).

The next steps use a multimodal LLM model to process the entire video file: System prompt instructs it to provide a description of the video split into a sequence of scenes with start and end keyframes. LLM is asked to describe the visual content, audio content, events and actions, and semiotic content of the video. 

The third step uses a multimodal LLM to analyze 1-6 keyframes extracted from the video. This step can be instructed to provide a more detailed analysis of the keyframe.

The fourth step creates the multimodal analysis using social semiotics. It processes all the received metadata and text content, video transcript, results of keyframe and video analysis, and all additional data. 

The fifth step creates the discourse theory analysis using theories described previously. This step also has tools for context augmentation. These provide additional context by querying the knowledge base of LaclauGPT or other sources. 

The sixth step uses structured output to converts the output of the previous steps to machine-readable format. Entity normalization is used to merge entities of the output to pre-existing entities in the knowledge base. The output is also converted to the knowledge graph ontology and save in a graph database.

LLM analysis is augmented using various natural language processing methods (Grimmer et al., 2022) such as Spacy named entity recognition (Honnibal et al., 2020) and manifestoBERTa topic recognition (Burst et al., 2026). 

The third component of LaclauGPT is the Data Visualization module which provides researchers with visualizations and editing interface of collected data. This is the actual human validation and analysis stage. The results of machine readings are to be treated only as preliminary analysis results.
## 6. Conclusion
AI is a site of ideological contestation because its social meaning, purposes, and governance remain objects of political struggle. Laclaudian discourse theory provides concepts for examining how actors connect it to demands, identities, antagonisms, and claims to represent a wider social good. Sociotechnical imaginaries complement this analysis by identifying them in political discourse.

LaclauGPT is an interpretive computational research tool for collecting, processing and visualizing large multimodal datasets. AC/DT requires a human-in-the-loop workflow, human validation of the machine readings and final human analysis. This is not a tool for automated research.

Data collection and analysis is already running as this project is used as a test case in development of LaclauGPT. The next papers will cover additional analysis steps and  preliminary results of research. 

## References

Andersen, N. Å. (2003). *Discursive analytical strategies: Understanding Foucault, Koselleck, Laclau, Luhmann*. Policy Press.

Andreessen, M. (2023, October 16). The techno-optimist manifesto. Andreessen Horowitz. [https://a16z.com/the-techno-optimist-manifesto/](https://a16z.com/the-techno-optimist-manifesto/)

Bastani, A. (2019). *Fully automated luxury communism*. Verso.

Bennett, J. (2010). *Vibrant matter: A political ecology of things*. Duke University Press.

Berryman, J., & Ziegler, A. (2025). *Prompt engineering for LLMs: The art and science of building large language model–based applications*. O’Reilly Media.

Bradski, G. (2000). The OpenCV library. *Dr. Dobb’s Journal of Software Tools*.

Braidotti, R. (2013). *The posthuman*. Polity Press.

Burst, T., Lehmann, P., Franzmann, S., Al-Gaddooa, D., Riethmüller, F., Samstag, S., Weßels, B., & Zehnter, L. (2026). *manifestoberta* (Version 56topics.context.2026.1.1) [Machine learning model]. WZB Berlin Social Science Center & Göttingen Institute for Democracy Research. [https://doi.org/10.25522/manifesto.manifestoberta.56topics.context.2026.1.1](https://doi.org/10.25522/manifesto.manifestoberta.56topics.context.2026.1.1?utm_source=chatgpt.com)

Carpentier, N. (2019). Enriching discourse theory: The discursive-material knot as a non-hierarchical ontology. *Global Discourse, 9*(2), 369–384. [https://doi.org/10.1332/204378919X15526540593633](https://doi.org/10.1332/204378919X15526540593633)

Carpentier, N. (2021). Doing justice to the agential material: A reflection on a non-hierarchical repositioning of the discursive and the material. *Journal of Language and Politics, 20*(1), 112–128. [https://doi.org/10.1075/jlp.20045.car](https://doi.org/10.1075/jlp.20045.car)

Carpentier, N. (2017). *The discursive-material knot: Cyprus in conflict and community media participation*. Peter Lang. [https://doi.org/10.3726/978-1-4331-3754-9](https://doi.org/10.3726/978-1-4331-3754-9)

Carrilho, K., Fontolan, M., Hernández, E., Silva, G., Horsmanheimo, L., Linnamäki, K., Political Science, & Helsinki Hub on Emotions, P. and P. (2024). Polarisation and Disinformation in Brazil's COVID19 Vaccination Onset on X (former Twitter).

**CSC – IT Center for Science. (n.d.).** *Getting* *started* *with* *Roihu*. Retrieved December 15, 2026, from [https://docs.csc.fi/support/tutorials/roihu/](https://docs.csc.fi/support/tutorials/roihu/?utm_source=chatgpt.com)

DeLanda, M. (2016). *Assemblage theory*. Edinburgh University Press.

DeLanda, M. (2019). *A new philosophy of society: Assemblage theory and social complexity*. Bloomsbury Academic. (Original work published 2006)

Distributed AI Research Institute. (2022). DAIR research philosophy, version 1.0. [https://dair-institute.org/research-philosophy/](https://dair-institute.org/research-philosophy/)

Durán, G. (2026). *The nerd reich: Silicon Valley fascism and the war on democracy*. Avid Reader Press.

Ejsing, M., & Tønder, L. (2022). Enriching discourse theory: The discursive-material knot as a non-hierarchical ontology: A reply to Nico Carpentier. In S. Sim (Ed.), *Reflections on post-Marxism: Laclau & Mouffe's project of radical democracy in the 21st century* (pp. 123–127). Policy Press. [https://doi.org/10.1332/policypress/9781529221831.003.0011](https://doi.org/10.1332/policypress/9781529221831.003.0011)

Esposito, E. (2022). *Artificial Communication: How Algorithms Produce Social Intelligence*. Cambridge, MA: MIT Press.

Feyerabend, P. (1975). *Against method: Outline of an anarchistic theory of knowledge*. New Left Books.

Gastaldi, J. L. (2021). Why can computers understand natural language? The structuralist image of language behind word embeddings. *Philosophy & Technology, 34*(1), 149–214. [https://doi.org/10.1007/s13347-020-00393-9](https://doi.org/10.1007/s13347-020-00393-9)

Gebru, T., & Torres, É. P. (2024). The TESCREAL bundle: Eugenics and the promise of utopia through artificial general intelligence. *First Monday, 29*(4). [https://doi.org/10.5210/fm.v29i4.13636](https://doi.org/10.5210/fm.v29i4.13636)

Grimmer, J., Roberts, M. E., & Stewart, B. M. (2022). *Text as data: A new framework for machine learning and the social sciences*. Princeton University Press.

Glynos, J., & Howarth, D. (2007). *Logics of critical explanation in social and political theory*. Routledge.

Hayles, N. K. (1999). *How we became posthuman: Virtual bodies in cybernetics, literature, and informatics*. University of Chicago Press. How We Became Posthuman.pdf

Hayles, N. K. (2017). *Unthought: The power of the cognitive nonconscious*. University of Chicago Press. [https://doi.org/10.7208/chicago/9780226447919.001.0001](https://doi.org/10.7208/chicago/9780226447919.001.0001) Unthought.pdf

Hayles, N. K. (2025). *Bacteria to AI: Human futures with our nonhuman symbionts*. University of Chicago Press. [https://doi.org/10.7208/chicago/9780226837468.001.0001](https://doi.org/10.7208/chicago/9780226837468.001.0001)

Huh, Minyoung, Cheung, Brian, Wang, Tongzhou & Isola, Phillip (2024). Position: The Platonic Representation Hypothesis. *Proceedings of the 41st International Conference on Machine Learning*, 20617–20642.

Jasanoff, S. (2015). Future imperfect: Science, technology, and the imaginations of modernity. In S. Jasanoff & S.-H. Kim (Eds.), *Dreamscapes of modernity: Sociotechnical imaginaries and the fabrication of power* (pp. 1–33). University of Chicago Press. [https://doi.org/10.7208/chicago/9780226276663.001.0001](https://doi.org/10.7208/chicago/9780226276663.001.0001)

Jørgensen, M. W., & Phillips, L. J. (2002). *Discourse analysis as theory and method*. SAGE Publications.

Koljonen, J., Carrilho, K., & Palonen, E. (2025). The struggle over masks on Twitter: An AC/DT approach to Finnish pandemic governance. In E. Kerr, E. Bužinkić, & J. Foley (Eds.), *The organisation of irresponsibility? Reassessing COVID-19 in Europe* (pp. 132–163). Brill. [https://doi.org/10.1163/9789004747784_007](https://doi.org/10.1163/9789004747784_007)

Kozlowski, A. C. (2026). Computational structuralism: Toward a formal theory of meaning in the age of digital intelligence. *Theory and Society*. [https://doi.org/10.1007/s11186-025-09585-z](https://doi.org/10.1007/s11186-025-09585-z)

Klein, N., & Taylor, A. (2026). *End times fascism and the fight for the living world*. Farrar, Straus and Giroux.

Kress, G. (2010). *Multimodality: A social semiotic approach to contemporary communication*. Routledge. Multimodality(2).pdf

Kress, G., & van Leeuwen, T. (2001). *Multimodal discourse: The modes and media of contemporary communication*. Arnold. Multimodal Discourse The Modes.pdf

Kress, G., & van Leeuwen, T. (2006). *Reading images: The grammar of visual design (2nd ed.)*. Routledge.

van Leeuwen, T. (2005). *Introducing social semiotics*. Routledge.

Kurzweil, R. (2005). *The singularity is near: When humans transcend biology*. Viking.

Kurzweil, R. (2024). *The singularity is nearer: When we merge with AI*. Viking.

Laclau, E. (1996). *Emancipation(s)*. Verso.

Laclau, E. (2005). *On populist reason*. Verso.

Laclau, E., & Mouffe, C. (2001). *Hegemony and socialist strategy: Towards a radical democratic politics (2nd ed.)*. Verso.

Lindgren, S. (2024). *Critical theory of AI*. Polity Press.

Lindgren, S. (2020). *Data theory: Interpretive sociology and computational methods*. Polity.

Lindgren, S. (2023). Introducing critical studies of artificial intelligence. In S. Lindgren (Ed.), *Handbook of critical studies of artificial intelligence* (pp. 1–19). Edward Elgar Publishing. [https://doi.org/10.4337/9781803928562](https://doi.org/10.4337/9781803928562)

Luhmann, N., Baecker, D., Bednarz, J., & Knodt, E. M. (1995). *Social* *systems* */ Niklas* *Luhmann* *;* *translated* *by* *John* *Bednarz, Jr.,* *with* *Dirk* *Baecker* *;* *foreword* *by* *Eva M.* *Knodt.* Stanford University Press.

Moreno Barreneche, S. (2023). *The social semiotics of populism*. Bloomsbury Academic.

Honnibal, M., Montani, I., Van Landeghem, S., & Boyd, A. (2020). *spaCy: Industrial-strength natural language processing in Python* [Computer software]. [https://doi.org/10.5281/zenodo.1212303](https://doi.org/10.5281/zenodo.1212303?utm_source=chatgpt.com)

Nelimarkka, M. (2026). MarxistLLM: Fine-tuning a language model with a Marxist worldview. *Big Data & Society, 13*(2). [https://doi.org/10.1177/20539517261447831](https://doi.org/10.1177/20539517261447831)

Oldenburg, N., & Papyshev, G. (2025). The stories we govern by: AI, risk, and the power of imaginaries. *Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society, 8*(2), 1939–1950. [https://doi.org/10.1609/aies.v8i2.36686](https://doi.org/10.1609/aies.v8i2.36686)

**Ollama. (n.d.).** *Ollama* [Computer software]. [https://ollama.com/](https://ollama.com/?utm_source=chatgpt.com)

Palonen, E. (2025). *The birth and death of liberal democracy in Hungary: The populist logic of polarisation as hegemony*. Helsinki University Press. [https://doi.org/10.33134/pro-et-contra-4](https://doi.org/10.33134/pro-et-contra-4)

Palonen, E., Alekseev, A., Toivio, T., Koljonen, J., Carrilho, K., & Agarwal, V. (2026). Studying the 2024 European elections through short videos: An AC/DT approach. *Anali Hrvatskog politološkog društva, 23*(1), 167–198. [https://doi.org/10.20901/an.23.06](https://doi.org/10.20901/an.23.06)

Pink, S., Horst, H., Postill, J., Hjorth, L., Lewis, T., & Tacchi, J. (2016). *Digital ethnography: Principles and practice*. SAGE Publications.

Radford, A., Kim, J. W., Xu, T., Brockman, G., McLeavey, C., & Sutskever, I. (2023). Robust speech recognition via large-scale weak supervision. *Proceedings of the 40th International Conference on Machine Learning, 202*, 28492–28518. [https://proceedings.mlr.press/v202/radford23a.html](https://proceedings.mlr.press/v202/radford23a.html?utm_source=chatgpt.com)

Richter, V., Katzenbach, C., & Schäfer, M. S. (2023). Imaginaries of artificial intelligence. In S. Lindgren (Ed.), *Handbook of critical studies of artificial intelligence* (pp. 209–223). Edward Elgar Publishing. [https://doi.org/10.4337/9781803928562.00024](https://doi.org/10.4337/9781803928562.00024)

Srnicek, N., & Williams, A. (2015). *Inventing the future: Postcapitalism and a world without work*. Verso.

Timothee Mickus. 2024. [Language Models and the Paradigmatic Axis](https://aclanthology.org/2024.scil-1.7/). In *Proceedings of the Society for Computation in Linguistics 2024*, pages 63–74, Irvine, CA. Association for Computational Linguistics.

Toivio, T. (2026). *LaclauGPT: A Computational Discourse Analysis Framework (Version 0.1.0)* [Computer software]. [https://doi.org/10.5281/zenodo.24714838](https://doi.org/10.5281/zenodo.24714838)

van Leeuwen, T. (2005). *Introducing social semiotics*. Routledge.

**vLLM Project. (n.d.).** *vLLM* [Computer software]. [https://vllm.ai/](https://vllm.ai/?utm_source=chatgpt.com)

**Vromen, E. (2024).** *Language models as semiotic machines: Reconceptualizing AI language systems through structuralist and post-structuralist theories of language*. arXiv. [https://doi.org/10.48550/arXiv.2410.13065](https://doi.org/10.48550/arXiv.2410.13065)

Wachinger, J., Bärnighausen, K., Schäfer, L. N., Scott, K., & McMahon, S. A. (2025). Prompts, pearls, imperfections: Comparing ChatGPT and a human researcher in qualitative data analysis. *Qualitative Health Research, 35*(9), 951–966. [https://doi.org/10.1177/10497323241244669](https://doi.org/10.1177/10497323241244669)

Weatherby, L. (2025). *Language machines: Cultural AI and the end of remainder humanism*. University of Minnesota Press.

Yudkowsky, E., & Soares, N. (2025). *If anyone builds it, everyone dies: Why superhuman AI would kill us all*. Little, Brown and Company.
