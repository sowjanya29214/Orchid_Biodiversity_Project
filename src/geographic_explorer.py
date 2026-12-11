
import streamlit as st
import plotly.express as px


def show_geographic_explorer(df):

    st.title("🌍 Geographic Explorer")

    st.write(
        "Explore orchid biodiversity across geographical "
        "realms and ecological regions."
    )

    st.divider()

    # Realm filter
    realms = sorted(df["REALM"].dropna().unique())

    selected_realm = st.selectbox(
        "Select Geographical Realm",
        ["All Realms"] + realms
    )

    # Filter dataset
    if selected_realm == "All Realms":
        filtered_df = df.copy()
    else:
        filtered_df = df[
            df["REALM"] == selected_realm
        ]

    # Summary metrics
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Species Records",
        f"{len(filtered_df):,}"
    )

    col2.metric(
        "Geographical Realms",
        filtered_df["REALM"].nunique()
    )

    col3.metric(
        "Ecological Regions",
        filtered_df["ECO_NAME"].nunique()
    )

    st.divider()

    # Realm distribution
    st.subheader("🌎 Orchid Distribution by Realm")

    realm_counts = (
        filtered_df["REALM"]
        .value_counts()
        .reset_index()
    )

    realm_counts.columns = [
        "Realm",
        "Species Count"
    ]

    fig1 = px.bar(
        realm_counts,
        x="Realm",
        y="Species Count",
        color="Realm",
        title="Orchid Species Records Across Realms"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    # Ecological region distribution
    st.subheader("🌿 Ecological Region Distribution")

    eco_counts = (
        filtered_df["ECO_NAME"]
        .value_counts()
        .head(15)
        .reset_index()
    )

    eco_counts.columns = [
        "Ecological Region",
        "Species Count"
    ]

    fig2 = px.bar(
        eco_counts,
        x="Species Count",
        y="Ecological Region",
        orientation="h",
        color="Species Count",
        title="Top 15 Ecological Regions"
    )

    fig2.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # Geographic data table
    st.subheader("📋 Geographic Data")

    geographic_data = filtered_df[
        ["species", "REALM", "ECO_NAME", "BIOME_NAME"]
    ]

    st.dataframe(
        geographic_data,
        use_container_width=True
    )

    # Download geographic data
    st.divider()

    st.subheader("📥 Download Geographic Data")

    csv_data = geographic_data.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Geographic Data (CSV)",
        data=csv_data,
        file_name="orchid_geographic_data.csv",
        mime="text/csv"
    )
