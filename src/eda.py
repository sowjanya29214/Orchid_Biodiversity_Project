
import pandas as pd
import plotly.express as px
import streamlit as st


# Common chart configuration
CHART_TEMPLATE = "plotly_white"


# 1. Conservation Status
def plot_conservation_categories(df):

    data = df["redlistCategory"].fillna(
        "Not Available"
    ).value_counts().reset_index()

    data.columns = ["Category", "Species"]

    fig = px.bar(
        data,
        x="Category",
        y="Species",
        color="Category",
        title="Orchid Conservation Status Distribution",
        template=CHART_TEMPLATE
    )

    st.plotly_chart(fig, use_container_width=True)


# 2. Geographical Realm
def plot_realm_distribution(df):

    data = df["REALM"].fillna(
        "Not Available"
    ).value_counts().reset_index()

    data.columns = ["Realm", "Species"]

    fig = px.bar(
        data,
        x="Realm",
        y="Species",
        color="Realm",
        title="Species Distribution by Geographical Realm",
        template=CHART_TEMPLATE
    )

    st.plotly_chart(fig, use_container_width=True)


# 3. Top 10 Ecological Regions
def plot_ecoregion_distribution(df):

    data = df["ECO_NAME"].fillna(
        "Not Available"
    ).value_counts().head(10).reset_index()

    data.columns = ["Ecological Region", "Species"]

    fig = px.bar(
        data,
        x="Species",
        y="Ecological Region",
        orientation="h",
        title="Top 10 Ecological Regions",
        template=CHART_TEMPLATE
    )

    st.plotly_chart(fig, use_container_width=True)


# 4. Pollination Strategy
def plot_pollination_distribution(df):

    data = df["Pollination.Strategy"].fillna(
        "Not Available"
    ).value_counts().reset_index()

    data.columns = ["Strategy", "Species"]

    fig = px.pie(
        data,
        names="Strategy",
        values="Species",
        hole=0.5,
        title="Pollination Strategy Distribution",
        template=CHART_TEMPLATE
    )

    st.plotly_chart(fig, use_container_width=True)


# 5. Growth Form
def plot_growth_distribution(df):

    data = df["Growth"].fillna(
        "Not Available"
    ).value_counts().reset_index()

    data.columns = ["Growth Form", "Species"]

    fig = px.pie(
        data,
        names="Growth Form",
        values="Species",
        hole=0.5,
        title="Orchid Growth Form Distribution",
        template=CHART_TEMPLATE
    )

    st.plotly_chart(fig, use_container_width=True)


# 6. Fire Susceptibility
def plot_fire_distribution(df):

    data = df["Fire.susceptibility"].fillna(
        "Not Available"
    ).value_counts().reset_index()

    data.columns = ["Fire Susceptibility", "Species"]

    fig = px.pie(
        data,
        names="Fire Susceptibility",
        values="Species",
        hole=0.5,
        title="Orchid Fire Susceptibility Distribution",
        template=CHART_TEMPLATE
    )

    st.plotly_chart(fig, use_container_width=True)


# 7. Heatmap: Realm vs Fire Susceptibility
def plot_realm_fire_heatmap(df):

    data = df.copy()

    data["REALM"] = data["REALM"].fillna("Not Available")
    data["Fire.susceptibility"] = (
        data["Fire.susceptibility"].fillna("Not Available")
    )

    pivot = pd.crosstab(
        data["REALM"],
        data["Fire.susceptibility"]
    )

    fig = px.imshow(
        pivot,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="Greens",
        title="Geographical Realm vs Fire Susceptibility",
        labels=dict(
            x="Fire Susceptibility",
            y="Geographical Realm",
            color="Species"
        )
    )

    st.plotly_chart(fig, use_container_width=True)


# 8. Heatmap: Realm vs Growth Form
def plot_realm_growth_heatmap(df):

    data = df.copy()

    data["REALM"] = data["REALM"].fillna("Not Available")
    data["Growth"] = data["Growth"].fillna("Not Available")

    pivot = pd.crosstab(
        data["REALM"],
        data["Growth"]
    )

    fig = px.imshow(
        pivot,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="YlGn",
        title="Geographical Realm vs Growth Form",
        labels=dict(
            x="Growth Form",
            y="Geographical Realm",
            color="Species"
        )
    )

    st.plotly_chart(fig, use_container_width=True)


# 9. Heatmap: Realm vs Pollination Strategy
def plot_realm_pollination_heatmap(df):

    data = df.copy()

    data["REALM"] = data["REALM"].fillna("Not Available")
    data["Pollination.Strategy"] = (
        data["Pollination.Strategy"].fillna("Not Available")
    )

    pivot = pd.crosstab(
        data["REALM"],
        data["Pollination.Strategy"]
    )

    fig = px.imshow(
        pivot,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="Oranges",
        title="Geographical Realm vs Pollination Strategy",
        labels=dict(
            x="Pollination Strategy",
            y="Geographical Realm",
            color="Species"
        )
    )

    st.plotly_chart(fig, use_container_width=True)


# 10. Treemap: Realm and Ecological Regions
def plot_ecoregion_treemap(df):

    data = df.dropna(
        subset=["REALM", "ECO_NAME"]
    )

    fig = px.treemap(
        data,
        path=["REALM", "ECO_NAME"],
        title="Orchid Species Across Realms and Ecological Regions",
        color="REALM",
        template=CHART_TEMPLATE
    )

    st.plotly_chart(fig, use_container_width=True)


# 11. Missing Values Analysis
def plot_missing_values(df):

    missing = df.isnull().sum()

    missing = missing[missing > 0].sort_values(
        ascending=False
    ).head(15)

    if missing.empty:
        st.success("No missing values found!")

        return

    data = missing.reset_index()

    data.columns = ["Column", "Missing Values"]

    fig = px.bar(
        data,
        x="Missing Values",
        y="Column",
        orientation="h",
        title="Top 15 Columns with Missing Values",
        color="Missing Values",
        template=CHART_TEMPLATE
    )

    st.plotly_chart(fig, use_container_width=True)


# 12. Stacked Bar: Fire Susceptibility by Realm
def plot_fire_by_realm(df):

    data = df.copy()

    data["REALM"] = data["REALM"].fillna("Not Available")

    data["Fire.susceptibility"] = (
        data["Fire.susceptibility"].fillna("Not Available")
    )

    summary = (
        data.groupby(
            ["REALM", "Fire.susceptibility"]
        )
        .size()
        .reset_index(name="Species")
    )

    fig = px.bar(
        summary,
        x="REALM",
        y="Species",
        color="Fire.susceptibility",
        title="Fire Susceptibility Across Geographical Realms",
        barmode="stack",
        template=CHART_TEMPLATE
    )

    st.plotly_chart(fig, use_container_width=True)
