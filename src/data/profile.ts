// Everything about George that isn't a blog post or a project.
// Pages read from here, so editing the site's copy never means touching markup.

export const profile = {
  name: "George Lindley",
  role: "AI Solutions Consultant",
  location: "Riyadh, KSA",
  email: "george.j.lindley@gmail.com",
  cv: "/files/george_lindley_cv_ai_solutions_consultant_2026.pdf",
  description:
    "I build GenAI and analytics products for education, workforce planning and institutional decision-making.",
  social: [
    { label: "LinkedIn", href: "https://www.linkedin.com/in/georgelindley/", icon: "linkedin" },
    { label: "GitHub", href: "https://github.com/george-lindley", icon: "github" },
    { label: "X (Twitter)", href: "https://twitter.com/georgelindley_", icon: "x" },
  ],
} as const;

export const about = {
  kicker: "GenAI Products",
  intro: [
    "I build GenAI and analytics products for education, workforce planning and institutional decision-making.",
    "Based in Riyadh. 10 years in education, now in AI product and analytics. Current projects include:",
  ],
  current: [
    {
      name: "A Neural Network for Finding Tenders",
      href: "/project/saudi-tender-intelligence/",
      text: "an AI project: a two-tower neural network that ranks new Saudi government tenders for each supplier, measured experiment by experiment against simple baselines. Its shortlists inform my work at Pearson.",
    },
    {
      name: "Business Intelligence from Public Tenders",
      href: "/project/saudi-bid-intelligence/",
      text: "data analytics from my MSc research at Aston: what five years of Saudi award data (63,000 tenders) can and can't tell a supplier about competition and price before it bids.",
    },
    {
      name: "Causal Blocks",
      href: "/project/causal-blocks-interactive-causal-inference/",
      text: "a game that teaches causal inference from age 12, from my belief that children need human skills for an uncertain future, and telling cause from coincidence matters more as AI writes more of the answers.",
    },
    {
      name: "Regulated Plants Database",
      href: "/project/invasive-plants-geospatial-analytics/",
      text: "a public reference database of regulated invasive plants, published with United Nations University (UNU-INWEH) and UC Davis. My analytics and development skills, put to a not-for-profit cause.",
    },
  ],
} as const;

export const resume = {
  headline: "AI Solutions Consultant",
  summary: "GenAI and analytics products for education and workforce planning.",
  experience: [
    {
      period: "2017 - Present",
      title: "Pearson: across all roles",
      org: "Pearson Middle East",
      points: [
        "KSA revenue grew 18% a year from 2018 to 2024, helped by Academic Progress, a regional title I championed.",
        "Build the case for regional editions where KSA needs more than a global title: market research, forecasts and the pitch to senior management, then the local guidelines, USP, sales strategy and distribution.",
      ],
    },
    {
      period: "2021 - Present",
      title: "Regional Commercial Lead, KSA and Bahrain",
      org: "Pearson Middle East",
      points: [
        "Lead commercial and growth strategy for KSA and Bahrain; have managed an account manager since 2022.",
        "Led a pivot to a schools strategy: championed 3 new titles for the most lucrative segments (2 in 2027, 1 in 2028), with a new bundled-solutions offer.",
        "Surface the 2–3 Arabic-language education tenders a month worth acting on, with a neural-network recommender I built.",
        "Inform how we read competition and pricing before bidding, with my MSc analysis of five years of Saudi award data.",
        "Act as solutions consultant in university technical decisions, such as LTI integration versus batch registration for digital learning platforms.",
        "Translate institutional and workforce needs into product positioning, pricing and go-to-market decisions with senior commercial, academic and product stakeholders.",
      ],
    },
    {
      period: "2019 - 2021",
      title: "Learning Consultant",
      org: "Pearson Middle East",
      points: [
        "Championed Academic Progress from market research to launch: institutional data, focus groups, forecasts, local guidelines and USP. It became Pearson's #1 English course in Africa, the Middle East and Turkey, 2020–2025.",
        "Led its expansion beyond KSA, into Qatar, Kuwait and the UAE.",
        "Advised regional universities on English programmes and learning outcomes, and led digital learning platform rollouts through adoption and change management.",
      ],
    },
    {
      period: "2017 - 2019",
      title: "Sales Manager",
      org: "Pearson Saudi Arabia",
      points: [
        "Ran regional sales operations: revenue forecasting, territory planning and account strategy.",
        "Grew a regional product line to USD 7M in sales and market leadership in the region.",
        "Used market analysis and competitive intelligence to shape product selection and sales training.",
      ],
    },
    {
      period: "2016 - 2017",
      title: "Language Teacher / EdTech Contributor",
      org: "King Saud University",
      points: [
        "Taught academic English to preparatory-year students, and built interactive content, assessments and digital exam-preparation workflows.",
      ],
    },
  ],
  education: [
    {
      period: "2025 - Present",
      title: "MSc - Business Analytics",
      org: "Aston University",
      points: [
        "Dissertation: Business Intelligence from Public Tenders, testing whether national procurement award data can support supplier bid decisions, and where the limits of that intelligence lie.",
      ],
    },
    {
      period: "2026",
      title: "Practical Deep Learning for Coders",
      org: "fast.ai (online)",
      points: [
        "Training and fine-tuning deep learning models with PyTorch and fastai, including collaborative filtering for recommender systems.",
      ],
    },
    {
      period: "2023",
      title: "CS50x: Introduction to Computer Science",
      org: "Harvard University (online)",
      points: [
        "Foundations in programming and computer science; completed 2023.",
      ],
    },
    {
      period: "2021",
      title: "Sales Training: PASS and iSell (Sales Academy)",
      org: "Pearson Education",
      points: [
        "Solution selling and customer engagement, then consultative selling and strategic account management.",
      ],
    },
    {
      period: "2010 - 2011",
      title: "MA - International Relations",
      org: "University of Warwick",
      points: [
        "Modules in International Relations Theory, EU and the World, and Democracy and Development.",
      ],
    },
    {
      period: "2006 - 2009",
      title: "BSc - Modern Languages",
      org: "Aston University",
      points: [
        "Modules in Teaching English as a Foreign Language, Language Pedagogy and Linguistics",
      ],
    },
  ],
  languages: [
    { name: "English", level: "Native" },
    { name: "Spanish", level: "C1" },
    { name: "French", level: "C1" },
    { name: "Arabic", level: "Learning" },
  ],
  skills: [
    {
      title: "AI and Analytics",
      items: [
        { name: "Vector Search and Retrieval", value: 90 },
        { name: "Recommender Systems / Neural Ranking", value: 70 },
        { name: "GenAI Workflow Design", value: 70 },
        { name: "Python / SQL Analytics", value: 80 },
        { name: "Data Visualisation and Dashboards", value: 80 },
        { name: "Git / Version Control", value: 70 },
      ],
    },
    {
      title: "Strategic Capabilities",
      items: [
        { name: "Education & Workforce Strategy", value: 90 },
        { name: "Institutional Partnerships", value: 90 },
        { name: "Market & Growth Strategy", value: 90 },
        { name: "Commercial & CRM Analytics", value: 90 },
        { name: "Stakeholder Implementation", value: 80 },
      ],
    },
  ],
};
