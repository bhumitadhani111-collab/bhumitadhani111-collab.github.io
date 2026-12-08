import { TimelineItem, Project, ProfileType } from '../types';
import blueImage from '../images/blue.png';
import greyImage from '../images/grey.png';
import redImage from '../images/red.png';
import yellowImage from '../images/yellow.png';

// Everything on the site is drawn from Bhumi's resume. Edit here, not in the pages.

export const RESUME_URL = '/assets/files/bhumi-tadhani-resume.pdf';
export const LINKEDIN_URL = 'https://www.linkedin.com/in/bhumi-tadhani-0135823aa/';
export const EMAIL = 'bhumiat32@gmail.com';
export const GITHUB_URL = 'https://github.com/bhumitadhani111-collab';

// Skills
export const skillsData = [
    // Product Management
    { name: "Product Strategy", category: "Product Management", description: "Strategy, roadmapping and product discovery", icon: "FaRoute" },
    { name: "Customer Research", category: "Product Management", description: "Discovery interviews turned into PRDs and user stories", icon: "FaUsers" },
    { name: "Agile / Scrum", category: "Product Management", description: "Backlogs, sprint priorities, launch and release", icon: "FaProjectDiagram" },
    { name: "Stakeholder Leadership", category: "Product Management", description: "Cross-functional alignment across eng, data, legal", icon: "FaHandshake" },

    // Generative AI & Evaluation
    { name: "Agentic AI", category: "Generative AI & Evaluation", description: "Tool calling, human-in-the-loop approval", icon: "FaRobot" },
    { name: "RAG", category: "Generative AI & Evaluation", description: "Embeddings, vector search, grounding and citations", icon: "FaSearch" },
    { name: "LLM Evaluation", category: "Generative AI & Evaluation", description: "Groundedness benchmarks, quality vs latency vs cost", icon: "FaClipboardCheck" },
    { name: "Prompt Engineering", category: "Generative AI & Evaluation", description: "OpenAI APIs and Anthropic Claude", icon: "FaBrain" },

    // Responsible AI
    { name: "AI Guardrails", category: "Responsible AI", description: "Governance, observability and safe launches", icon: "FaShieldAlt" },
    { name: "PII Protection", category: "Responsible AI", description: "Consent rules, RBAC and audit trails", icon: "FaUserLock" },

    // ML & Search
    { name: "Learning-to-Rank", category: "Machine Learning & Search", description: "BM25, query understanding and expansion", icon: "FaSortAmountDown" },
    { name: "Recommendations", category: "Machine Learning & Search", description: "Personalization and next-best-offer", icon: "FaMagic" },
    { name: "Predictive Models", category: "Machine Learning & Search", description: "Forecasting, XGBoost, Random Forest, neural nets", icon: "FaChartLine" },

    // Data, MLOps & Cloud
    { name: "Python", category: "Data, MLOps & Cloud", description: "Analysis and experiment readouts", icon: "FaPython" },
    { name: "SQL", category: "Data, MLOps & Cloud", description: "Funnels, cohorts and KPI tracking", icon: "FaDatabase" },
    { name: "Azure ML", category: "Data, MLOps & Cloud", description: "Azure ML and Azure DevOps CI/CD for models", icon: "FaMicrosoft" },
    { name: "AWS", category: "Data, MLOps & Cloud", description: "Lambda and cloud services", icon: "FaAws" },
    { name: "System Design", category: "Data, MLOps & Cloud", description: "REST APIs, microservices, event-driven architecture", icon: "FaServer" },

    // Analytics
    { name: "A/B Testing", category: "Analytics & Experimentation", description: "Controlled experiments that decide rollouts", icon: "FaFlask" },
    { name: "Funnel Analysis", category: "Analytics & Experimentation", description: "Conversion, cohorts, KPIs and OKRs", icon: "FaFilter" },

    // Domains
    { name: "MarTech & CDPs", category: "Domains", description: "Audience segmentation and journey orchestration", icon: "FaBullseye" },
    { name: "E-Commerce", category: "Domains", description: "Seller onboarding, catalog, checkout and payments", icon: "FaShoppingCart" },
    { name: "Enterprise IT", category: "Domains", description: "Event and risk prediction, incident management", icon: "FaCloud" },
];

