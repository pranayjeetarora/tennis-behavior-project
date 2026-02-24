#  Behavioral Differences Between Tournament and Non-Tournament Tennis Athletes

##  Project Overview

This project analyzes behavioral and performance differences between two
groups of tennis athletes:

-   Tournament Players -- Athletes who regularly compete in tournaments\
-   Non-Tournament Players -- Athletes who train but do not compete

All athletes receive 1-on-1 coaching under the same instructor,
controlling for coaching variability and training structure.

The purpose of this study is to examine how competitive exposure
influences:

-   Emotional stability
-   Confidence levels
-   Performance consistency
-   Recovery after mistakes
-   Skill progression trends

This project combines sports psychology, behavioral science, and data
analytics.

------------------------------------------------------------------------

##  Research Question

How does regular tournament participation affect behavioral and
performance trends in developing tennis athletes?

------------------------------------------------------------------------

##  Study Design

### Controlled Variables

-   Same coach
-   Similar training structure
-   Comparable age range
-   Consistent practice frequency

### Independent Variable

-   tournament_player
    -   1 = Yes
    -   0 = No

### Dependent Variables

-   Emotional stability score
-   Confidence level
-   Focus rating
-   Response after losing streak
-   Performance metrics (serve %, errors, etc.)

------------------------------------------------------------------------

## Dataset Structure

Each row represents one observed session (practice or match).

### Columns

athlete_id\
tournament_player\
session_date\
session_type\
first_serve_percentage\
unforced_errors\
winners\
double_faults\
break_point_success_rate\
body_language_score\
emotional_stability_score\
confidence_level\
response_after_losing_streak\
focus_rating\
coach_performance_score

------------------------------------------------------------------------

##  Project Structure

tennis_behavior_comparison/ │ ├── data/ │ ├── raw_data.csv │ ├──
cleaned_data.csv │ ├── notebooks/ │ ├── eda.ipynb │ ├──
group_comparison.ipynb │ ├── modeling.ipynb │ ├── src/ │ ├──
preprocess.py │ ├── feature_engineering.py │ ├── statistical_tests.py │
├── visualization.py │ ├── outputs/ │ ├── charts/ │ ├──
statistical_results/ │ ├── requirements.txt └── README.md

------------------------------------------------------------------------

##  Statistical Analysis

This project includes:

-   Exploratory Data Analysis (EDA)
-   Group comparison testing (t-tests, Mann-Whitney U)
-   Effect size calculations
-   Behavioral composite score creation
-   Predictive modeling using logistic regression
-   Feature importance analysis

------------------------------------------------------------------------

##  Hypotheses

-   H1: Tournament players demonstrate higher emotional stability.
-   H2: Tournament players recover faster after losing streaks.
-   H3: Tournament players show lower performance variance.
-   H4: Confidence increases more rapidly for tournament players.

------------------------------------------------------------------------

##  Technologies Used

-   Python
-   pandas
-   numpy
-   matplotlib
-   seaborn
-   scipy
-   scikit-learn
-   plotly
-   Jupyter Notebook

------------------------------------------------------------------------

##  How to Run

1.  Install dependencies:

pip install -r requirements.txt

2.  Launch Jupyter Notebook:

jupyter notebook

3.  Open:

notebooks/group_comparison.ipynb

------------------------------------------------------------------------

##  Project Significance

This project demonstrates:

-   Experimental design thinking
-   Controlled variable comparison
-   Behavioral metric development
-   Statistical testing
-   Applied machine learning
-   Real-world coaching data analysis

It bridges behavioral science and data science through applied sports
analytics.
