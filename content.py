from utilities import ExperienceItem, HeaderDetails, SectionList

ExperienceDetails: list[ExperienceItem] = [

    ExperienceItem(
        title="Data Analyst",
        company="Volvo Cars",
        yearStart=2023,
        yearEnd=None,
        description=(
            """
            Management and support for remote vehicle data collection instructions in vehicle fleet. Some of the tasks include:
            - Understanding the data collection needs from different teams and translating them into data collection instructions.
            - Monitoring and troubleshooting end-to-end the data collection process using complex queries and visualization tools.
            """
        )
    ),
    ExperienceItem(
        title="Global Graduate Programme - Data Science Track",
        company="Volvo Cars",
        yearStart=2021,
        yearEnd=2023,
        description=(
            """
            24-months career boosting program designed to develop our potential as future leaders. During this time I got the opportunity to work on the next assignments:
             - **Data Scientist - APAC Data and Analytics**:
                Investigating false positive Diagnostic Trouble Codes using Machine Learning techniques.
            """    
        )
    )
]

HeaderDetails = HeaderDetails(
    page_title="Digital CV",
    name="Karen Baca",
    description = "Data Scientist | Data Enthusiast",
    email="karen@bacawik.com",
    social_media={
        "LinkedIn": "https://linkedin.com/in/karenbaca",
        "GitHub": "https://github.com/KBACAM",
    }
)

QualificationDetails = SectionList(
    header="Qualifications",
    items=[
        "✔️ 2 Years supporting data-related academic projects as Research Engineer",
        "✔️ 4 Years experience extracting actionable insights from data in the automotive industry",
        "✔️ Strong hands on experience and knowledge in Python and SQL",
        "✔️ Good understanding of statistical principles and their respective applications",
        "✔️ Excellent team-player and displaying strong sense of initiative on tasks"
    ]
)

SkillsDetails = SectionList(
    header="Hard Skills",
    items=[
        "👩‍💻 Programming: Python (Scikit-learn, Pandas, PySpark), SQL, Go",
        "📊 Data Visualization: Plotly, Matplotlib, Seaborn, Power BI",
        "📚 Modeling: Regression, Survival Analysis, Clustering"
    ]
)