// Case studies, shown on the Projects page.
export const projectsData: Project[] = [
    {
        title: "Agentic AI Pilot",
        websiteUrl: "",
        description: "Led product for an agentic AI pilot in Adobe Experience Platform: building Real-Time CDP audiences from natural-language briefs and flagging Journey Optimizer campaign anomalies for review. Cut manual effort by 16% across 250 evaluated tasks, with human approval before launch.",
        techUsed: "Agentic AI, Tool Calling, Adobe AEP, Event-Driven",
        image: "/cards/p-agentic.jpg",
    },
    {
        title: "RAG Assistant for Marketers",
        websiteUrl: "",
        description: "Owned requirements for a RAG assistant answering marketers' AEP questions, from retrieval (embeddings, vector search) to grounding and citation rules. Grounded answers rose from 84% to 92% on a 750-question benchmark.",
        techUsed: "RAG, Embeddings, Vector Search, LLM Evaluation",
        image: "/cards/p-rag.jpg",
    },
    {
        title: "LLM Configuration Bake-off",
        websiteUrl: "",
        description: "Ran a side-by-side evaluation of 3 LLM configurations on answer quality, latency and inference cost, and recommended model-routing and caching changes to bring down cost and P95 latency.",
        techUsed: "LLM Evaluation, Model Routing, Caching",
        image: "/cards/p-llm-eval.jpg",
    },
    {
        title: "Responsible AI for Customer Data",
        websiteUrl: "",
        description: "Led responsible AI requirements with security, privacy, legal and governance teams: PII protection, consent rules, role-based access for marketers and admins, audit trails, drift monitoring and guardrails.",
        techUsed: "AI Guardrails, PII, RBAC, Audit Trails",
        image: "/cards/p-responsible.jpg",
    },
    {
        title: "Flipkart Search",
        websiteUrl: "",
        description: "Defined requirements for autosuggest, query understanding (spell correction, Hinglish transliteration) and personalized learning-to-rank, contributing to a 6.5% CTR lift in a 120K-session A/B test.",
        techUsed: "Learning-to-Rank, Query Understanding, A/B Testing",
        image: "/cards/p-search.jpg",
    },
    {
        title: "Seller Hub Onboarding",
        websiteUrl: "",
        description: "Simplified Seller Hub registration, GSTIN verification, catalog upload and listing-quality checks with engineering and seller operations, cutting median time to first listing by 18% and incomplete listings by 12%.",
        techUsed: "Onboarding, Catalog Quality, Funnel Analysis",
        image: "/cards/p-seller.jpg",
    },
    {
        title: "Checkout Experiments",
        websiteUrl: "",
        description: "Ran 3 controlled experiments on the cart, address and payment steps (UPI, cards, cash on delivery), using funnel analytics to find where buyers dropped off and lifting checkout completion by 2.8%.",
        techUsed: "A/B Testing, Payments, Conversion",
        image: "/cards/p-checkout.jpg",
    },
    {
        title: "IT Event and Risk Prediction",
        websiteUrl: "",
        description: "Defined event-prediction and risk-analytics products for enterprise IT operations teams, choosing between Random Forest, XGBoost and neural networks to balance accuracy against false alerts. Set release and retraining checkpoints in Azure DevOps CI/CD.",
        techUsed: "XGBoost, Azure ML, Azure DevOps",
        image: "/cards/p-itops.jpg",
    },
];

