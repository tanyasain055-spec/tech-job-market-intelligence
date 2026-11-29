
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="Job Market Intelligence",
    page_icon="📊",
    layout="wide"
)

# Title
st.markdown("""
<div style="padding: 20px 0 25px 0;">
    <p style="
        color: #38BDF8;
        font-size: 13px;
        font-weight: 700;
        letter-spacing: 3px;
        margin-bottom: 8px;">
        INDIA · TECHNOLOGY · DATA INTELLIGENCE
    </p>
    <h1 style="
        font-size: 38px;
        font-weight: 800;
        color: #F1F5F9;
        margin: 0;">
        Tech Job Market <span style="color:#38BDF8;">Intelligence</span>
    </h1>
    <p style="
        color: #94A3B8;
        font-size: 16px;
        margin-top: 10px;">
        Explore technology skill demand, salary trends and market insights.
    </p>
</div>
""", unsafe_allow_html=True)


# Load datasets

@st.cache_data
def load_data():
    skills = pd.read_csv("skills-demand-india.csv")

    salaries = pd.read_csv(
        "tech-salaries-stated-india.csv",
        header=None,
        names=[
            "group_type",
            "group",
            "stated_salaries",
            "lower_quartile_lpa",
            "median_lpa",
            "upper_quartile_lpa",
            "as_of",
            "window_days",
            "attribution"
        ]
    )

    return skills, salaries

skills_df, salary_df = load_data()
st.divider()
st.header("Data Quality Check")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Skill Records",
    len(skills_df)
)

col2.metric(
    "Salary Records",
    len(salary_df)
)

col3.metric(
    "Missing Values",
    int(skills_df.isnull().sum().sum() + salary_df.isnull().sum().sum())
)

st.subheader("Dataset Structure")

with st.expander("View Skills Dataset"):
    st.dataframe(skills_df.head())

with st.expander("View Salary Dataset"):
    st.dataframe(salary_df.head())
st.subheader("Missing Values by Column")

col1, col2 = st.columns(2)

with col1:
    st.write("**Skills Dataset**")
    missing_skills = skills_df.isnull().sum()
    st.dataframe(
        missing_skills[missing_skills > 0].rename("Missing Count")
    )

with col2:
    st.write("**Salary Dataset**")
    missing_salary = salary_df.isnull().sum()
    st.dataframe(
        missing_salary[missing_salary > 0].rename("Missing Count")
    )
st.subheader("Duplicate Records Check")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Duplicate Skill Records",
        int(skills_df.duplicated().sum())
    )

with col2:
    st.metric(
        "Duplicate Salary Records",
        int(salary_df.duplicated().sum())
    )
st.subheader("Skill-Salary Matching Check")

salary_skills = salary_df[
    salary_df["group_type"] == "skill"
].copy()

matched_skills = skills_df[
    skills_df["skill"].isin(salary_skills["group"])
]

col1, col2, col3 = st.columns(3)

col1.metric("Total Skills", len(skills_df))
col2.metric("Matched Skills", len(matched_skills))
col3.metric(
    "Unmatched Skills",
    len(skills_df) - len(matched_skills)
)
st.caption(
    "Salary analysis covers only 15 matched skills out of 76 tracked skills. "
    "The remaining skills do not have skill-specific salary records "
    "in this dataset."
)
st.subheader("Salary Sample Size Analysis")

salary_sample = salary_skills[
    ["group", "stated_salaries", "median_lpa"]
].copy()

salary_sample = salary_sample.sort_values(
    by="stated_salaries",
    ascending=False
)

st.dataframe(
    salary_sample.rename(columns={
        "group": "Skill",
        "stated_salaries": "Salary Records",
        "median_lpa": "Median Salary (LPA)"
    }),
    width="stretch"
)        
# Key metrics
col1, col2, col3 = st.columns(3)

col1.metric("Skills Tracked", len(skills_df))
col2.metric(
    "Active Job-skill Associations",
    f"{skills_df['active_jobs'].sum():,}"
)
col3.metric("Salary Records", len(salary_df))

st.divider()

# Top skills
st.subheader("Top 10 In-Demand Skills")


top_skills = skills_df.sort_values(
    "active_jobs",
    ascending=False
).head(10)

