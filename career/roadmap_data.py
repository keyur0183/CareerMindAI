"""
career.roadmap_data
~~~~~~~~~~~~~~~~~~~
Structured 10th / 12th / UG interest-wise career guidance & academic pathways,
with step-by-step technical learning curriculum, required prerequisites, tools,
milestone projects, and curated free YouTube tutorials.
"""

from urllib.parse import quote_plus
from django.db.models import Q
from .models import CareerSurveyRecord, EscoOccupation, OccupationSkillRelation

ACADEMIC_STAGES = [
    {
        "key": "after_10th",
        "label": "After 10th Standard",
        "short": "10th → Stream",
        "tagline": "Choose the right stream (Science, Commerce, Arts, or Diploma) based on your natural interests.",
    },
    {
        "key": "after_12th",
        "label": "After 12th Standard",
        "short": "12th → Degree",
        "tagline": "Pick the right undergraduate degree, entrance exams, and foundation skills for your target career.",
    },
    {
        "key": "after_ug",
        "label": "After Graduation / UG",
        "short": "UG → Career / PG",
        "tagline": "Specialize with industry certifications, PG degrees, and job-ready ESCO competencies.",
    },
]

INTEREST_PATHWAYS = {
    "data": {
        "label": "Data Science & Analytics",
        "icon": "bar-chart-3",
        "hero_desc": "Master data collection, exploratory analytics, machine learning, business intelligence, and AI engineering.",
        "survey_terms": ["data", "analyst", "analytics", "statistics", "machine learning", "bi", "data science"],
        "esco_query": "data analyst data scientist statistician",
        "after_10th": {
            "stream": "Science (PCM) or Commerce with Core Mathematics & Statistics",
            "alt_path": "Science/Commerce + Applied Mathematics & Spreadsheet/Coding electives",
            "exams": ["JEE / CUET (in 12th)", "ISI / CMI Admission (for Math/Stats lovers)"],
            "milestones": [
                ("Class 11–12 Focus", "Focus deeply on Probability, Statistics, Matrices, and Logical Reasoning."),
                ("Tool Exposure", "Learn Excel formulas, charts, and introductory Python."),
                ("Analytical Mindset", "Practice interpreting real-world datasets and charts."),
            ],
        },
        "after_12th": {
            "stream": "B.Tech (Data Science / AI) · B.Sc. Statistics / Data Science · BCA + Analytics",
            "alt_path": "IIT Madras BS in Data Science (online) alongside any degree",
            "exams": ["CUET-UG", "JEE Main", "IPMAT / NMIMS / Christ Entrance"],
            "milestones": [
                ("Statistics & SQL", "Learn descriptive/inferential statistics, SQL querying, and Excel."),
                ("Python & BI Tools", "Master Pandas, NumPy, Matplotlib, Power BI, or Tableau dashboards."),
                ("ML & Storytelling", "Build end-to-end predictive models and present business insights."),
            ],
        },
        "after_ug": {
            "stream": "Data Analyst / BI Developer / Data Scientist · M.Sc. Data Science · MBA Analytics",
            "alt_path": "PG Diploma in Data Analytics or Google/IBM Data Analytics Certificates",
            "exams": ["GATE DA", "CAT / XAT (for MBA Business Analytics)"],
            "milestones": [
                ("Portfolio Dashboards", "Publish 3 interactive Power BI/Tableau and Python EDA case studies."),
                ("Applied ML", "Practice regression, classification, and A/B testing on real datasets."),
                ("Role Targeting", "Apply for Data Analyst, Business Intelligence, or Junior Data Scientist roles."),
            ],
        },
        "core_skills": ["Python", "SQL", "Statistics", "Pandas", "Power BI", "Scikit-Learn", "Machine Learning", "Data Visualization"],
        "curriculum_modules": [
            {
                "step": "01",
                "title": "Python Programming & Mathematics for Data Science",
                "timeline": "Weeks 1–3",
                "level": "Foundational Prerequisite",
                "description": "Anchor your programming base and math essentials needed for all analytical modeling.",
                "topics_needed": [
                    "Python Syntax, Data Structures (Lists, Dictionaries, Sets, Tuples)",
                    "Functions, Lambda Expressions, OOP Basics, Exception Handling",
                    "Descriptive Statistics (Mean, Median, Mode, Variance, Standard Deviation)",
                    "Probability Distributions (Normal, Binomial, Poisson)",
                    "Inferential Statistics & Hypothesis Testing (p-value, z-test, t-test)",
                ],
                "tools_required": ["Python 3.12", "Jupyter Notebook", "Google Colab", "VS Code"],
                "project_deliverable": "Build an Automated Statistical Report Generator that computes summary stats and distributions for any CSV file.",
                "youtube_tutorials": [
                    {
                        "title": "Python for Data Science — Full 12-Hour Course",
                        "channel": "freeCodeCamp",
                        "url": "https://www.youtube.com/watch?v=LHBE6Q9XlzI",
                        "duration": "12 Hours",
                    },
                    {
                        "title": "Statistics for Data Science & Machine Learning",
                        "channel": "Krish Naik",
                        "url": "https://www.youtube.com/watch?v=xxpc-HPKN28",
                        "duration": "6 Hours",
                    },
                    {
                        "title": "StatQuest: Statistics & Probability Fundamentals",
                        "channel": "StatQuest with Josh Starmer",
                        "url": "https://www.youtube.com/watch?v=qBigTkBLU6g",
                        "duration": "Playlist",
                    },
                ],
            },
            {
                "step": "02",
                "title": "Data Wrangling with Pandas & SQL Database Mastery",
                "timeline": "Weeks 4–6",
                "level": "Core Technical Competency",
                "description": "Learn to extract, clean, reshape, and transform untidy real-world data from databases and APIs.",
                "topics_needed": [
                    "NumPy Arrays, Matrix Operations, Broadcasting",
                    "Pandas DataFrames, Indexing, Filtering, Handling Missing / Duplicate Data",
                    "GroupBy Operations, Pivot Tables, Merging & Concatenation",
                    "SQL Fundamentals: SELECT, WHERE, JOINs (INNER, LEFT, RIGHT, FULL)",
                    "Advanced SQL: Window Functions, CTEs, Subqueries, Aggregate Functions",
                ],
                "tools_required": ["Pandas", "NumPy", "PostgreSQL", "DBeaver", "MySQL Workbench"],
                "project_deliverable": "Multi-Table E-Commerce Customer & Order Data Pipeline with complex SQL analytical queries.",
                "youtube_tutorials": [
                    {
                        "title": "SQL Tutorial for Beginners — Full Database Course",
                        "channel": "freeCodeCamp",
                        "url": "https://www.youtube.com/watch?v=HXV3zeRR3hU",
                        "duration": "4.5 Hours",
                    },
                    {
                        "title": "Pandas & NumPy Full Course for Data Science",
                        "channel": "Keith Galli",
                        "url": "https://www.youtube.com/watch?v=vmEHCJofslg",
                        "duration": "1 Hour",
                    },
                    {
                        "title": "SQL for Data Analytics Mastery Series",
                        "channel": "Alex The Analyst",
                        "url": "https://www.youtube.com/watch?v=7mz73uXD9DA",
                        "duration": "Playlist",
                    },
                ],
            },
            {
                "step": "03",
                "title": "Exploratory Data Analysis & Business Intelligence (Power BI / Tableau)",
                "timeline": "Weeks 7–8",
                "level": "Visual Analytics & Storytelling",
                "description": "Turn raw numbers into interactive visual stories and executive decision-making dashboards.",
                "topics_needed": [
                    "Data Visualization Principles (Color Theory, Chart Selection, Accessibility)",
                    "Matplotlib & Seaborn: Histograms, Boxplots, Heatmaps, Scatterplots",
                    "Interactive Visualizations with Plotly",
                    "Power BI / Tableau: Data Modeling, Star Schema, Relationships",
                    "DAX Formulas: CALCULATE, RELATED, Time Intelligence (YTD, MTD, MoM Growth)",
                ],
                "tools_required": ["Matplotlib", "Seaborn", "Plotly", "Power BI Desktop", "Tableau Public"],
                "project_deliverable": "Executive Customer Churn & Revenue Analytics Dashboard with interactive slicers and KPI metrics.",
                "youtube_tutorials": [
                    {
                        "title": "Power BI Full Course — Learn Power BI in 4 Hours",
                        "channel": "Edureka",
                        "url": "https://www.youtube.com/watch?v=3gKj7bA6Qcg",
                        "duration": "4 Hours",
                    },
                    {
                        "title": "Python Data Visualization (Matplotlib & Seaborn)",
                        "channel": "freeCodeCamp",
                        "url": "https://www.youtube.com/watch?v=UO98lLQ3AAC",
                        "duration": "3 Hours",
                    },
                    {
                        "title": "Full Power BI Project from Scratch (Beginner to Pro)",
                        "channel": "Luke Barousse",
                        "url": "https://www.youtube.com/watch?v=AGrl-H87pRU",
                        "duration": "1.5 Hours",
                    },
                ],
            },
            {
                "step": "04",
                "title": "Machine Learning & Predictive Modeling",
                "timeline": "Weeks 9–12",
                "level": "Predictive Engineering",
                "description": "Build, evaluate, and tune production-grade machine learning algorithms to predict future outcomes.",
                "topics_needed": [
                    "Feature Engineering, One-Hot Encoding, Scaling (StandardScaler, MinMaxScaler)",
                    "Supervised Regression: Linear, Ridge, Lasso, Polynomial",
                    "Supervised Classification: Logistic Regression, Decision Trees, Random Forests, XGBoost",
                    "Unsupervised Learning: K-Means Clustering, PCA (Dimensionality Reduction)",
                    "Model Evaluation: Confusion Matrix, Precision, Recall, F1-Score, ROC-AUC Curve",
                    "Hyperparameter Optimization: GridSearchCV, RandomizedSearchCV",
                ],
                "tools_required": ["Scikit-Learn", "XGBoost", "LightGBM", "Streamlit", "Joblib"],
                "project_deliverable": "End-to-End Loan Default / Heart Disease Predictor deployed live on Streamlit Cloud with model explainability.",
                "youtube_tutorials": [
                    {
                        "title": "Complete Machine Learning Playlist (Beginner to Advanced)",
                        "channel": "Krish Naik",
                        "url": "https://www.youtube.com/watch?v=JxgmHe2NyeY",
                        "duration": "Comprehensive",
                    },
                    {
                        "title": "Machine Learning for Everybody — Full Course",
                        "channel": "freeCodeCamp",
                        "url": "https://www.youtube.com/watch?v=i_LwzRVP7bg",
                        "duration": "4 Hours",
                    },
                    {
                        "title": "Machine Learning Specialization by Andrew Ng",
                        "channel": "DeepLearning.AI",
                        "url": "https://www.youtube.com/watch?v=jGwO_EbHzCY",
                        "duration": "Lectures",
                    },
                ],
            },
            {
                "step": "05",
                "title": "Deep Learning, NLP & Generative AI (LLMs & RAG)",
                "timeline": "Weeks 13–16",
                "level": "Advanced AI Specialization",
                "description": "Step into modern AI with neural networks, NLP, Hugging Face transformers, and LLM applications.",
                "topics_needed": [
                    "Artificial Neural Networks (ANN), Activation Functions, Backpropagation",
                    "PyTorch Essentials: Tensors, Autograd, Dataset, DataLoader, Model Training Loop",
                    "NLP Basics: Tokenization, Embeddings, Sentiment Analysis",
                    "Transformers & Hugging Face: Pre-trained Models, Fine-tuning",
                    "Generative AI & LLMs: Gemini / OpenAI API, Prompt Engineering, LangChain, RAG Systems",
                ],
                "tools_required": ["PyTorch", "Hugging Face", "LangChain", "ChromaDB", "Google Gemini API"],
                "project_deliverable": "RAG-Powered AI Document & Career Assistant Bot that answers questions from uploaded PDF documents.",
                "youtube_tutorials": [
                    {
                        "title": "Deep Learning with PyTorch — Full Course for Beginners",
                        "channel": "freeCodeCamp",
                        "url": "https://www.youtube.com/watch?v=V_xro1bcAuA",
                        "duration": "2.5 Hours",
                    },
                    {
                        "title": "Complete Generative AI & LangChain Playlist",
                        "channel": "Krish Naik",
                        "url": "https://www.youtube.com/watch?v=2xxziIWmaSA",
                        "duration": "Masterclass",
                    },
                    {
                        "title": "Neural Networks Visual Guide (3Blue1Brown)",
                        "channel": "3Blue1Brown",
                        "url": "https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi",
                        "duration": "4 Videos",
                    },
                ],
            },
            {
                "step": "06",
                "title": "MLOps, Portfolio Deployment & Interview Readiness",
                "timeline": "Weeks 17–18",
                "level": "Career Launch & Placement",
                "description": "Package your models as production web APIs, publish on GitHub, and prepare for technical interviews.",
                "topics_needed": [
                    "Packaging Models with FastAPI / Django REST Framework",
                    "Docker Containerization for Data Science Projects",
                    "Version Control & GitHub Documentation (README, clean code architecture)",
                    "STAR Method Interview Prep for Data Science case studies",
                    "Live Kaggle Competitions & Community Networking",
                ],
                "tools_required": ["FastAPI", "Docker", "Git/GitHub", "Render / Hugging Face Spaces"],
                "project_deliverable": "Deploy a complete Dockerized Machine Learning REST API with interactive Swagger docs and GitHub CI workflow.",
                "youtube_tutorials": [
                    {
                        "title": "FastAPI Full Course — Python API Development",
                        "channel": "freeCodeCamp",
                        "url": "https://www.youtube.com/watch?v=0sOvCWFmrtA",
                        "duration": "19 Hours",
                    },
                    {
                        "title": "Data Science Interview Preparation & Mock Questions",
                        "channel": "Ken Jee",
                        "url": "https://www.youtube.com/watch?v=4gHj13_E0tA",
                        "duration": "Guide",
                    },
                ],
            },
        ],
    },

    "technology": {
        "label": "Software, Coding & Web Development",
        "icon": "cpu",
        "hero_desc": "Build modern full-stack web applications, scalable REST APIs, microservices, and cloud architectures.",
        "survey_terms": ["software", "developer", "computer", "python", "ai", "web", "it", "full stack"],
        "esco_query": "software developer web developer computer programmer",
        "after_10th": {
            "stream": "Science (PCM — Physics, Chemistry, Mathematics) + Computer Science / IT",
            "alt_path": "3-Year Polytechnic Diploma in Computer Engineering / IT",
            "exams": ["JEE Main (target in 12th)", "GUJCET / MHT-CET / State CET", "POLY-CET (for Diploma)"],
            "milestones": [
                ("Class 11–12 Focus", "Build strong logic in Mathematics, Calculus, and basic Python/C++ programming."),
                ("Early Projects", "Create simple static websites (HTML/CSS) and small Python scripts."),
                ("Entrance Prep", "Prepare for JEE / State Engineering CET alongside board exams."),
            ],
        },
        "after_12th": {
            "stream": "B.Tech / B.E. in Computer Science, AI & ML, or IT · BCA · B.Sc. (CS / IT)",
            "alt_path": "Integrated M.Sc. IT / B.Sc. Data Science",
            "exams": ["JEE Main & Advanced", "BITSAT", "CUET-UG", "State Engineering Entrance"],
            "milestones": [
                ("Year 1–2 Foundation", "Master DSA, Python/Java/JS, Git, SQL databases, and Linux basics."),
                ("Year 3 Specialization", "Pick Web Dev (Django/React), AI/ML, or Cloud & build 2–3 deployed projects."),
                ("Year 4 Launch", "Complete internships, open-source contributions, and technical interview prep."),
            ],
        },
        "after_ug": {
            "stream": "Full-Stack / AI Engineer Roles · M.Tech / MS in CS · Specialized Bootcamps",
            "alt_path": "GATE (for M.Tech), GRE (for MS Abroad), or Direct Industry Placement",
            "exams": ["GATE CS/DA", "AWS / Google Cloud / Azure Developer Certifications"],
            "milestones": [
                ("Skill Audit", "Benchmark your resume against ESCO Software & AI roles to close missing gaps."),
                ("Production Portfolio", "Deploy scalable APIs, CI/CD pipelines, and cloud-hosted applications."),
                ("Career Growth", "Target Junior Software Engineer, ML Engineer, or Backend Developer positions."),
            ],
        },
        "core_skills": ["Python", "JavaScript", "HTML/CSS", "React", "Django", "SQL", "Git", "REST APIs", "Docker"],
        "curriculum_modules": [
            {
                "step": "01",
                "title": "Computer Science & Programming Fundamentals",
                "timeline": "Weeks 1–3",
                "level": "Core Base",
                "description": "Master programming fundamentals, algorithmic thinking, data structures, and Git version control.",
                "topics_needed": [
                    "Core Syntax in Python or JavaScript (Variables, Loops, Functions, OOP)",
                    "Data Structures: Arrays, Linked Lists, Stacks, Queues, Hash Tables",
                    "Time & Space Complexity Analysis (Big-O Notation)",
                    "Git Version Control: init, commit, push, branch, pull requests, merge conflicts",
                ],
                "tools_required": ["VS Code", "Git", "GitHub", "Python 3 / Node.js"],
                "project_deliverable": "Build 5 algorithmic mini-projects and host code repositories on GitHub with clean READMEs.",
                "youtube_tutorials": [
                    {
                        "title": "CS50 Introduction to Computer Science",
                        "channel": "Harvard University / freeCodeCamp",
                        "url": "https://www.youtube.com/watch?v=8mAITcNt710",
                        "duration": "Full Course",
                    },
                    {
                        "title": "Git and GitHub for Beginners — Crash Course",
                        "channel": "freeCodeCamp",
                        "url": "https://www.youtube.com/watch?v=RGOj5yHMFev",
                        "duration": "1 Hour",
                    },
                ],
            },
            {
                "step": "02",
                "title": "Modern Frontend Engineering (HTML5, CSS3, Modern JS & React)",
                "timeline": "Weeks 4–7",
                "level": "User Interface & Experience",
                "description": "Build responsive, accessible, interactive web interfaces with modern JavaScript and React.",
                "topics_needed": [
                    "Semantic HTML5, CSS Flexbox & CSS Grid, Responsive Design (Media Queries)",
                    "Modern JavaScript (ES6+): Arrow Functions, Destructuring, Promises, Async/Await, Fetch API",
                    "React Basics: JSX, Components, Props, State (useState, useEffect)",
                    "Component Architecture, Custom Hooks, Routing with React Router",
                ],
                "tools_required": ["HTML5", "CSS3", "JavaScript ES6+", "React", "Tailwind CSS"],
                "project_deliverable": "Responsive Career & Job Finder Web App connecting to a public API with search and filter.",
                "youtube_tutorials": [
                    {
                        "title": "HTML & CSS Full Course — Beginner to Pro",
                        "channel": "SuperSimpleDev",
                        "url": "https://www.youtube.com/watch?v=G3e-cpL7ofc",
                        "duration": "6.5 Hours",
                    },
                    {
                        "title": "JavaScript Tutorial for Beginners — Full Course",
                        "channel": "freeCodeCamp",
                        "url": "https://www.youtube.com/watch?v=PkZNo7MFNFg",
                        "duration": "3 Hours",
                    },
                    {
                        "title": "React Course 2024 — Learn React Step by Step",
                        "channel": "freeCodeCamp",
                        "url": "https://www.youtube.com/watch?v=bMknfKXIFA8",
                        "duration": "12 Hours",
                    },
                ],
            },
            {
                "step": "03",
                "title": "Backend Engineering & Database Architecture (Django / Node.js)",
                "timeline": "Weeks 8–11",
                "level": "Server-Side & Data Layer",
                "description": "Architect scalable backend servers, REST APIs, user authentication, and relational database systems.",
                "topics_needed": [
                    "HTTP Methods (GET, POST, PUT, DELETE), Status Codes, RESTful Architecture",
                    "Django / Django REST Framework OR Node.js / Express backend",
                    "Relational Databases: PostgreSQL, SQLite, Database Normalization, Indexing",
                    "ORM Querying, Model Relationships (ForeignKey, ManyToMany), Migrations",
                    "User Authentication, Passwords Hashing, Session & JWT Token Auth",
                ],
                "tools_required": ["Django", "Django REST Framework", "PostgreSQL", "Postman"],
                "project_deliverable": "Full-Stack Authentication & Profile Management REST API with token authorization and test coverage.",
                "youtube_tutorials": [
                    {
                        "title": "Python Django Full Course for Beginners",
                        "channel": "freeCodeCamp",
                        "url": "https://www.youtube.com/watch?v=PtQiiknWUcI",
                        "duration": "4 Hours",
                    },
                    {
                        "title": "Django REST Framework Crash Course",
                        "channel": "Dennis Ivy",
                        "url": "https://www.youtube.com/watch?v=TmsD8QExZ84",
                        "duration": "2.5 Hours",
                    },
                ],
            },
            {
                "step": "04",
                "title": "DevOps, Cloud Deployment & System Architecture",
                "timeline": "Weeks 12–15",
                "level": "Production & Deployment",
                "description": "Deploy full-stack applications to cloud environments using Docker, CI/CD, and web servers.",
                "topics_needed": [
                    "Docker Containerization (Dockerfile, docker-compose)",
                    "CI/CD Automation with GitHub Actions",
                    "Cloud Hosting on AWS / Render / Vercel / DigitalOcean",
                    "Web Servers (Gunicorn, Nginx) and Static Asset Management",
                    "System Design Basics (Caching with Redis, Database Optimization)",
                ],
                "tools_required": ["Docker", "GitHub Actions", "AWS / Render", "Redis", "Nginx"],
                "project_deliverable": "Deploy a complete production Full-Stack Web App with automated GitHub Actions testing and live cloud URL.",
                "youtube_tutorials": [
                    {
                        "title": "Docker Tutorial for Beginners — Full Course",
                        "channel": "TechWorld with Nana",
                        "url": "https://www.youtube.com/watch?v=3c-iBn73dDE",
                        "duration": "3 Hours",
                    },
                    {
                        "title": "System Design for Beginners — Architecture Patterns",
                        "channel": "NeetCode",
                        "url": "https://www.youtube.com/watch?v=UzLMhqg3_Wc",
                        "duration": "Guide",
                    },
                ],
            },
        ],
    },

    "business": {
        "label": "Business, Finance & Management",
        "icon": "briefcase",
        "hero_desc": "Develop financial modeling, managerial decision-making, marketing analytics, and strategy consulting skills.",
        "survey_terms": ["finance", "business", "management", "marketing", "account", "hr", "sales"],
        "esco_query": "business analyst financial analyst marketing manager",
        "after_10th": {
            "stream": "Commerce (Accountancy, Economics, Business Studies) + Mathematics / Applied Math",
            "alt_path": "Arts with Economics & Mathematics",
            "exams": ["CUET-UG (in 12th)", "IPMAT (IIMs)", "CA Foundation (after 12th)"],
            "milestones": [
                ("Class 11–12 Focus", "Master Accounting principles, Microeconomics, Macroeconomics, and Business Math."),
                ("Financial Literacy", "Understand budgeting, stock markets, and Excel basics."),
                ("Communication", "Participate in debates, case competitions, and leadership clubs."),
            ],
        },
        "after_12th": {
            "stream": "BBA / BMS · B.Com (Hons) · B.A. Economics · Chartered Accountancy (CA) / CFA Track",
            "alt_path": "5-Year Integrated BBA+MBA (IPM at IIM Indore/Rohtak)",
            "exams": ["CUET-UG", "IPMAT", "SET / NPAT", "CA Foundation"],
            "milestones": [
                ("Core Finance & Mgmt", "Learn Financial Accounting, Marketing Strategy, and Corporate Finance."),
                ("Digital & Data Skills", "Master Excel, Power BI, CRM tools, and Digital Marketing analytics."),
                ("Internships", "Do summer internships in finance, consulting, startups, or marketing."),
            ],
        },
        "after_ug": {
            "stream": "MBA (Finance / Marketing / Strategy) · Business Analyst · Product / Operations Manager",
            "alt_path": "CFA / FRM / CA Final / Digital Marketing Certifications",
            "exams": ["CAT", "XAT", "GMAT", "SNAP / NMAT"],
            "milestones": [
                ("Domain Specialization", "Choose Finance, Product Management, HR, or Growth Marketing."),
                ("Case & Excel Mastery", "Build financial models, market research decks, and KPI dashboards."),
                ("Leadership Roles", "Target Management Trainee, Business Analyst, or Associate Consultant roles."),
            ],
        },
        "core_skills": ["Financial Modeling", "Advanced Excel", "Power BI", "Market Research", "Project Management", "Business Valuation"],
        "curriculum_modules": [
            {
                "step": "01",
                "title": "Advanced Excel & Financial Modeling Foundations",
                "timeline": "Weeks 1–3",
                "level": "Core Quantitative Skill",
                "description": "Master spreadsheets for business data analysis, 3-statement financial modeling, and forecasting.",
                "topics_needed": [
                    "Excel Shortcuts, Lookup Functions (XLOOKUP, INDEX/MATCH), Dynamic Arrays",
                    "Pivot Tables, Power Query Data Transformation, What-If Analysis (Data Tables, Goal Seek)",
                    "Three-Statement Modeling: Income Statement, Balance Sheet, Cash Flow Statement",
                    "Discounted Cash Flow (DCF) & Valuation Fundamentals",
                ],
                "tools_required": ["Microsoft Excel", "Google Sheets", "Power Query"],
                "project_deliverable": "Build a fully dynamic 3-Statement Financial Model and DCF Valuation for a publicly listed company.",
                "youtube_tutorials": [
                    {
                        "title": "Excel for Business & Finance — Full Beginner to Advanced",
                        "channel": "freeCodeCamp",
                        "url": "https://www.youtube.com/watch?v=Vl0H-qTclOg",
                        "duration": "5 Hours",
                    },
                    {
                        "title": "Financial Modeling from Scratch in Excel",
                        "channel": "Kenji Explains",
                        "url": "https://www.youtube.com/watch?v=0k57_P-U5eU",
                        "duration": "Course",
                    },
                ],
            },
            {
                "step": "02",
                "title": "Business Intelligence & Commercial Analytics",
                "timeline": "Weeks 4–7",
                "level": "Decision Support",
                "description": "Use SQL and Power BI to analyze operational metrics, marketing funnels, and executive KPIs.",
                "topics_needed": [
                    "SQL for Business Analysts: Aggregations, Window Functions, Funnel Metrics",
                    "Power BI / Tableau: Financial Dashboards, Sales Performance, Customer Lifetime Value (LTV)",
                    "Customer Acquisition Cost (CAC), Churn Rate, and ROI Analytics",
                ],
                "tools_required": ["Power BI", "SQL", "Tableau"],
                "project_deliverable": "Develop an Executive KPI Dashboard showing Revenue, Margin, Customer Churn, and Sales Performance.",
                "youtube_tutorials": [
                    {
                        "title": "Business Analyst Training for Beginners",
                        "channel": "Alex The Analyst",
                        "url": "https://www.youtube.com/watch?v=3uLkMsdqjoc",
                        "duration": "Playlist",
                    },
                ],
            },
        ],
    },

    "design": {
        "label": "Design, UI/UX & Creative Media",
        "icon": "palette",
        "hero_desc": "Learn user-centered design, UI wireframing, high-fidelity Figma prototyping, and design systems.",
        "survey_terms": ["design", "ui", "ux", "graphic", "animation", "media", "creative", "architect"],
        "esco_query": "ux designer graphic designer multimedia designer",
        "after_10th": {
            "stream": "Any Stream (Arts, Commerce, or Science) + Fine Arts / Computer Applications",
            "alt_path": "Diploma in Graphic Design, Animation, or Interior Design",
            "exams": ["UCEED / NID / NIFT (target in 12th)", "NATA (for Architecture — requires PCM)"],
            "milestones": [
                ("Visual Foundations", "Practice sketching, color theory, typography, and visual storytelling."),
                ("Digital Tools", "Start experimenting with Figma, Canva, Illustrator, or Blender."),
                ("Portfolio Habit", "Save every design study and redesign exercise in a portfolio folder."),
            ],
        },
        "after_12th": {
            "stream": "B.Des (UI/UX, Product, Communication) · BFA · B.Sc. Animation & VFX · B.Arch (PCM)",
            "alt_path": "BA Journalism & Mass Communication / Digital Media",
            "exams": ["UCEED (IITs)", "NID DAT", "NIFT", "NATA / JEE Paper 2 (Architecture)"],
            "milestones": [
                ("Design Thinking", "Learn user research, wireframing, prototyping, and accessibility."),
                ("Tool Stack", "Master Figma, Adobe Creative Cloud, and basic HTML/CSS for UI roles."),
                ("Case Studies", "Publish 3–4 detailed UX/design case studies on Behance or Dribbble."),
            ],
        },
        "after_ug": {
            "stream": "UI/UX Product Designer · Brand / Motion Designer · M.Des Specialization",
            "alt_path": "Design Systems Lead, UX Researcher, or Freelance Creative Studio",
            "exams": ["CEED (for M.Des at IITs)", "NID PG"],
            "milestones": [
                ("Real-World Products", "Collaborate with developers on live apps and usability testing."),
                ("Design Systems", "Build reusable component libraries and interactive prototypes."),
                ("Career Placement", "Target Product Designer, UX Researcher, or Creative Director paths."),
            ],
        },
        "core_skills": ["Figma", "UI Design", "UX Research", "Wireframing", "Prototyping", "Design Systems"],
        "curriculum_modules": [
            {
                "step": "01",
                "title": "Design Thinking, User Research & UX Foundations",
                "timeline": "Weeks 1–3",
                "level": "Design Strategy",
                "description": "Learn the 5 stages of Design Thinking, user persona generation, wireframing, and information architecture.",
                "topics_needed": [
                    "User Personas, Journey Mapping, Problem Statements",
                    "Information Architecture (IA), Low-Fidelity Wireframing",
                    "Heuristic Evaluation & Usability Testing Principles",
                ],
                "tools_required": ["Figma", "FigJam", "Miro", "Notion"],
                "project_deliverable": "Complete UX Research Case Study with Problem Discovery, Personas, and Wireframes.",
                "youtube_tutorials": [
                    {
                        "title": "UX Design Tutorial for Beginners — Full Course",
                        "channel": "freeCodeCamp",
                        "url": "https://www.youtube.com/watch?v=c9Wg6Cb_YlU",
                        "duration": "2 Hours",
                    },
                ],
            },
            {
                "step": "02",
                "title": "Figma Mastery & Component Design Systems",
                "timeline": "Weeks 4–7",
                "level": "Visual & Interaction Design",
                "description": "Master auto-layout, interactive component states, typography, color tokens, and prototyping in Figma.",
                "topics_needed": [
                    "Auto-Layout 5.0, Constraints, Responsive Grids",
                    "Component Properties, Variants, Interactive Component States",
                    "Design Tokens, Color Palettes, Accessible Typography (WCAG standards)",
                ],
                "tools_required": ["Figma", "Adobe Illustrator"],
                "project_deliverable": "Publish an interactive Mobile App Prototype on Behance with a complete mini Design System.",
                "youtube_tutorials": [
                    {
                        "title": "Figma UI Design Tutorial from Scratch",
                        "channel": "freeCodeCamp",
                        "url": "https://www.youtube.com/watch?v=jwCmIBJ8Jtc",
                        "duration": "3.5 Hours",
                    },
                ],
            },
        ],
    },

    "healthcare": {
        "label": "Medical, Healthcare & Biotech",
        "icon": "heart-pulse",
        "hero_desc": "Explore clinical research, medical sciences, pharmaceutical sciences, and biotechnology careers.",
        "survey_terms": ["medical", "health", "bio", "pharma", "nurse", "clinical", "doctor"],
        "esco_query": "medical doctor pharmacist biotechnologist",
        "after_10th": {
            "stream": "Science (PCB — Physics, Chemistry, Biology) + optional Maths/Biotech",
            "alt_path": "Paramedical / Diploma in Medical Lab Technology (DMLT) after 10th/12th",
            "exams": ["NEET-UG (target after 12th)", "IAT (IISER)", "State Paramedical CET"],
            "milestones": [
                ("Class 11–12 Focus", "Master NCERT Biology, Organic/Inorganic Chemistry, and Physics fundamentals."),
                ("Lab Discipline", "Develop strong observation, anatomy, and lab documentation habits."),
                ("Exam Strategy", "Solve timed NEET/Biology MCQs consistently."),
            ],
        },
        "after_12th": {
            "stream": "MBBS / BDS / BAMS · B.Pharm · B.Sc. Biotechnology / Microbiology / Nursing",
            "alt_path": "B.Tech Biotechnology / Biomedical Engineering (if PCMB)",
            "exams": ["NEET-UG", "CUET-UG", "AIIMS Paramedical", "BITSAT (B.Pharm)"],
            "milestones": [
                ("Clinical / Lab Core", "Complete anatomy, pharmacology, genetics, or clinical rotations."),
                ("Research & Diagnostics", "Learn wet-lab techniques, bioinformatics, or healthcare data tools."),
                ("Licensing / Internships", "Complete mandatory clinical internships or pharma industry training."),
            ],
        },
        "after_ug": {
            "stream": "MD/MS Specialization · M.Pharm / M.Sc. Biotech · Healthcare Management / Clinical Research",
            "alt_path": "Clinical Data Management, Regulatory Affairs, or Hospital Administration (MHA)",
            "exams": ["NEET-PG", "GPAT", "GATE XL/BT"],
            "milestones": [
                ("Specialization", "Select clinical practice, R&D biotech, pharmacovigilance, or health-tech."),
                ("Certifications", "Earn Good Clinical Practice (GCP) or Healthcare Analytics credentials."),
                ("Practice / Industry", "Join hospitals, pharma R&D labs, or biotech startups."),
            ],
        },
        "core_skills": ["Biology", "Clinical Research", "Laboratory Skills", "Pharmacology", "Bioinformatics", "Good Clinical Practice"],
        "curriculum_modules": [
            {
                "step": "01",
                "title": "Biomedical & Clinical Research Foundations",
                "timeline": "Weeks 1–4",
                "level": "Life Sciences Core",
                "description": "Learn clinical trial phases, Good Clinical Practice (GCP), pharmacology basics, and patient documentation.",
                "topics_needed": [
                    "Clinical Trial Phases (Phase I - IV), Protocol Design, Informed Consent",
                    "Good Clinical Practice (GCP / ICH-GCP) Guidelines",
                    "Pharmacovigilance Basics: Adverse Drug Reactions & Reporting",
                ],
                "tools_required": ["NCBI / PubMed", "ClinicalTrials.gov", "Electronic Data Capture (EDC)"],
                "project_deliverable": "Clinical Trial Protocol Summary & Adverse Drug Reaction Case Study Report.",
                "youtube_tutorials": [
                    {
                        "title": "Clinical Research & Drug Development Process",
                        "channel": "CrashCourse Biology",
                        "url": "https://www.youtube.com/watch?v=QnQe0xW_JY4",
                        "duration": "Course",
                    },
                ],
            },
        ],
    },

    "engineering": {
        "label": "Core Engineering, Electronics & Robotics",
        "icon": "cog",
        "hero_desc": "Design hardware, mechanical systems, electronic circuits, embedded firmware, and robotic automation.",
        "survey_terms": ["mechanical", "electrical", "civil", "electronics", "robotics", "engineer", "cad"],
        "esco_query": "mechanical engineer electrical engineer civil engineer",
        "after_10th": {
            "stream": "Science (PCM — Physics, Chemistry, Mathematics)",
            "alt_path": "3-Year Polytechnic Diploma in Mechanical / Electrical / Civil / Mechatronics",
            "exams": ["JEE Main (in 12th)", "State Engineering CET", "Polytechnic Entrance"],
            "milestones": [
                ("Class 11–12 Focus", "Master Mechanics, Electromagnetism, Thermodynamics, and Calculus."),
                ("Hands-On Tinkering", "Explore Arduino, basic circuits, or CAD 3D modeling."),
                ("Entrance Prep", "Build speed and accuracy in PCM problem solving."),
            ],
        },
        "after_12th": {
            "stream": "B.Tech / B.E. in Mechanical, Electrical, Electronics (ECE), Civil, or Mechatronics",
            "alt_path": "Lateral Entry B.Tech (after 3-Year Diploma)",
            "exams": ["JEE Main & Advanced", "BITSAT", "VITEEE / SRMJEEE / State CET"],
            "milestones": [
                ("CAD & Simulation", "Learn AutoCAD, SolidWorks, MATLAB, or Embedded C / PLC."),
                ("Lab & Hardware", "Build robotics, IoT, or structural prototypes in college competitions."),
                ("Industrial Training", "Complete plant/site internships in manufacturing, EV, or infra firms."),
            ],
        },
        "after_ug": {
            "stream": "Design / R&D / Plant Engineer · M.Tech / MS · PSU & Govt Engineering",
            "alt_path": "MBA in Operations / Supply Chain Management",
            "exams": ["GATE (ME/EE/EC/CE)", "IES / ESE", "SSC JE"],
            "milestones": [
                ("Domain Tools", "Master FEA/CFD, VLSI, Embedded Systems, or BIM depending on branch."),
                ("Certifications", "Earn Six Sigma, PMP, or EV/Robotics specialization certificates."),
                ("Career Launch", "Target Core R&D, Automotive/EV, Semiconductor, or Infrastructure roles."),
            ],
        },
        "core_skills": ["AutoCAD", "SolidWorks", "MATLAB", "Embedded C", "Circuit Design", "Quality Engineering"],
        "curriculum_modules": [
            {
                "step": "01",
                "title": "Computer-Aided Design (CAD) & 3D Modeling",
                "timeline": "Weeks 1–4",
                "level": "Engineering Design",
                "description": "Learn engineering drawing principles, 2D drafting in AutoCAD, and parametric 3D modeling in SolidWorks.",
                "topics_needed": [
                    "Orthographic & Isometric Projections, GD&T Dimensioning",
                    "Parametric 3D Part Modeling, Assembly, and Exploded Views",
                    "Bill of Materials (BOM) & Technical Manufacturing Drawings",
                ],
                "tools_required": ["AutoCAD", "SolidWorks / Fusion 360", "MATLAB"],
                "project_deliverable": "Model and assemble a complete mechanical gear-train system with manufacturing blueprints.",
                "youtube_tutorials": [
                    {
                        "title": "SolidWorks Tutorial for Beginners — Complete Course",
                        "channel": "freeCodeCamp",
                        "url": "https://www.youtube.com/watch?v=d_kLq7i1w7o",
                        "duration": "2.5 Hours",
                    },
                ],
            },
        ],
    },
}