// Side projects on GitHub, from data/projects.json on the previous btadhani.com site.
export const githubProjectsData: Project[] = [
    {
        "title": "falsehit",
        "websiteUrl": "https://github.com/bhumitadhani111-collab/falsehit",
        "description": "A FastAPI gateway that caches OpenAI-compatible chat calls with calibrated similarity thresholds, tenant isolation and measured cost savings. It stops loose semantic matches from serving confident wrong answers. Threshold is the smallest value whose one-sided 95% Clopper-Pearson upper bound on the false-hit rate is at or below a target.",
        "techUsed": "Python, FastAPI, OpenAI-compatible API, Semantic cache, Circuit breaker",
        "image": "/cards/g-falsehit.jpg",
        "category": "LLM infrastructure"
    },
    {
        "title": "fantrap",
        "websiteUrl": "https://github.com/bhumitadhani111-collab/fantrap",
        "description": "A guarded text-to-SQL pipeline that helps finance teams query an accounts-receivable warehouse. A sqlglot guard rejects unsafe or misleading SQL, such as fan-trap joins that inflate totals, before it executes. Guarded mode scored 32/35 on execution accuracy against 22/35 for raw model SQL.",
        "techUsed": "Python, DuckDB, sqlglot, LLM evaluation, Text-to-SQL",
        "image": "/cards/g-fantrap.jpg",
        "category": "Text-to-SQL guardrails"
    },
    {
        "title": "levelworth",
        "websiteUrl": "https://github.com/bhumitadhani111-collab/levelworth",
        "description": "A Python toolkit that helps broadband providers analyze conjoint surveys, estimate customer preferences and willingness to pay, and simulate plan pricing with a revenue price scan. Models a simulated survey of 630 households, each answering 12 choice tasks, with respondent-clustered errors.",
        "techUsed": "Python, Multinomial logit, Latent-class EM, Bootstrap, Market simulation",
        "image": "/cards/g-levelworth.jpg",
        "category": "Pricing analytics"
    },
    {
        "title": "donorlapse",
        "websiteUrl": "https://github.com/bhumitadhani111-collab/donorlapse",
        "description": "A Python tool that forecasts donor lapse and five-year giving for nonprofit fundraisers using a BG/BB model, and compares it with the budgeting and reactivation rules fundraisers use today. Fitted on about 7,300 synthetic donors acquired through 2014-2017 appeals.",
        "techUsed": "Python, BG/BB model, Gamma-Gamma, Maximum likelihood, Holdout testing",
        "image": "/cards/g-donorlapse.jpg",
        "category": "Customer analytics"
    },
    {
        "title": "huffsite",
        "websiteUrl": "https://github.com/bhumitadhani111-collab/huffsite",
        "description": "A Python analytics tool that helps fitness-chain real-estate teams rank gym sites. A Huff gravity model forecasts member demand, cannibalisation and site contribution, and is backtested on a club that has already opened. Compares six candidate sites against a radius rule that ignores competitors and the chain's own clubs.",
        "techUsed": "Python, Huff model, L-BFGS-B, Forecasting, Backtesting",
        "image": "/cards/g-huffsite.jpg",
        "category": "Location analytics"
    },
    {
        "title": "weathernorm",
        "websiteUrl": "https://github.com/bhumitadhani111-collab/weathernorm",
        "description": "A Python and DuckDB analysis tool for energy-program evaluators that estimates retrofit savings while adjusting for weather and comparison-group changes, with the naive before/after bill change shown beside the result. Runs 21 regressions per home and phase in DuckDB SQL to find each home's balance point.",
        "techUsed": "Python, DuckDB, SQL, Difference in differences, Bootstrap",
        "image": "/cards/g-weathernorm.jpg",
        "category": "Program evaluation"
    },
    {
        "title": "eobacktest",
        "websiteUrl": "https://github.com/bhumitadhani111-collab/eobacktest",
        "description": "A point-in-time inventory reserve backtester for supply-chain and finance teams. It scores four reserve policies against the stock that actually went unsold, and exports results to a statically validated Power BI model. Replays 4 reserve policies at each quarter-end across 400 SKUs using only data known on that date.",
        "techUsed": "Python, DuckDB SQL, Power BI, TMDL, Backtesting",
        "image": "/cards/g-eobacktest.jpg",
        "category": "Supply-chain analytics"
    },
    {
        "title": "rowseal",
        "websiteUrl": "https://github.com/bhumitadhani111-collab/rowseal",
        "description": "A Python library and CLI that protects multi-tenant database fields with authenticated envelope encryption, resumable key rotation and cryptographic shredding. Each value is sealed with AES-256-GCM, with associated data naming the tenant, table, column and row.",
        "techUsed": "Python, AES-256-GCM, SQLite, KMS, Envelope encryption",
        "image": "/cards/g-rowseal.jpg",
        "category": "Data security"
    },
    {
        "title": "killpoint",
        "websiteUrl": "https://github.com/bhumitadhani111-collab/killpoint",
        "description": "A Python stream-processing simulator for EV-charging operators that tests exactly-once billing of meter readings through crashes and restarts, checked against a Polars batch oracle. A fault injector crashes the processor at 6 named kill points, dozens of times per run.",
        "techUsed": "Python, SQLite, Polars, Event-time windows, Fault injection",
        "image": "/cards/g-killpoint.jpg",
        "category": "Stream processing"
    },
    {
        "title": "icetidy",
        "websiteUrl": "https://github.com/bhumitadhani111-collab/icetidy",
        "description": "A Python tool that helps data lake engineers maintain Apache Iceberg tables by planning budgeted compaction, expiring snapshots, and safely cleaning orphan files. Plans compaction as a budgeted optimisation, ranking partitions by files avoided per byte rewritten.",
        "techUsed": "Python, Apache Iceberg, Orphan files",
        "image": "/cards/g-icetidy.jpg",
        "category": "Lakehouse maintenance"
    }
];

