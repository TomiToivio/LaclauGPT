LaclauGPT: AC/DT Discourse Machine 

Author: Tomi Toivio (tomi.toivio@helsinki.fi). This manuscript is human-written. Agents may proof-read, translate, format reference lists and add comments proposing improvements; they may not change the content. See human-in-the-loop and human-only editing. 

Introduction 

This paper covers the AC/DT theory and method as it is used in the LaclauGPT data processing pipeline. The goal is to cover both social science theory and social data science method without going too deep into technical detail or theoretical subleties.  

In terms of research data lifecycle this paper concentrates only on the processing phase. The planning stage of the research project is covered in LaclauGPT: Ideological Contestation Over AI. 

Plan 

Collect 

Process 

Analyse 

Preserve 

Share 

Recycle 

It is important to notice that LaclauGPT is used for the processing phase: the analysis phase is where human researchers validate the results of the machine reading and conduct the actual human analysis. The results of this machine reading of the dataset should not be treated as final results: humans have to validate the results and provide the final analysis.  

Four theories of Artificial Intelligence 

AI is used as a tool in a project which researches the ideology of AI. So we consider four proposals to connect AI with theories of society.  

AI as an empty signifier 

AI as an assemblage 

AI as a language machine 

AI as artificial communication  

These theories are described briefly below. 

AI as an empty signifier 

Simon Lindgren (2024) shows how AI can be called an empty signifier. This is core AC/DT theory. 

AI as an assemblage 

Simon Lindgren (2024) also shows how AI can be seen as an assemblage. Andersen (2003) suggests the use of several analytical strategies with discourse theory. Manuel DeLanda’s (2006/2019) assemblage theory can be connected to discourse theory using Nico Carpentier’s (2017) Discursive-Material Knot. The result is an assemblage with two dimensions: Discursive – Material dimension and Agency – Structure dimension. Methodologies like Discourse Network Analysis, Controversy Mapping and Social Network Analysis are converted to this  ontology to provide analytical strategies. These analytical strategies are experimental and outside the scope of this paper. 

AI as a language machine 

Leif Weatherby's Language Machines (2025) presents a theory of LLMs as validation of Ferdinand de Saussure's (1916/1959) structuralist linguistics. The view of LLMs as Saussurean structuralist machines is supported by Kozlowski (2026), Gastaldi (2021) and Arif (2026). This is encouraging the use of discourse theory, as it in the continuum of the structuralism of Saussure, Althusser, Lacan and Foucault. Heiskala's (2022) neostructuralist sociology also aligns with this view. (Neo)structuralism provides a second analytical strategy and Andersen (2003) suggests the use of Foucault's structuralist theories with discourse theory. 

In Saussurean structuralism the meaning of a signifier is determined by the relation the other signifiers. There is no universal grammar determining the meaning of signifiers. Language is a system or network of external relations. 

This relationalism can be extended to society. 

AI as artificial communication 

Elena Esposito's Artificial Communication (2022) is a theory of AI as communication in the social systems framework of Niklas Luhmann. In Luhmann's cybernetic theory the social systems consist of communication and only communication. So the AI can be seen as participating in communication even if it is not embodied or conscious. As Luhmann's theory social systems consist of communication and is separate from biological embodiment (living systems) and consciousness (psychic systems). Andersen (2003) provides examples for the use of Luhmannian Systems Theory with Discourse Theory. 

Multimodality 

LaclauGPT is designed to process multimodal data such as political videos collected from TikTok. The first task of the data processing pipeline is to convert multimodal content to text for further processing.  

Jørgensen and Phillips (2002) advice researchers to combine Discourse Theory (DT) with Critical Discourse Analysis (CDA) since CDA has more developed methodologies. Günther Kress and Theo van Leeuwen (Kress, 2010; Kress & van Leeuwen, 2001, 2006; van Leeuwen, 2005) provide the multimodal methodology for analysis of videos and images. The multimodal methodologies include Social Semiotics and CDA. Multimodal Social Semiotics are connected to Discourse Theory using Moreno Barreneche (2023) as a source. So the second task of the multimodal phase is to provide a reading using social semiotics and CDA. 

If we consider a TikTok video, what we get from the data collection phase is a video file and metadata. The metadata consists of text description of the video as well as useful fields like author's name, hashtags and publication date. Author's name will be anonymized if the person doesn't have a public role in politics. 

The pipeline processes multimodal content like TikTok video in steps: 

Preprosessing  

Process video  

Process keyframe(s)  

Process combined data 

Postprocessing 

Next we will cover each step of the multimodal stage. 

Multimodal Step 1: Preprocessing 

... 

Multimodal Step 2: Process video 