fig, ax = plt.subplots(figsize=(10, 5))

fig.patch.set_facecolor("#0B1120")
ax.set_facecolor("#172238")

bars = ax.barh(
    top_skills["skill"][::-1],
    top_skills["active_jobs"][::-1],
    color="#38BDF8",
    height=0.65
)

ax.set_xlabel("Active Jobs", color="#CBD5E1", fontsize=11)
ax.set_title(
    "Top 10 Skills by Job Demand",
    color="#F1F5F9",
    fontsize=15,
    fontweight="bold",
    pad=15
)

ax.tick_params(axis="x", colors="#CBD5E1")
ax.tick_params(axis="y", colors="#E2E8F0")

ax.spines["bottom"].set_color("#475569")
ax.spines["left"].set_color("#475569")
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.grid(axis="x", alpha=0.15, color="white")
ax.set_axisbelow(True)

for bar in bars:
    width = bar.get_width()
    ax.text(
        width,
        bar.get_y() + bar.get_height()/2,
        f" {width:,.0f}",
        va="center",
        color="#F1F5F9",
        fontsize=9
    )

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)


# Salary analysis
st.subheader("Salary Analysis")

salary_display = salary_skills[
    ["group", "median_lpa", "stated_salaries"]
].sort_values("median_lpa", ascending=False).copy()

salary_display.columns = [
    "Technology Skill",
    "Median Salary (LPA)",
    "Salary Sample Size"
]

st.dataframe(
    salary_display,
    width="stretch",
    hide_index=True,
    column_config={
        "Technology Skill": st.column_config.TextColumn(
            "Technology Skill"
        ),
        "Median Salary (LPA)": st.column_config.NumberColumn(
            "Median Salary (LPA)",
            format="₹%.1f"
        ),
        "Salary Sample Size": st.column_config.NumberColumn(
            "Salary Sample Size",
            format="%d"
        )
    }
)

# --------------------------------
# SKILL INTELLIGENCE ANALYSIS
# --------------------------------

st.divider()

st.header("Skill Intelligence Analysis")

# Merge demand and salary datasets
merged_df = pd.merge(
    skills_df,
    salary_skills,
    left_on="skill",
    right_on="group",
    how="inner"
)

# Calculate percentile scores
merged_df["demand_score"] = (
    merged_df["active_jobs"].rank(pct=True) * 100
)

merged_df["salary_score"] = (
    merged_df["median_lpa"].rank(pct=True) * 100
)

# Combined intelligence score
merged_df["intelligence_score"] = (
    merged_df["demand_score"] +
    merged_df["salary_score"]
) / 2

# Classify skills
def classify_skill(row):
    high_demand = row["demand_score"] >= 50
    high_salary = row["salary_score"] >= 50

    if high_demand and high_salary:
        return "High Demand + High Salary"
    elif high_demand:
        return "High Demand + Lower Salary"
    elif high_salary:
        return "Lower Demand + High Salary"
    else:
        return "Lower Demand + Lower Salary"

merged_df["skill_category"] = merged_df.apply(
    classify_skill,
    axis=1
)

# Display ranking
intelligence_df = merged_df.sort_values(
    "intelligence_score",
    ascending=False
)


st.subheader("Skill Intelligence Ranking")

col1, col2 = st.columns(2)

with col1:
    selected_category = st.selectbox(
        "Filter by skill category",
        ["All"] + sorted(merged_df["skill_category"].unique())
    )

with col2:
    sort_option = st.selectbox(
        "Sort skills by",
        [
            "Intelligence Score",
            "Demand Score",
            "Salary Score",
            "Active Jobs",
            "Median Salary"
        ]
    )

filtered_df = intelligence_df.copy()

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["skill_category"] == selected_category
    ]

sort_columns = {
    "Intelligence Score": "intelligence_score",
    "Demand Score": "demand_score",
    "Salary Score": "salary_score",
    "Active Jobs": "active_jobs",
    "Median Salary": "median_lpa"
}

filtered_df = filtered_df.sort_values(
    by=sort_columns[sort_option],
    ascending=False
)


display_df = filtered_df[
    [
        "skill",
        "active_jobs",
        "median_lpa",
        "demand_score",
        "salary_score",
        "intelligence_score",
        "skill_category"
    ]
].copy()