def _generate_custom_curriculum(query: str) -> list[dict]:
    """Dynamically generate curriculum modules with curated YouTube links for any custom career goal."""
    q_clean = query.strip().title()
    q_url = quote_plus(f"{q_clean} full course tutorial")
    return [
        {
            "step": "01",
            "title": f"Foundations & Core Prerequisites for {q_clean}",
            "timeline": "Weeks 1–3",
            "level": "Prerequisite Mastery",
            "description": f"Master the foundational concepts, terminology, and setup required to start in {q_clean}.",
            "topics_needed": [
                f"Core principles and theory of {q_clean}",
                "Essential terminology, tools, and developer/professional environment setup",
                "Fundamental workflows, safety standards, and project best practices",
            ],
            "tools_required": ["Core IDE / Workstation Setup", "Git / GitHub", "Documentation Tools"],
            "project_deliverable": f"Initial starter project establishing the fundamentals of {q_clean}.",
            "youtube_tutorials": [
                {
                    "title": f"{q_clean} Full Course Tutorial for Beginners",
                    "channel": "YouTube Tutorial Search",
                    "url": f"https://www.youtube.com/results?search_query={q_url}",
                    "duration": "Curated Search",
                },
            ],
        },
        {
            "step": "02",
            "title": f"Core Technical Competencies & Applied Workflows",
            "timeline": "Weeks 4–7",
            "level": "Core Professional Skills",
            "description": f"Bridge theoretical knowledge into real-world applications and solve practical {q_clean} problems.",
            "topics_needed": [
                f"Standard tools and libraries used by professional {q_clean}s",
                "Data handling, pipeline construction, or workflow implementation",
                "Debugging, error handling, and performance considerations",
            ],
            "tools_required": ["Industry Standard Tooling", "Database / API Connectors"],
            "project_deliverable": f"Develop a standalone functional portfolio project demonstrating end-to-end {q_clean} workflows.",
            "youtube_tutorials": [
                {
                    "title": f"{q_clean} Project Tutorial from Scratch",
                    "channel": "YouTube Tutorial Search",
                    "url": f"https://www.youtube.com/results?search_query={quote_plus(q_clean + ' project from scratch')}",
                    "duration": "Hands-on",
                },
            ],
        },
        {
            "step": "03",
            "title": f"Production Architecture, Testing & Portfolio Delivery",
            "timeline": "Weeks 8–11",
            "level": "Job-Ready Specialization",
            "description": f"Prepare for industry hiring with deployed portfolio deliverables and interview prep for {q_clean}.",
            "topics_needed": [
                "Production deployment, testing, and continuous integration",
                "Security best practices and scalability considerations",
                "Technical interview questions, case studies, and resume alignment",
            ],
            "tools_required": ["Cloud / Production Hosting", "Testing Frameworks", "Portfolio Website"],
            "project_deliverable": f"Complete production-ready capstone project for {q_clean} with public code and documentation.",
            "youtube_tutorials": [
                {
                    "title": f"{q_clean} Interview Questions & Portfolio Prep",
                    "channel": "YouTube Tutorial Search",
                    "url": f"https://www.youtube.com/results?search_query={quote_plus(q_clean + ' interview questions roadmap')}",
                    "duration": "Career Prep",
                },
            ],
        },
    ]


