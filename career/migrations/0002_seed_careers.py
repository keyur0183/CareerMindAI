from django.db import migrations


CAREERS = [
    {
        "title": "Data Analyst",
        "slug": "data-analyst",
        "domain": "Data & Analytics",
        "summary": "Turn raw data into clear insights, dashboards, and recommendations that help teams make better decisions.",
        "required_skills": "SQL, Excel, Data Analysis, Statistics, Power BI, Communication",
        "interest_keywords": "analytics, data, business, reporting, research",
        "education_keywords": "statistics, mathematics, business, economics, computer science",
        "salary_range": "Varies by region and experience",
        "demand": "Growing",
        "roadmap": [
            {"title": "Build data foundations", "detail": "Practice spreadsheets, SQL, and descriptive statistics."},
            {"title": "Create a portfolio", "detail": "Analyze a public dataset and publish a dashboard with written findings."},
            {"title": "Practice business storytelling", "detail": "Explain assumptions, limitations, and recommendations clearly."},
        ],
        "learning_links": [
            {"title": "SQLBolt interactive lessons", "url": "https://sqlbolt.com/"},
            {"title": "Microsoft Learn: Power BI", "url": "https://learn.microsoft.com/training/powerplatform/power-bi/"},
        ],
    },
    {
        "title": "Machine Learning Engineer",
        "slug": "machine-learning-engineer",
        "domain": "AI & Data",
        "summary": "Develop and deploy machine-learning systems, from data preparation and evaluation to production monitoring.",
        "required_skills": "Python, SQL, Machine Learning, Statistics, scikit-learn, Docker",
        "interest_keywords": "ai, artificial intelligence, machine learning, data, research, automation",
        "education_keywords": "computer science, mathematics, statistics, engineering, data science",
        "salary_range": "Varies by region and experience",
        "demand": "High growth",
        "roadmap": [
            {"title": "Strengthen programming and math", "detail": "Use Python, linear algebra, probability, and statistics in small projects."},
            {"title": "Train and evaluate models", "detail": "Build reproducible classification and regression experiments."},
            {"title": "Deploy responsibly", "detail": "Serve a model, monitor quality, and document its limitations."},
        ],
        "learning_links": [
            {"title": "scikit-learn user guide", "url": "https://scikit-learn.org/stable/user_guide.html"},
            {"title": "Google Machine Learning Crash Course", "url": "https://developers.google.com/machine-learning/crash-course"},
        ],
    },
    {
        "title": "Software Developer",
        "slug": "software-developer",
        "domain": "Software Engineering",
        "summary": "Design, build, test, and maintain software products that solve real user and business problems.",
        "required_skills": "Python, JavaScript, Git, SQL, REST API, Problem Solving",
        "interest_keywords": "software, development, programming, web, apps, products, engineering",
        "education_keywords": "computer science, information technology, engineering, software",
        "salary_range": "Varies by region and experience",
        "demand": "High",
        "roadmap": [
            {"title": "Choose a development path", "detail": "Learn one language and the fundamentals of data structures and testing."},
            {"title": "Ship complete projects", "detail": "Build and deploy an application with a database and documented API."},
            {"title": "Prepare for team workflows", "detail": "Practice Git collaboration, code review, debugging, and technical interviews."},
        ],
        "learning_links": [
            {"title": "The Odin Project", "url": "https://www.theodinproject.com/"},
            {"title": "MDN Web Docs", "url": "https://developer.mozilla.org/"},
        ],
    },
    {
        "title": "Cybersecurity Analyst",
        "slug": "cybersecurity-analyst",
        "domain": "Cybersecurity",
        "summary": "Help organizations identify security risks, investigate alerts, and improve defensive controls.",
        "required_skills": "Networking, Linux, Cybersecurity, Python, Communication, Problem Solving",
        "interest_keywords": "security, cybersecurity, networks, defense, investigation, risk",
        "education_keywords": "computer science, information technology, networking, security",
        "salary_range": "Varies by region and experience",
        "demand": "Growing",
        "roadmap": [
            {"title": "Learn systems and networking", "detail": "Understand operating systems, TCP/IP, identity, and common security controls."},
            {"title": "Practice defensive analysis", "detail": "Use legal labs to review logs, triage alerts, and document incidents."},
            {"title": "Build security fundamentals", "detail": "Study threat modeling, vulnerability management, and responsible disclosure."},
        ],
        "learning_links": [
            {"title": "Cisco Networking Academy", "url": "https://www.netacad.com/"},
            {"title": "OWASP Top 10", "url": "https://owasp.org/www-project-top-ten/"},
        ],
    },
    {
        "title": "UX/UI Designer",
        "slug": "ux-ui-designer",
        "domain": "Product Design",
        "summary": "Research user needs and create accessible, intuitive interfaces through iteration and usability testing.",
        "required_skills": "Figma, UI Design, UX Research, Wireframing, Communication, Problem Solving",
        "interest_keywords": "design, user experience, visual, accessibility, research, products",
        "education_keywords": "design, psychology, human computer interaction, arts",
        "salary_range": "Varies by region and experience",
        "demand": "Growing",
        "roadmap": [
            {"title": "Learn design foundations", "detail": "Practice layout, typography, interaction patterns, and accessibility."},
            {"title": "Research and prototype", "detail": "Interview users, map tasks, then test low- and high-fidelity prototypes."},
            {"title": "Present case studies", "detail": "Show the problem, decisions, iterations, and outcomes in a portfolio."},
        ],
        "learning_links": [
            {"title": "Figma Learn", "url": "https://help.figma.com/hc/en-us/categories/360002051613-Learn-design"},
            {"title": "W3C accessibility resources", "url": "https://www.w3.org/WAI/fundamentals/"},
        ],
    },
    {
        "title": "Cloud & DevOps Engineer",
        "slug": "cloud-devops-engineer",
        "domain": "Cloud & Infrastructure",
        "summary": "Automate reliable software delivery and operate scalable cloud infrastructure and services.",
        "required_skills": "Linux, Docker, Kubernetes, AWS, Python, Networking",
        "interest_keywords": "cloud, infrastructure, automation, operations, reliability, devops",
        "education_keywords": "computer science, information technology, engineering, networking",
        "salary_range": "Varies by region and experience",
        "demand": "High",
        "roadmap": [
            {"title": "Learn Linux and networking", "detail": "Practice shell basics, DNS, HTTP, and system troubleshooting."},
            {"title": "Automate deployments", "detail": "Containerize an application and add a repeatable CI/CD workflow."},
            {"title": "Study cloud reliability", "detail": "Deploy a small service and measure availability, cost, and observability."},
        ],
        "learning_links": [
            {"title": "AWS Skill Builder", "url": "https://skillbuilder.aws/"},
            {"title": "Kubernetes basics", "url": "https://kubernetes.io/docs/tutorials/kubernetes-basics/"},
        ],
    },
    {
        "title": "Product Manager",
        "slug": "product-manager",
        "domain": "Product Management",
        "summary": "Align customer problems, product strategy, and cross-functional delivery to create measurable product value.",
        "required_skills": "Communication, Project Management, Data Analysis, Problem Solving, Writing",
        "interest_keywords": "product, strategy, customers, business, leadership, research",
        "education_keywords": "business, economics, engineering, design, computer science",
        "salary_range": "Varies by region and experience",
        "demand": "Strong",
        "roadmap": [
            {"title": "Understand customer problems", "detail": "Practice interviews, journey mapping, and evidence-based prioritization."},
            {"title": "Learn product fundamentals", "detail": "Write clear requirements and define outcomes and success metrics."},
            {"title": "Build product experience", "detail": "Lead a small project and communicate trade-offs and results."},
        ],
        "learning_links": [
            {"title": "Atlassian product management guide", "url": "https://www.atlassian.com/agile/product-management"},
        ],
    },
    {
        "title": "Digital Marketing Analyst",
        "slug": "digital-marketing-analyst",
        "domain": "Marketing & Analytics",
        "summary": "Measure digital campaigns and use audience and channel data to improve marketing performance.",
        "required_skills": "Data Analysis, Excel, Communication, Writing, Statistics, Power BI",
        "interest_keywords": "marketing, content, audience, campaigns, analytics, business",
        "education_keywords": "marketing, business, communications, statistics, economics",
        "salary_range": "Varies by region and experience",
        "demand": "Growing",
        "roadmap": [
            {"title": "Learn channel fundamentals", "detail": "Study search, social, email, and campaign measurement."},
            {"title": "Practice analytics", "detail": "Build a dashboard that connects campaign activity to clear outcomes."},
            {"title": "Create a portfolio", "detail": "Document an experiment, the data, limitations, and next actions."},
        ],
        "learning_links": [
            {"title": "Google Skillshop", "url": "https://skillshop.withgoogle.com/"},
        ],
    },
]


def seed_careers(apps, schema_editor):
    Career = apps.get_model("career", "Career")
    for career in CAREERS:
        Career.objects.update_or_create(slug=career["slug"], defaults=career)


def remove_seed_careers(apps, schema_editor):
    Career = apps.get_model("career", "Career")
    Career.objects.filter(slug__in=[career["slug"] for career in CAREERS]).delete()


class Migration(migrations.Migration):
    dependencies = [("career", "0001_initial")]
    operations = [migrations.RunPython(seed_careers, remove_seed_careers)]
