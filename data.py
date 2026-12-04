import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_option_menu import option_menu

st.set_page_config(
    page_title="Fitness Progress Tracker",
    page_icon="🏋️",
    layout="wide"
)
# LOAD DATASET
#df = pd.read_csv("gym_cleaned.csv")
df = pd.read_csv(r"C:\Users\Piya Kohli\Downloads\gym_cleaned.csv")
df["Workout_Type"] = df["Workout_Type"].str.strip()
# SIDEBAR MENU

with st.sidebar:
    selected = option_menu(
        menu_title="Fitness Progress Tracker",

        options=[
            "Home",
            "Dataset Overview",
            "Data Preprocessing",
            "Member Analysis",
            "Workout Analysis",
            "Calories & Performance",
            "Health & Body Analysis",
            "Relationship Analysis",
            "Key Insights",
            "About"
        ],

        icons=[
            "house",
            "table",
            "gear",
            "person",
            "activity",
            "fire",
            "heart-pulse",
            "graph-up",
            "lightbulb",
            "info-circle"
        ],

        default_index=0
    )

# HOME
if selected == "Home":

    st.title("🏋️ Fitness Progress Tracker")

    st.write(
        """
        Welcome to the Fitness Progress Tracker Dashboard.

        This dashboard analyzes gym member data to understand
        workout patterns, calories burned, body composition,
        heart rate, hydration, and fitness experience.
        """
    )

    st.markdown("---")

    # KEY METRICS
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Members",
        len(df)
    )

    col2.metric(
        "Average Age",
        round(df["Age"].mean(), 1)
    )

    col3.metric(
        "Avg Calories Burned",
        round(df["Calories_Burned"].mean(), 1)
    )

    col4.metric(
        "Avg Workout Duration",
        round(df["Session_Duration (hours)"].mean(), 2)
    )

    st.markdown("---")

    # PROJECT OBJECTIVE

    st.header("🎯 Project Objective")

    st.write(
        """
        The main objective of this project is to analyze fitness
        and workout data using Python, Pandas, Plotly and Streamlit.

        The dashboard focuses on understanding workout behavior,
        calorie expenditure, body composition, heart-rate patterns,
        hydration, workout frequency and experience level.
        """
    )

    st.markdown("---")

    st.header("📊 Dashboard Modules")

    st.info(
        """
        • Dataset Overview

        • Data Preprocessing

        • Member Analysis

        • Workout Analysis

        • Calories & Performance

        • Health & Body Analysis

        • Relationship Analysis

        • Key Insights

        • About the Project
        """
    )

