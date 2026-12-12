// All public-facing content for the site lives here.
// Anything in this file is visible to anyone who visits billycummings.com,
// so keep it to what you're comfortable having on the open web.

export interface Role {
  title: string;
  subtitle?: string;
  company: string;
  start: string;
  end: string;
  current?: boolean;
  highlights: string[];
}

export interface Education {
  degree: string;
  school: string;
  year: string;
  note?: string;
}

const currentTitle = "Network Operations Analyst";
const currentSubtitle = "Reporting, Analysis & Automation";

export const profile = {
  name: "Bill Cummings",
  headline: `${currentTitle} — ${currentSubtitle}`,
  linkedin: "https://www.linkedin.com/in/bill-cummings-jr-b915b2203",

  greeting: "Hey, I’m Bill.",
  intro: "I’m into computers, AI, and figuring out how things work.",
  destinations: [
    { label: "About me", href: "#about" },
    { label: "My work", href: "#experience" },
  ],

  about: [
    "I’m a network operations analyst at i3 Broadband. I like figuring out how things work, especially computers and AI.",
    "I studied Information Systems & Technology at the University of Missouri–St. Louis. Since then, I’ve kept learning on my own, mostly about networking, databases, data analysis, and web development.",
  ],

  experience: [
    {
      title: currentTitle,
      subtitle: currentSubtitle,
      company: "i3 Broadband",
      start: "2025",
      end: "Present",
      current: true,
      highlights: [
        "Produce recurring network operations and incident reporting for leadership and cross-team follow-up.",
        "Analyze alarm, ticket, and outage data to surface trends and recurring drivers affecting reliability.",
        "Maintain KPI reporting in Power BI, including data validation and consistency checks.",
        "Build Power Automate workflows that send internal NOC notifications in a consistent format.",
        "Write knowledge articles, process documentation, and training material for NOC processes.",
        "Supported network change management by creating change records and coordinating planned-maintenance communications.",
      ],
    },
    {
      title: "Technical Analyst",
      company: "Lorilee Realty",
      start: "2023",
      end: "2025",
      highlights: [],
    },
    {
      title: "Network Operations Analyst",
      company: "Charter Communications",
      start: "2022",
      end: "2022",
      highlights: [
        "Analyzed network alarm data to find correlation patterns and reduce alarm noise.",
        "Presented process-improvement recommendations to senior network operations leadership.",
      ],
    },
  ] satisfies Role[],

  education: [
    {
      degree: "B.S., Information Systems & Technology",
      school: "University of Missouri–St. Louis",
      year: "2022",
      note: "Dean's List",
    },
  ] satisfies Education[],

  skills: [
    "Operations reporting",
    "KPI analysis",
    "Power BI",
    "Excel",
    "Incident & trend analysis",
    "Root cause analysis",
    "Process documentation",
    "Networking fundamentals",
  ],
};