def build_academic_career_pathway(stage: str = "after_12th", interest_key: str = "data", custom_goal: str = "") -> dict:
    """
    Build a rich, data-backed 10th / 12th / UG career roadmap for the chosen stage & interest,
    enriched with step-by-step curriculum modules, YouTube tutorials, CareerSurveyRecord & EscoOccupation matches.
    """
    if stage not in {s["key"] for s in ACADEMIC_STAGES}:
        stage = "after_12th"

    # Default to data if not specified
    if not interest_key or interest_key not in INTEREST_PATHWAYS:
        interest_key = "data"

    pathway = INTEREST_PATHWAYS[interest_key]
    stage_info = pathway[stage]
    stage_meta = next(s for s in ACADEMIC_STAGES if s["key"] == stage)

    # Use pathway curriculum or generate custom if user provided a specific search term
    if custom_goal.strip() and len(custom_goal.strip()) >= 3:
        curriculum = _generate_custom_curriculum(custom_goal.strip())
        hero_title = custom_goal.strip().title()
    else:
        curriculum = pathway.get("curriculum_modules", [])
        hero_title = pathway["label"]

    # Enrich with CareerSurveyRecord from DB
    q_filter = Q()
    terms = pathway["survey_terms"] + ([custom_goal.strip()] if custom_goal.strip() else [])
    for term in terms:
        if term:
            q_filter |= (
                Q(interests__icontains=term)
                | Q(career_category__icontains=term)
                | Q(job_title_normalized__icontains=term)
                | Q(ug_specialization__icontains=term)
            )
    survey_qs = CareerSurveyRecord.objects.filter(q_filter)
    ug_courses = list(
        survey_qs.exclude(ug_course="").values_list("ug_course", flat=True).distinct()[:6]
    )
    specializations = list(
        survey_qs.exclude(ug_specialization="").values_list("ug_specialization", flat=True).distinct()[:6]
    )
    certifications = list(
        survey_qs.exclude(certificate_course="").values_list("certificate_course", flat=True).distinct()[:6]
    )
    survey_jobs = list(
        survey_qs.exclude(job_title_normalized="").values_list("job_title_normalized", flat=True).distinct()[:8]
    )

    # Enrich with matching ESCO occupations
    esco_terms = (custom_goal.strip() or pathway["esco_query"]).split()[:4]
    esco_q = Q()
    for t in esco_terms:
        if len(t) >= 3:
            esco_q |= Q(preferred_label__icontains=t)
    esco_roles = []
    if esco_q:
        for occ in EscoOccupation.objects.filter(is_active=True).filter(esco_q)[:6]:
            skills = list(
                OccupationSkillRelation.objects
                .filter(occupation=occ, relation_type="essential")
                .values_list("skill__preferred_label", flat=True)[:5]
            )
            esco_roles.append({
                "title": occ.preferred_label,
                "slug": occ.slug,
                "isco_group": occ.isco_group,
                "description": (occ.description or "")[:150],
                "skills": skills,
            })

    # 5-step visual progression from selected stage to career
    progression = [
        {
            "step": "01",
            "title": stage_meta["label"],
            "detail": f"Starting point: {stage_meta['tagline']}",
        },
        {
            "step": "02",
            "title": "Recommended Stream / Degree",
            "detail": stage_info["stream"],
        },
        {
            "step": "03",
            "title": "Key Entrance Exams & Alternatives",
            "detail": f"Exams: {', '.join(stage_info['exams'])} · Alternative: {stage_info['alt_path']}",
        },
        {
            "step": "04",
            "title": "Must-Build Skills & Tools",
            "detail": ", ".join(pathway["core_skills"]) + (f" · Certs: {', '.join(certifications[:3])}" if certifications else ""),
        },
        {
            "step": "05",
            "title": "Target ESCO & Industry Roles",
            "detail": ", ".join([r["title"] for r in esco_roles[:4]] or survey_jobs[:4] or ["Specialized Industry Roles"]),
        },
    ]

    return {
        "stage": stage,
        "stage_meta": stage_meta,
        "interest_key": interest_key,
        "interest_label": pathway["label"],
        "interest_icon": pathway["icon"],
        "hero_title": hero_title,
        "hero_desc": pathway.get("hero_desc", ""),
        "stage_info": stage_info,
        "core_skills": pathway["core_skills"],
        "curriculum": curriculum,
        "progression": progression,
        "ug_courses": ug_courses,
        "specializations": specializations,
        "certifications": certifications,
        "survey_jobs": survey_jobs,
        "esco_roles": esco_roles,
        "custom_goal": custom_goal,
    }