// Timeline (Work + Education)
export const timelineData: TimelineItem[] = [
    {
        timelineType: 'work',
        name: 'Adobe, USA',
        title: 'AI Product Manager',
        techStack: 'Agentic AI, RAG, LLM Evaluation, Adobe Experience Platform, Python, SQL',
        summaryPoints: [
            'Led product for an agentic AI pilot in Adobe Experience Platform with 2 use cases: building Real-Time CDP audiences from natural-language briefs and flagging Journey Optimizer campaign anomalies for review. Cut manual effort by 16% across 250 evaluated tasks.',
            'Led architecture discussions with engineering on the agent design: tool calling into AEP and Journey Optimizer APIs, event-driven processing of real-time profile events, production telemetry, and human approval before launch.',
            'Owned requirements for a RAG assistant answering marketers\' AEP questions, helping lift grounded answers from 84% to 92% on a 750-question benchmark.',
            'Ran a side-by-side evaluation of 3 LLM configurations on answer quality, latency and inference cost, and recommended model-routing and caching changes.',
            'Led responsible AI requirements covering PII protection, consent rules, role-based access, audit trails, drift monitoring and AI guardrails.',
            'Shaped ML requirements for propensity and churn scoring (Customer AI), next-best-offer decisioning and personalized content recommendations.',
            'Designed 3 A/B tests on AI-assisted audience and journey-building workflows, analyzing results in Python, SQL and Customer Journey Analytics.',
        ],
        dateRange: 'Jun 2025 - Present'
    },
    {
        timelineType: 'work',
        name: 'Flipkart, India',
        title: 'Product Manager',
        techStack: 'Search, Learning-to-Rank, Seller Onboarding, Checkout, A/B Testing',
        summaryPoints: [
            'Improved search with autosuggest, query understanding (spell correction, Hinglish transliteration) and personalized learning-to-rank, contributing to a 6.5% CTR lift in a 120K-session A/B test.',
            'Simplified Seller Hub registration, GSTIN verification, catalog upload and listing-quality checks, cutting median time to first listing 18% and incomplete listings 12%.',
            'Prioritized personalized recommendation upgrades on the home and product pages, each tied to engagement or conversion goals.',
            'Ran 3 controlled experiments on the cart, address and payment steps, lifting checkout completion by 2.8%.',
            'Worked with supply chain on demand-forecasting and inventory-availability requirements to reduce stockout-driven cancellations in 2 categories.',
            'Ran backlogs, sprint priorities and releases for cross-functional teams.',
        ],
        dateRange: 'Jan 2021 - Aug 2023'
    },
    {
        timelineType: 'work',
        name: 'Cloudsphere IT Labs, India',
        title: 'Associate Product Manager',
        techStack: 'Predictive Analytics, XGBoost, Random Forest, Azure ML, Azure DevOps',
        summaryPoints: [
            'Defined event-prediction and risk-analytics products for enterprise IT operations teams, turning incident pain points into user stories and acceptance criteria.',
            'Chose between Random Forest, XGBoost and neural-network models with data science, balancing accuracy against false alerts so operations teams would trust the predictions.',
            'Set data-quality rules for client log, monitoring and ticket data, plus release, validation and retraining checkpoints for Azure ML models in Azure DevOps CI/CD.',
            'Owned production health after launch: model performance tracking, defect triage and root-cause analysis.',
        ],
        dateRange: 'Jul 2019 - Dec 2020'
    },
    {
        timelineType: 'education',
        name: 'Pace University, New York',
        title: 'Master of Science, Computer Science',
        techStack: '',
        summaryPoints: ['Graduated May 2025'],
        dateRange: '2023 - May 2025'
    },
    {
        timelineType: 'education',
        name: 'Gujarat Technological University, India',
        title: 'Bachelor of Engineering, Computer Engineering',
        techStack: '',
        summaryPoints: ['Graduated Aug 2020'],
        dateRange: 'Until Aug 2020'
    },
];

