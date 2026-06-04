job_data = {
    "text": [
        # Legitimate job postings (label: 0)
        "Software engineer needed with experience in Python and Django. Apply on company website. Remote work available. Health insurance provided.",
        "Senior Data Scientist position at Fortune 500 company. Requirements: PhD in Computer Science or related field, 5+ years experience with machine learning. Competitive salary and benefits.",
        "Marketing Manager position at established retail brand. 5+ years experience required. Skills: digital marketing, team leadership, budget management. Full benefits package.",
        "Frontend Developer - React.js Expert needed. 3+ years experience with modern JavaScript frameworks. Hybrid work model. Competitive salary + stock options.",
        "Product Manager for AI/ML products. MBA preferred. 4+ years in product management. Healthcare, 401k, annual bonus.",
        "DevOps Engineer - AWS, Kubernetes, CI/CD. 4+ years experience. Remote position. Comprehensive benefits package.",
        "UX Designer for fintech startup. 3+ years experience. Tools: Figma, Sketch. Portfolio required. Full benefits.",
        "Data Analyst position. Requires knowledge of SQL and Tableau. Hybrid work. Insurance and paid leave.",
        "HR Manager - 5+ years experience in tech industry. SHRM certification preferred. Full benefits package.",
        "Full Stack Developer - Node.js & React. 3+ years experience. Remote friendly. Health, dental, 401k.",
        "Business Intelligence Analyst at healthcare company. SQL, Power BI skills required. Hybrid role.",
        "Technical Project Manager - Agile certified. 5+ years experience. Healthcare and 401k benefits.",
        "Cloud Solutions Architect - AWS/Azure. 6+ years experience. Remote work. Competitive package.",
        "Systems Administrator - Windows/Linux. 4+ years experience. On-site role. Full benefits.",
        "Quality Assurance Engineer - Automation focus. 3+ years experience. Selenium, Python. Remote optional.",

        # Fake job postings (label: 1)
        "Work from home, earn $500 daily. No experience required. Just sign up! No benefits.",
        "Make $10,000/month working 2 hours/day! No skills needed. Sign up fee required.",
        "URGENT: Remote data entry job. $50/hour. No experience needed. Contact WhatsApp only.",
        "Earn big! No skills needed. Start today and become rich fast! Work from home.",
        "Easy work from home opportunity! $800/day guaranteed. No interview required!",
        "HIRING NOW: Make money online! No experience needed. $100 registration fee.",
        "Immediate start - Work from anywhere! $5000/week guaranteed. No skills required!",
        "Online job opportunity! Earn in dollars. No qualification needed. Small investment required.",
        "Quick money opportunity! Work 1 hour daily, earn $1000! Too good to be true!",
        "Home based typing job! $50 per page. No experience needed. Registration fee applies.",
        "SECRET REVEALED: How to make $1000 daily from home! Join now, limited spots!",
        "URGENT HIRING: Data entry operators. $45/hour. No experience. WhatsApp only.",
        "Get rich quick! Work from home opportunity. Guaranteed income. Small fee required.",
        "Amazing business opportunity! Be your own boss! Small investment needed.",
        "Make money while you sleep! Automated income system. One-time setup fee."
    ],
    "label": [
        # Legitimate jobs
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        # Fake jobs
        1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1
    ],
    "remote": [
        # Legitimate jobs
        1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1,
        # Fake jobs
        1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1
    ],
    "benefits": [
        # Legitimate jobs
        1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
        # Fake jobs
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    ],
    "salary_mentioned": [
        # Legitimate jobs
        0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        # Fake jobs
        1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 0
    ],
    "contact_info": [
        # Legitimate jobs (usually no suspicious contact)
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        # Fake jobs (many have WhatsApp or suspicious contacts)
        0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0
    ],
    "excessive_promises": [
        # Legitimate jobs
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        # Fake jobs
        1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1
    ],
    "experience_required": [
        # Legitimate jobs
        1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
        # Fake jobs
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    ],
    "investment_required": [
        # Legitimate jobs
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        # Fake jobs (many require registration fees)
        0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 1
    ]
}