display_df.columns = [
    "Technology Skill",
    "Active Jobs",
    "Median Salary (LPA)",
    "Demand Score",
    "Salary Score",
    "Intelligence Score",
    "Skill Category"
]

st.dataframe(
    display_df,
    width="stretch",
    hide_index=True,
    column_config={
        "Technology Skill": st.column_config.TextColumn(
            "Technology Skill"
        ),
        "Active Jobs": st.column_config.NumberColumn(
            "Active Jobs",
            format="%d"
        ),
        "Median Salary (LPA)": st.column_config.NumberColumn(
            "Median Salary (LPA)",
            format="₹%.1f"
        ),
        "Demand Score": st.column_config.NumberColumn(
            "Demand Score",
            format="%.1f"
        ),
        "Salary Score": st.column_config.NumberColumn(
            "Salary Score",
            format="%.1f"
        ),
        "Intelligence Score": st.column_config.NumberColumn(
            "Intelligence Score",
            format="%.1f"
        ),
        "Skill Category": st.column_config.TextColumn(
            "Skill Category"
        )
    }
)

st.caption(f"Showing {len(filtered_df)} skills")

# Category distribution
st.subheader("Skill Categories")


category_counts = merged_df["skill_category"].value_counts()

fig, ax = plt.subplots(figsize=(10, 5))

fig.patch.set_facecolor("#0B1120")
ax.set_facecolor("#172238")

category_colors = {
    "High Demand + High Salary": "#22C55E",
    "High Demand + Lower Salary": "#38BDF8",
    "Lower Demand + High Salary": "#A78BFA",
    "Lower Demand + Lower Salary": "#F59E0B"
}

bars = ax.barh(
    category_counts.index[::-1],
    category_counts.values[::-1],
    color=[
        category_colors.get(category, "#38BDF8")
        for category in category_counts.index[::-1]
    ],
    height=0.6
)

ax.set_title(
    "Skills by Market Category",
    color="#F1F5F9",
    fontsize=15,
    fontweight="bold",
    pad=15
)

ax.set_xlabel("Number of Skills", color="#CBD5E1")
ax.tick_params(axis="x", colors="#CBD5E1")
ax.tick_params(axis="y", colors="#E2E8F0")

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#475569")
ax.spines["bottom"].set_color("#475569")

ax.grid(axis="x", alpha=0.15, color="white")
ax.set_axisbelow(True)

for bar in bars:
    ax.text(
        bar.get_width() + 0.05,
        bar.get_y() + bar.get_height()/2,
        f"{int(bar.get_width())}",
        va="center",
        color="#F1F5F9"
    )

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.divider()

st.divider()
st.header("Key Market Insights")

highest_demand = merged_df.loc[merged_df["active_jobs"].idxmax()]
highest_salary = merged_df.loc[merged_df["median_lpa"].idxmax()]
lowest_demand = merged_df.loc[merged_df["active_jobs"].idxmin()]

high_both = merged_df[
    merged_df["skill_category"] == "High Demand + High Salary"
]