The system prompt requests the multimodal LLM to provide a detailed description of multimodal content rather than any kind of an analysis. The video is to be divided into segments with beginning and end timestamps. It is asked to pay attention to certain key categories: 

Affect 

Actor 

Action   

Multimodal Step 3: Process keyframe(s) 

... 

Multimodal Step 4: Process combined data 

... 

Multimodal Step 5: Postprocessing 

... 

Discourse Theory 

Description of the actual analysis phase. 

Analytical Strategies 

This describes the additional analytical strategies used with discourse theory. 

Terminology 

It is important to define an unified terminology. This has to be readable and understandable to both humans and machines. 

Ontology 

Ontology is defined using RDF. 

Action 

Actor 

Affect 

Signifier 

 

Sources 

Andersen, N. Å. (2003). Discursive analytical strategies: Understanding Foucault, Koselleck, Laclau, Luhmann. Policy Press. 

Arif, Y. (2026). What language do machines speak? LLMs and the simulated social. AI & Society, 41, 9363–9377. https://doi.org/10.1007/s00146-026-03104-8 

Carpentier, N. (2017). The discursive-material knot: Cyprus in conflict and community media participation. Peter Lang. https://doi.org/10.3726/978-1-4331-3754-9 

DeLanda, M. (2016). Assemblage theory. Edinburgh University Press. 

DeLanda, M. (2019). A new philosophy of society: Assemblage theory and social complexity. Bloomsbury Academic. (Original work published 2006) 

Esposito, E. (2022). Artificial communication: How algorithms produce social intelligence. MIT Press. 

Gastaldi, J. L. (2021). Why can computers understand natural language? The structuralist image of language behind word embeddings. Philosophy & Technology, 34. https://doi.org/10.1007/s13347-020-00393-9 

Gunkel, D. J. (2026). The différance engine: Large language models and poststructuralism. AI & Society, 41, 1991–2001. https://doi.org/10.1007/s00146-025-02640-z 

Heiskala, R. (2021). Semiotic sociology. Palgrave Macmillan. https://doi.org/10.1007/978-3-030-79367-8 

Jørgensen, M. W., & Phillips, L. J. (2002). Discourse analysis as theory and method. SAGE Publications. 

Kozlowski, A. C. (2026). Computational structuralism: Toward a formal theory of meaning in the age of digital intelligence. Theory and Society, 55, Article 35. https://doi.org/10.1007/s11186-026-09685-z 

Kress, G. (2010). Multimodality: A social semiotic approach to contemporary communication. Routledge. Multimodality(2).pdf 

Kress, G., & van Leeuwen, T. (2001). Multimodal discourse: The modes and media of contemporary communication. Arnold. Multimodal Discourse The Modes.pdf 

Kress, G., & van Leeuwen, T. (2006). Reading images: The grammar of visual design (2nd ed.). Routledge. 

Laclau, E. (2005). On populist reason. Verso. 

Laclau, E., & Mouffe, C. (2001). Hegemony and socialist strategy: Towards a radical democratic politics (2nd ed.). Verso. 
 
Lindgren, S. (2024). Critical theory of AI. Polity Press. 

Lindgren, S. (2020). Data theory: Interpretive sociology and computational methods. Polity. 

Lindgren, S. (2023). Introducing critical studies of artificial intelligence. In S. Lindgren (Ed.), Handbook of critical studies of artificial intelligence (pp. 1–19). Edward Elgar Publishing. https://doi.org/10.4337/9781803928562 

Moreno Barreneche, S. (2023). The social semiotics of populism. Bloomsbury Academic. 

Palonen, E. (2025). The birth and death of liberal democracy in Hungary: The populist logic of polarisation as hegemony. Helsinki University Press. https://doi.org/10.33134/pro-et-contra-4 

Palonen, E., Alekseev, A., Toivio, T., Koljonen, J., Carrilho, K., & Agarwal, V. (2026). Studying the 2024 European elections through short videos: An AC/DT approach. Anali Hrvatskog politološkog društva, 23(1), 167–198. https://doi.org/10.20901/an.23.06 

Saussure, F. de. (1959). Course in general linguistics (C. Bally & A. Sechehaye, Eds.; W. Baskin, Trans.). Philosophical Library. (Original work published 1916) 

Toivio, T. (2026). LaclauGPT: A Computational Discourse Analysis Framework (Version 0.1.0) [Computer software]. https://doi.org/10.5281/zenodo.24714838 

Weatherby, L. (2025). Language machines: Cultural AI and the end of remainder humanism. University of Minnesota Press. 

van Leeuwen, T. (2005). Introducing social semiotics. Routledge. 