// Profile Banner
export const profileBannerData = {
    headline: "Bhumi Tadhani - AI Product Manager",
    summary: "5+ years building MarTech, e-commerce and enterprise cloud products. Now leading an agentic AI pilot and a RAG assistant in Adobe Experience Platform.",
    stats: [
        "16% less manual effort",
        "84% to 92% grounded answers",
        "+6.5% search CTR",
        "5+ yrs",
    ],
    resumeLink: RESUME_URL,
    linkedinLink: LINKEDIN_URL,
    backgroundImage: "",
};

// Contact Info
export const contactInfo = {
    name: "Bhumi Ashokbhai Tadhani",
    title: "AI Product Manager at Adobe",
    summary: "AI Product Manager with 5+ years in MarTech, e-commerce and enterprise cloud products. I partner closely with engineering on agent architecture, retrieval pipelines and guardrails, and A/B test ideas before scaling them.",
    companyUniversity: "New York, NY",
    linkedinLink: LINKEDIN_URL,
    email: EMAIL,
    phoneNumber: "+1 (646) 340 6082",
    profilePicture: "",
};

export const PROFILE_NAMES: ProfileType[] = ['Recruiter', 'Hiring Manager', 'Engineer', 'Stalker'];

export const profiles = [
    {
        name: "Recruiter",
        image: blueImage,
        backgroundGif: "https://i.giphy.com/media/v1.Y2lkPTc5MGI3NjExOTZ5eWwwbjRpdWM1amxyd3VueHhteTVzajVjeGZtZGJ1dDc4MXMyNCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9dg/16u7Ifl2T4zYfQ932F/giphy.gif"
    },
    {
        name: "Hiring Manager",
        image: greyImage,
        backgroundGif: "https://i.giphy.com/media/v1.Y2lkPTc5MGI3NjExNGNidDl5emZpejY2eGFxa2I4NW0zZGNpbWRlbnBrZ3N2dWhhbzM1MyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/TFPdmm3rdzeZ0kP3zG/giphy.gif"
    },
    {
        name: "Engineer",
        image: yellowImage,
        backgroundGif: "https://i.giphy.com/media/v1.Y2lkPTc5MGI3NjExbmxib24ycWo2cjlmazh0NGV5NTZ2Mzd2YWY0M2tvam9oYXBwYW1ocCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/ERKMnDK6tkzJe8YVa3/giphy-downsized-large.gif"
    },
    {
        name: "Stalker",
        image: redImage,
        backgroundGif: "https://media.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3czcwZ3VrazA0YjAyNzlnMW1tOXBmdGxhZmd2anlmaXBydTA2ZGpmZCZlcD12MV9naWZzX3RyZW5kaW5nJmN0PWc/5VKbvrjxpVJCM/giphy.gif"
    },
];