st.markdown("""
<style>
.insight-card {
    background: linear-gradient(135deg, #172238, #202F49);
    border: 1px solid #334B6E;
    border-radius: 14px;
    padding: 20px;
    min-height: 135px;
    margin-bottom: 15px;
}
.insight-label {
    color: #A5B4CC;
    font-size: 13px;
    font-weight: 600;
}
.insight-value {
    font-size: 25px;
    font-weight: 800;
    margin-top: 10px;
}
.insight-detail {
    color: #94A3B8;
    font-size: 13px;
    margin-top: 5px;
}
</style>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-label">HIGHEST DEMAND SKILL</div>
        <div class="insight-value" style="color:#38BDF8;">
            {highest_demand['skill']}
        </div>
        <div class="insight-detail">
            {highest_demand['active_jobs']:,} active jobs
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-label">LOWEST DEMAND SKILL</div>
        <div class="insight-value" style="color:#F59E0B;">
            {lowest_demand['skill']}
        </div>
        <div class="insight-detail">
            {lowest_demand['active_jobs']:,} active jobs
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-label">HIGHEST MEDIAN SALARY</div>
        <div class="insight-value" style="color:#A78BFA;">
            {highest_salary['skill']}
        </div>
        <div class="insight-detail">
            ₹{highest_salary['median_lpa']} LPA
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-label">HIGH DEMAND + HIGH SALARY</div>
        <div class="insight-value" style="color:#22C55E;">
            {len(high_both)} Skills
        </div>
        <div class="insight-detail">
            Skills performing above both 50-point thresholds
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("#### High Demand + High Salary Skills")

st.write(", ".join(high_both["skill"].tolist()))

# --------------------------------
# INTERACTIVE SKILL EXPLORER
# --------------------------------

st.divider()

st.header("Explore Individual Skills")

st.markdown("""
<p style="color:#94A3B8; font-size:14px; margin-top:-10px;">
Select a technology skill to explore its job demand, salary and market position.
</p>
""", unsafe_allow_html=True)

selected_skill = st.selectbox(
    "Choose a technology skill",
    sorted(merged_df["skill"].unique())
)

skill_data = merged_df[
    merged_df["skill"] == selected_skill
].iloc[0]

# Skill metrics
st.markdown(f"""
<div style="
    background:linear-gradient(135deg, #172238, #202F49);
    border:1px solid #334B6E;
    border-radius:14px;
    padding:20px;
    margin:10px 0 18px 0;
">
    <div style="
        color:#38BDF8;
        font-size:12px;
        font-weight:700;
        letter-spacing:2px;
    ">
        SELECTED TECHNOLOGY
    </div>
    <div style="
        color:#F1F5F9;
        font-size:27px;
        font-weight:800;
        margin-top:6px;
    ">
        {selected_skill}
    </div>
    <div style="
        color:#A5B4CC;
        font-size:13px;
        margin-top:5px;
    ">
        {skill_data['skill_category']}
    </div>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Active Jobs",
        f"{skill_data['active_jobs']:,}"
    )

with col2:
    st.metric(
        "Median Salary",
        f"₹{skill_data['median_lpa']:.1f} LPA"
    )

with col3:
    st.metric(
        "Intelligence Score",
        f"{skill_data['intelligence_score']:.1f}/100"
    )

st.markdown(f"""
<div style="
    background:#172238;
    border:1px solid #334B6E;
    border-radius:10px;
    padding:15px 18px;
    margin-top:10px;
">
    <span style="color:#A5B4CC; font-size:13px;">
        SHARE OF TECH JOBS
    </span>
    <div style="
        color:#38BDF8;
        font-size:22px;
        font-weight:700;
        margin-top:5px;
    ">
        {skill_data['share_of_tech_jobs_pct']}%
    </div>
</div>
""", unsafe_allow_html=True)
st.divider()

# --------------------------------
# SALARY VS DEMAND QUADRANT ANALYSIS
# --------------------------------

st.divider()
st.header("Salary vs Demand Quadrant Analysis")

st.markdown("""
<p style="color:#94A3B8; font-size:14px;">
Understand how technology skills compare across relative job demand and salary.
</p>
""", unsafe_allow_html=True)

fig, ax = plt.subplots(figsize=(11, 7))

fig.patch.set_facecolor("#0B1120")
ax.set_facecolor("#172238")

category_colors = {
    "High Demand + High Salary": "#22C55E",
    "High Demand + Lower Salary": "#38BDF8",
    "Lower Demand + High Salary": "#A78BFA",
    "Lower Demand + Lower Salary": "#F59E0B"
}

categories = merged_df["skill_category"].unique()

for category in categories:
    category_df = merged_df[
        merged_df["skill_category"] == category
    ]

    ax.scatter(
        category_df["demand_score"],
        category_df["salary_score"],
        label=category,
        color=category_colors.get(category, "#38BDF8"),
        s=100,
        alpha=0.85,
        edgecolors="#F1F5F9",
        linewidths=0.4
    )

for _, row in merged_df.iterrows():
    ax.annotate(
        row["skill"],
        (row["demand_score"], row["salary_score"]),
        fontsize=7,
        color="#E2E8F0",
        xytext=(4, 4),
        textcoords="offset points"
    )

ax.axvline(50, color="#94A3B8", linestyle="--", alpha=0.6)
ax.axhline(50, color="#94A3B8", linestyle="--", alpha=0.6)

ax.set_xlabel("Demand Score", color="#CBD5E1", fontsize=11)
ax.set_ylabel("Salary Score", color="#CBD5E1", fontsize=11)

ax.set_title(
    "Technology Skill Market Positioning",
    color="#F1F5F9",
    fontsize=15,
    fontweight="bold",
    pad=18
)

ax.tick_params(colors="#CBD5E1")
ax.set_xlim(-5, 105)
ax.set_ylim(-5, 105)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#475569")
ax.spines["bottom"].set_color("#475569")

ax.grid(alpha=0.15, color="white")
ax.set_axisbelow(True)

ax.legend(
    fontsize=8,
    facecolor="#172238",
    edgecolor="#475569",
    labelcolor="#F1F5F9",
    loc="best"
)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.caption(
    "Skills are grouped using relative demand and salary percentile scores. "
    "The 50-point lines divide the four categories."
)


# --------------------------------
# GOOGLE COLAB ANALYSIS REPORT
# --------------------------------

st.divider()
st.header("Google Colab Analysis Report")

colab_report = pd.read_csv("skill_intelligence_report.csv")

st.markdown("""
<p style="color:#94A3B8; font-size:14px;">
Explore the detailed analysis generated in Google Colab.
</p>
""", unsafe_allow_html=True)

st.dataframe(
    colab_report,
    width="stretch",
    hide_index=True
)

st.download_button(
    "Download Colab Analysis Report",
    data=colab_report.to_csv(index=False),
    file_name="skill_intelligence_report.csv",
    mime="text/csv"
)

st.caption(
    "Dataset snapshot: 18 October 2026 | "
    "Source: Jobspiq India | "
    "Data represents a snapshot, not live job-market information."
)


# --------------------------------
# METHODOLOGY & LIMITATIONS
# --------------------------------

st.divider()
st.header("Methodology & Limitations")

st.markdown("""
<style>
.method-card {
    background: linear-gradient(135deg, #172238, #202F49);
    border: 1px solid #334B6E;
    border-radius: 12px;
    padding: 17px 19px;
    margin-bottom: 12px;
}
.method-title {
    color: #38BDF8;
    font-size: 15px;
    font-weight: 700;
    margin-bottom: 7px;
}
.method-text {
    color: #CBD5E1;
    font-size: 13px;
    line-height: 1.6;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="method-card">
    <div class="method-title">01 · Demand Score</div>
    <div class="method-text">
        Skills are ranked by active job counts. Percentile ranking
        converts these values into scores ranging from 0 to 100.
    </div>
</div>

<div class="method-card">
    <div class="method-title">02 · Salary Score</div>
    <div class="method-text">
        Skills are ranked by their median stated salary (LPA).
        Percentile ranking converts salary values into scores
        ranging from 0 to 100.
    </div>
</div>

<div class="method-card">
    <div class="method-title">03 · Intelligence Score</div>
    <div class="method-text">
        Intelligence Score = (Demand Score + Salary Score) / 2.
        Both dimensions receive equal weight.
    </div>
</div>

<div class="method-card">
    <div class="method-title">04 · Skill Classification</div>
    <div class="method-text">
        Skills are classified into four categories using 50
        as the threshold for both demand and salary scores.
    </div>
</div>
""", unsafe_allow_html=True)

st.subheader("Data Limitations")

limitations = [
    "Dataset is a snapshot dated 18 October 2026, not live market data.",
    "Salary figures represent disclosed salary information only.",
    "Salary sample sizes vary across skills and may be limited.",
    "Percentile scores are relative to the matched skills in this dataset.",
    "The intelligence score is an exploratory ranking, not a prediction of future salaries or job opportunities.",
    "Job counts across different skills may overlap."
]

for item in limitations:
    st.markdown(
        f"""
        <div style="
            background:#172238;
            border-left:3px solid #F59E0B;
            padding:10px 14px;
            margin-bottom:8px;
            border-radius:5px;
            color:#CBD5E1;
            font-size:13px;
        ">
            {item}
        </div>
        """,
        unsafe_allow_html=True
    )