# DATASET OVERVIEW
elif selected == "Dataset Overview":

    st.header("📂 Dataset Overview")

    st.write(
        """
        The dataset contains information about gym members,
        their physical characteristics, workout sessions,
        calorie expenditure, heart rate, hydration,
        workout frequency and experience level.
        """
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Records",
        df.shape[0]
    )

    col2.metric(
        "Total Features",
        df.shape[1]
    )

    col3.metric(
        "Workout Types",
        df["Workout_Type"].nunique()
    )

    st.markdown("---")

    st.subheader("Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("Dataset Shape")

    st.write(
        f"The dataset contains **{df.shape[0]} rows** "
        f"and **{df.shape[1]} columns**."
    )

    st.markdown("---")

    st.subheader("Available Features")

    st.write(df.columns.tolist())

    st.markdown("---")

    st.subheader("Data Types")

    st.dataframe(
        pd.DataFrame(
            df.dtypes,
            columns=["Data Type"]
        )
    )

    st.markdown("---")

    st.subheader("Statistical Summary")

    with st.expander("Click to View Summary Statistics"):

        st.dataframe(
            df.describe()
        )

# DATA PREPROCESSING
elif selected == "Data Preprocessing":

    st.header("⚙️ Data Preprocessing")

    st.write(
        """
        Data preprocessing is an important step in the Data Science
        workflow. It helps ensure that the dataset is suitable for
        analysis and visualization.
        """
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Missing Values")

        st.dataframe(
            df.isnull().sum()
        )

    with col2:

        st.subheader("Duplicate Records")

        st.write(
            df.duplicated().sum()
        )

    st.markdown("---")

    st.subheader("Dataset Shape")

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Rows",
        df.shape[0]
    )

    col2.metric(
        "Total Columns",
        df.shape[1]
    )

    st.markdown("---")

    st.subheader("Data Cleaning Checks")

    st.success(
        """
        ✔ Missing values checked

        ✔ Duplicate records checked

        ✔ Data types inspected

        ✔ Numerical features verified

        ✔ Categorical features identified

        ✔ Dataset prepared for analysis
        """
    )

# MEMBER ANALYSIS
elif selected == "Member Analysis":

    st.header("👤 Member Analysis")

    st.write(
        """
        This section analyzes the demographic and fitness
        characteristics of gym members.
        """
    )
    # FILTERS
    st.subheader("🔎 Filter Members")

    filter_col1, filter_col2, filter_col3 = st.columns(3)

    with filter_col1:

        gender_options = ["All"] + sorted(
            df["Gender"].dropna().unique().tolist()
        )

        selected_gender = st.selectbox(
            "Gender",
            gender_options
        )

    with filter_col2:

        experience_options = ["All"] + sorted(
            df["Experience_Level"].dropna().unique().tolist()
        )

        selected_experience = st.selectbox(
            "Experience Level",
            experience_options
        )

    with filter_col3:

        min_age = int(df["Age"].min())
        max_age = int(df["Age"].max())

        selected_age = st.slider(
            "Age Range",
            min_value=min_age,
            max_value=max_age,
            value=(min_age, max_age)
        )
    # APPLY FILTERS
    filtered_df = df.copy()

    if selected_gender != "All":

        filtered_df = filtered_df[
            filtered_df["Gender"] == selected_gender
        ]

    if selected_experience != "All":

        filtered_df = filtered_df[
            filtered_df["Experience_Level"] == selected_experience
        ]

    filtered_df = filtered_df[
        (filtered_df["Age"] >= selected_age[0]) &
        (filtered_df["Age"] <= selected_age[1])
    ]

    st.markdown("---")
    # FILTERED MEMBER COUNT
    st.metric(
        "Members After Filtering",
        len(filtered_df)
    )

    st.markdown("---")
    # GENDER & AGE
    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Gender Distribution")

        if len(filtered_df) > 0:

            fig = px.pie(
                filtered_df,
                names="Gender",
                title="Gym Member Gender Distribution",
                hole=0.3
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.warning("No members match the selected filters.")

    with col2:

        st.subheader("Age Distribution")

        if len(filtered_df) > 0:

            fig = px.histogram(
                filtered_df,
                x="Age",
                nbins=15,
                title="Age Distribution of Gym Members"
            )

            fig.update_layout(
                xaxis_title="Age",
                yaxis_title="Number of Members"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )
        else:

            st.warning("No members match the selected filters.")
    # EXPERIENCE & WORKOUT FREQUENCY
    col3, col4 = st.columns(2)
    with col3:

        st.subheader("Experience Level")

        if len(filtered_df) > 0:

            experience_count = (
                filtered_df["Experience_Level"]
                .value_counts()
                .reset_index()
            )
            experience_count.columns = [
                "Experience Level",
                "Members"
            ]
            fig = px.bar(
                experience_count,
                x="Experience Level",
                y="Members",
                title="Experience Level Distribution",
                text="Members"
            )
            st.plotly_chart(
                fig,
                use_container_width=True
            )
        else:
            st.warning("No members match the selected filters.")
    with col4:

        st.subheader("Workout Frequency")

        if len(filtered_df) > 0:

            frequency_count = (
                filtered_df["Workout_Frequency (days/week)"]
                .value_counts()
                .sort_index()
                .reset_index()
            )

            frequency_count.columns = [
                "Workout Frequency",
                "Members"
            ]

            fig = px.bar(
                frequency_count,
                x="Workout Frequency",
                y="Members",
                title="Weekly Workout Frequency",
                text="Members"
            )

            fig.update_layout(
                xaxis_title="Workout Days per Week",
                yaxis_title="Number of Members"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.warning("No members match the selected filters.")
# WORKOUT ANALYSIS
elif selected == "Workout Analysis":

    st.header("🏋️ Workout Analysis")

    st.write(
        "Analysis of workout types, calories and session duration."
    )
    # FILTERS
    st.subheader("🔎 Filters")

    col1, col2 = st.columns(2)

    with col1:
        workout_options = ["All"] + sorted(
            df["Workout_Type"].dropna().unique().tolist()
        )

        selected_workout = st.selectbox(
            "Workout Type",
            workout_options,
            key="workout_type"
        )
    with col2:

        experience_options = ["All"] + sorted(
            df["Experience_Level"].dropna().unique().tolist()
        )

        selected_experience = st.selectbox(
            "Experience Level",
            experience_options,
            key="workout_experience"
        )
    # APPLY FILTERS
    filtered_df = df.copy()

    if selected_workout != "All":

        filtered_df = filtered_df[
            filtered_df["Workout_Type"] == selected_workout
        ]

    if selected_experience != "All":

        filtered_df = filtered_df[
            filtered_df["Experience_Level"] == selected_experience
        ]

    st.markdown("---")

    # SUMMARY
    if len(filtered_df) > 0:

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Members",
            len(filtered_df)
        )

        col2.metric(
            "Avg Session Duration",
            f'{filtered_df["Session_Duration (hours)"].mean():.2f} hrs'
        )

        col3.metric(
            "Avg Calories Burned",
            f'{filtered_df["Calories_Burned"].mean():.1f}'
        )

        st.markdown("---")
        # 1. WORKOUT TYPE DISTRIBUTION
        st.subheader("🥧 Workout Type Distribution")

        workout_count = (
            filtered_df["Workout_Type"]
            .value_counts()
            .reset_index()
        )
        workout_count.columns = [
            "Workout Type",
            "Members"
        ]
        fig = px.pie(
            workout_count,
            names="Workout Type",
            values="Members",
            title="Distribution of Workout Types"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )
        # 2. AVERAGE CALORIES
        st.subheader("🔥 Average Calories by Workout Type")

        calorie_data = (
            filtered_df
            .groupby("Workout_Type")["Calories_Burned"]
            .mean()
            .reset_index()
        )

        calorie_data.columns = [
            "Workout Type",
            "Average Calories"
        ]

        fig = px.bar(
            calorie_data,
            x="Workout Type",
            y="Average Calories",
            title="Average Calories Burned by Workout Type",
            text_auto=".1f"
        )

        fig.update_layout(
            xaxis_title="Workout Type",
            yaxis_title="Average Calories Burned"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )
        # 3. SESSION DURATION VS CALORIES
        st.subheader("⏱️ Session Duration vs Calories Burned")

        fig = px.scatter(
            filtered_df,
            x="Session_Duration (hours)",
            y="Calories_Burned",
            color="Workout_Type",
            title="Session Duration vs Calories Burned"
        )
        fig.update_layout(
            xaxis_title="Session Duration (Hours)",
            yaxis_title="Calories Burned"
        )
        st.plotly_chart(
            fig,
            use_container_width=True
        )
    else:
        st.warning(
            "No members match the selected filters."
        )
# CALORIES & PERFORMANCE
elif selected == "Calories & Performance":

    st.header("🔥 Calories & Performance")

    st.write(
        "Analyze calorie expenditure and workout performance."
    )
    # FILTERS
    st.subheader("🔎 Filter Performance Data")

    col1, col2, col3 = st.columns(3)
    with col1:
        workout_options = ["All"] + sorted(
            df["Workout_Type"].dropna().unique().tolist()
        )
        selected_workout = st.selectbox(
            "Workout Type",
            workout_options,
            key="calorie_workout"
        )

    with col2:
        experience_options = ["All"] + sorted(
            df["Experience_Level"].dropna().unique().tolist()
        )
        selected_experience = st.selectbox(
            "Experience Level",
            experience_options,
            key="calorie_experience"
        )

    with col3:

        gender_options = ["All"] + sorted(
            df["Gender"].dropna().unique().tolist()
        )
        selected_gender = st.selectbox(
            "Gender",
            gender_options,
            key="calorie_gender"
        )
    # APPLY FILTERS
    filtered_df = df.copy()
    if selected_workout != "All":

        filtered_df = filtered_df[
            filtered_df["Workout_Type"] == selected_workout
        ]
    if selected_experience != "All":

        filtered_df = filtered_df[
            filtered_df["Experience_Level"] == selected_experience
        ]

    if selected_gender != "All":
        filtered_df = filtered_df[
            filtered_df["Gender"] == selected_gender
        ]

    st.markdown("---")
    # PERFORMANCE METRICS
    if len(filtered_df) > 0:
        metric1, metric2, metric3, metric4 = st.columns(4)

        metric1.metric(
            "Members",
            len(filtered_df)
        )

        metric2.metric(
            "Average Calories",
            f'{filtered_df["Calories_Burned"].mean():.1f}'
        )

        metric3.metric(
            "Average Duration",
            f'{filtered_df["Session_Duration (hours)"].mean():.2f} hrs'
        )

        metric4.metric(
            "Average Workout Frequency",
            f'{filtered_df["Workout_Frequency (days/week)"].mean():.1f} days'
        )

        st.markdown("---")
        # CALORIES DISTRIBUTION

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("🔥 Calories Burned Distribution")

            fig = px.histogram(
                filtered_df,
                x="Calories_Burned",
                nbins=20,
                title="Calories Burned Distribution"
            )

            fig.update_layout(
                xaxis_title="Calories Burned",
                yaxis_title="Number of Members"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )
        # CALORIES BY WORKOUT
        with col2:

            st.subheader("🏋️ Calories by Workout Type")

            calorie_data = (
                filtered_df
                .groupby("Workout_Type")["Calories_Burned"]
                .mean()
                .reset_index()
            )

            fig = px.bar(
                calorie_data,
                x="Workout_Type",
                y="Calories_Burned",
                title="Average Calories Burned by Workout Type",
                text_auto=".1f"
            )

            fig.update_layout(
                xaxis_title="Workout Type",
                yaxis_title="Average Calories Burned"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )
        # DURATION VS CALORIES
        st.subheader("⏱️ Session Duration vs Calories Burned")

        fig = px.scatter(
            filtered_df,
            x="Session_Duration (hours)",
            y="Calories_Burned",
            color="Workout_Type",
            title="Session Duration vs Calories Burned",
            hover_data=[
                "Age",
                "Gender",
                "Experience_Level"
            ]
        )

        fig.update_layout(
            xaxis_title="Session Duration (Hours)",
            yaxis_title="Calories Burned"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.warning(
            "No members match the selected filters."
        )
# HEALTH & BODY ANALYSIS

elif selected == "Health & Body Analysis":

    st.header("❤️ Health & Body Analysis")

    st.write(
        "Analyze BMI, body fat, heart rate and water intake."
    )
    # FILTERS
    st.subheader("🔎 Filter Health Data")

    col1, col2, col3 = st.columns(3)

    with col1:

        gender_options = ["All"] + sorted(
            df["Gender"].dropna().unique().tolist()
        )

        selected_gender = st.selectbox(
            "Gender",
            gender_options,
            key="health_gender"
        )

    with col2:

        experience_options = ["All"] + sorted(
            df["Experience_Level"].dropna().unique().tolist()
        )
        selected_experience = st.selectbox(
            "Experience Level",
            experience_options,
            key="health_experience"
        )

    with col3:

        workout_options = ["All"] + sorted(
            df["Workout_Type"].dropna().unique().tolist()
        )

        selected_workout = st.selectbox(
            "Workout Type",
            workout_options,
            key="health_workout"
        )
    # APPLY FILTERS
    filtered_df = df.copy()

    if selected_gender != "All":
        filtered_df = filtered_df[
            filtered_df["Gender"] == selected_gender
        ]

    if selected_experience != "All":
        filtered_df = filtered_df[
            filtered_df["Experience_Level"] == selected_experience
        ]

    if selected_workout != "All":
        filtered_df = filtered_df[
            filtered_df["Workout_Type"] == selected_workout
        ]

    st.markdown("---")
    # HEALTH METRICS
    if len(filtered_df) > 0:

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Members",
            len(filtered_df)
        )

        col2.metric(
            "Average BMI",
            f'{filtered_df["BMI"].mean():.2f}'
        )

        col3.metric(
            "Average Body Fat",
            f'{filtered_df["Fat_Percentage"].mean():.2f}%'
        )

        col4.metric(
            "Average Heart Rate",
            f'{filtered_df["Avg_BPM"].mean():.1f} BPM'
        )

        st.markdown("---")
        # BMI DISTRIBUTION
        col1, col2 = st.columns(2)

        with col1:

            st.subheader("⚖️ BMI Distribution")

            fig = px.histogram(
                filtered_df,
                x="BMI",
                nbins=20,
                title="BMI Distribution"
            )

            fig.update_layout(
                xaxis_title="BMI",
                yaxis_title="Number of Members"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )
        # BODY FAT
        with col2:

            st.subheader("💪 Body Fat Percentage")

            fig = px.histogram(
                filtered_df,
                x="Fat_Percentage",
                nbins=20,
                title="Body Fat Percentage Distribution"
            )

            fig.update_layout(
                xaxis_title="Body Fat Percentage",
                yaxis_title="Number of Members"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )
        # HEART RATE
        st.subheader("❤️ Average Heart Rate")

        fig = px.histogram(
            filtered_df,
            x="Avg_BPM",
            nbins=20,
            title="Average Heart Rate Distribution"
        )

        fig.update_layout(
            xaxis_title="Average BPM",
            yaxis_title="Number of Members"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )
        # WATER INTAKE

        st.subheader("💧 Water Intake")

        fig = px.histogram(
            filtered_df,
            x="Water_Intake (liters)",
            nbins=15,
            title="Daily Water Intake Distribution"
        )

        fig.update_layout(
            xaxis_title="Water Intake (Liters)",
            yaxis_title="Number of Members"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.warning(
            "No members match the selected filters."
        )
# RELATIONSHIP ANALYSIS
elif selected == "Relationship Analysis":

    st.header("🔗 Relationship Analysis")

    st.write(
        "Explore relationships between workout, health and performance variables."
    )
    # FILTERS
    st.subheader("🔎 Filter Relationship Data")

    col1, col2, col3 = st.columns(3)

    with col1:

        gender_options = ["All"] + sorted(
            df["Gender"].dropna().unique().tolist()
        )

        selected_gender = st.selectbox(
            "Gender",
            gender_options,
            key="relationship_gender"
        )

    with col2:

        experience_options = ["All"] + sorted(
            df["Experience_Level"].dropna().unique().tolist()
        )

        selected_experience = st.selectbox(
            "Experience Level",
            experience_options,
            key="relationship_experience"
        )

    with col3:

        workout_options = ["All"] + sorted(
            df["Workout_Type"].dropna().unique().tolist()
        )

        selected_workout = st.selectbox(
            "Workout Type",
            workout_options,
            key="relationship_workout"
        )
    # APPLY FILTERS
    filtered_df = df.copy()

    if selected_gender != "All":
        filtered_df = filtered_df[
            filtered_df["Gender"] == selected_gender
        ]

    if selected_experience != "All":
        filtered_df = filtered_df[
            filtered_df["Experience_Level"] == selected_experience
        ]

    if selected_workout != "All":
        filtered_df = filtered_df[
            filtered_df["Workout_Type"] == selected_workout
        ]

    st.markdown("---")
    # RELATIONSHIP ANALYSIS
    if len(filtered_df) > 0:

        st.metric(
            "Members Analyzed",
            len(filtered_df)
        )
        st.markdown("---")
        # 1. WORKOUT FREQUENCY VS CALORIES
        st.subheader("🏋️ Workout Frequency vs Calories Burned")

        fig = px.scatter(
            filtered_df,
            x="Workout_Frequency (days/week)",
            y="Calories_Burned",
            color="Workout_Type",
            title="Workout Frequency vs Calories Burned",
            hover_data=[
                "Age",
                "Gender",
                "Experience_Level"
            ]
        )
        fig.update_layout(
            xaxis_title="Workout Frequency (Days/Week)",
            yaxis_title="Calories Burned"
        )
        st.plotly_chart(
            fig,
            use_container_width=True
        )
        # 2. SESSION DURATION VS CALORIES
        st.subheader("⏱️ Session Duration vs Calories Burned")

        fig = px.scatter(
            filtered_df,
            x="Session_Duration (hours)",
            y="Calories_Burned",
            color="Workout_Type",
            title="Session Duration vs Calories Burned",
            hover_data=[
                "Age",
                "Gender",
                "Experience_Level"
            ]
        )

        fig.update_layout(
            xaxis_title="Session Duration (Hours)",
            yaxis_title="Calories Burned"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )
        # 3. BMI VS BODY FAT
        st.subheader("⚖️ BMI vs Body Fat Percentage")

        fig = px.scatter(
            filtered_df,
            x="BMI",
            y="Fat_Percentage",
            color="Gender",
            title="BMI vs Body Fat Percentage",
            hover_data=[
                "Age",
                "Experience_Level"
            ]
        )

        fig.update_layout(
            xaxis_title="BMI",
            yaxis_title="Body Fat Percentage"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )
        # 4. HEART RATE VS CALORIES
        st.subheader("❤️ Heart Rate vs Calories Burned")

        fig = px.scatter(
            filtered_df,
            x="Avg_BPM",
            y="Calories_Burned",
            color="Workout_Type",
            title="Average Heart Rate vs Calories Burned"
        )

        fig.update_layout(
            xaxis_title="Average Heart Rate (BPM)",
            yaxis_title="Calories Burned"
        )
        st.plotly_chart(
            fig,
            use_container_width=True
        )
        # 5. CORRELATION HEATMAP
        st.subheader("📊 Correlation Heatmap")

        numeric_data = filtered_df.select_dtypes(
            include=["int64", "float64"]
        )

        correlation = numeric_data.corr()
        fig = px.imshow(
            correlation,
            text_auto=True,
            title="Correlation Between Numerical Features"
        )
        st.plotly_chart(
            fig,
            use_container_width=True
        )
    else:
        st.warning(
            "No members match the selected filters."
        )
# KEY INSIGHTS
elif selected == "Key Insights":

    st.header("💡 Key Insights")

    st.write(
        "Important findings generated from the fitness dataset."
    )

    st.markdown("---")
    # BASIC VALUES
    total_members = len(df)

    average_age = df["Age"].mean()

    average_calories = df["Calories_Burned"].mean()

    average_bmi = df["BMI"].mean()

    average_heart_rate = df["Avg_BPM"].mean()

    average_duration = df["Session_Duration (hours)"].mean()

    average_frequency = df[
        "Workout_Frequency (days/week)"
    ].mean()
    # MOST COMMON VALUES
    most_common_gender = df["Gender"].mode()[0]

    most_common_workout = df["Workout_Type"].mode()[0]

    most_common_experience = df[
        "Experience_Level"
    ].mode()[0]
    # HIGHEST CALORIE WORKOUT
    calorie_by_workout = (
        df.groupby("Workout_Type")["Calories_Burned"]
        .mean()
        .sort_values(ascending=False)
    )

    highest_calorie_workout = calorie_by_workout.index[0]

    highest_calorie_value = calorie_by_workout.iloc[0]
    # SUMMARY METRICS
    st.subheader("📊 Dataset Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Members",
        total_members
    )

    col2.metric(
        "Average Age",
        f"{average_age:.1f}"
    )

    col3.metric(
        "Average Calories",
        f"{average_calories:.1f}"
    )

    col4.metric(
        "Average BMI",
        f"{average_bmi:.2f}"
    )

    st.markdown("---")
    # PERFORMANCE SUMMARY
    st.subheader("🔥 Performance Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Average Session Duration",
        f"{average_duration:.2f} hrs"
    )

    col2.metric(
        "Average Workout Frequency",
        f"{average_frequency:.1f} days/week"
    )

    col3.metric(
        "Average Heart Rate",
        f"{average_heart_rate:.1f} BPM"
    )

    st.markdown("---")
    # KEY FINDINGS
    st.subheader("💡 Key Findings")

    st.success(
        f"👥 The dataset contains **{total_members} gym members**."
    )

    st.info(
        f"🎂 The average age of the members is "
        f"**{average_age:.1f} years**."
    )

    st.success(
        f"🔥 The average calorie expenditure is "
        f"**{average_calories:.1f} calories**."
    )

    st.info(
        f"🏋️ **{most_common_workout}** is the most common workout type."
    )

    st.success(
        f"⭐ **{most_common_experience}** is the most common experience level."
    )

    st.info(
        f"👤 **{most_common_gender}** is the most represented gender."
    )

    st.success(
        f"🔥 **{highest_calorie_workout}** has the highest average "
        f"calorie expenditure at approximately "
        f"**{highest_calorie_value:.1f} calories**."
    )
    # TOP WORKOUTS BY CALORIES
    st.markdown("---")

    st.subheader("🏆 Average Calories by Workout Type")

    calorie_table = (
        df.groupby("Workout_Type")["Calories_Burned"]
        .mean()
        .reset_index()
    )

    calorie_table["Workout_Type"] = (
        calorie_table["Workout_Type"]
        .str.replace("\\t", "")
        .str.strip()
    )

    calorie_table.columns = [
        "Workout Type",
        "Average Calories"
    ]

    st.dataframe(
        calorie_table,
        use_container_width=True
    )
# ABOUT

elif selected == "About":

    st.header("ℹ️ About Project")

    st.subheader("Project Information")

    st.write("**Project Title:** Fitness Progress Tracker")

    st.write(
        "**Domain:** Data Science & Data Analytics"
    )

    st.write(
        "**Tools Used:** Python, Pandas, Plotly, Streamlit"
    )

    st.markdown("---")

    st.subheader("Project Description")

    st.write(
        """
        The Fitness Progress Tracker is an interactive data
        analytics dashboard developed to analyze gym member
        fitness and workout data.

        The project uses data visualization and exploratory
        data analysis to identify patterns in workout behavior,
        calorie expenditure, body composition, heart rate,
        hydration and fitness experience.
        """
    )

    st.markdown("---")

    st.subheader("Future Scope")

    st.write(
        """
        • Integration of Machine Learning models

        • Fitness progress prediction

        • Personalized workout recommendations

        • Calorie expenditure prediction

        • Real-time fitness tracking
        """
    )
