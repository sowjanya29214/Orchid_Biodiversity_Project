
import streamlit as st
import base64

from src.species_explorer import show_species_explorer
from src.orchid_gallery import show_orchid_gallery
from src.geographic_explorer import show_geographic_explorer

from src.data_loader import (
    load_orchid_data,
    get_missing_values_report
)

from src.eda import (
    plot_conservation_categories,
    plot_realm_distribution,
    plot_ecoregion_distribution,
    plot_pollination_distribution,
    plot_growth_distribution,
    plot_fire_distribution,
    plot_realm_fire_heatmap,
    plot_realm_growth_heatmap,
    plot_realm_pollination_heatmap,
    plot_ecoregion_treemap,
    plot_missing_values,
    plot_fire_by_realm
)


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Orchid Biodiversity Analysis",
    page_icon="🌸",
    layout="wide"
)


# --------------------------------
# LOAD BACKGROUND IMAGE
# --------------------------------

with open("assets/orchid_background.png", "rb") as image_file:
    encoded_image = base64.b64encode(
        image_file.read()
    ).decode()


# --------------------------------
# LOAD DATA
# --------------------------------

df = load_orchid_data()

missing_report = get_missing_values_report(df)


# --------------------------------
# CUSTOM DESIGN
# --------------------------------

st.markdown(
    f"""
    <style>

    /* Background Image with Dark Overlay */

    .stApp {{
        background-image:
            linear-gradient(
                rgba(8, 25, 18, 0.58),
                rgba(8, 25, 18, 0.58)
            ),
            url("data:image/png;base64,{encoded_image}");

        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        background-repeat: no-repeat;
    }}

    /* Main Containers */

    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stMainBlockContainer"] {{
        background: transparent !important;
    }}

    [data-testid="stHeader"] {{
        background: transparent !important;
    }}

    /* Main Text Clarity */

    [data-testid="stMain"] h1,
    [data-testid="stMain"] h2,
    [data-testid="stMain"] h3,
    [data-testid="stMain"] p,
    [data-testid="stMain"] label,
    [data-testid="stMain"] [data-testid="stMetricLabel"],
    [data-testid="stMain"] [data-testid="stMetricValue"] {{
        color: white !important;
    }}

    /* Sidebar */

    [data-testid="stSidebar"] {{
        background-color: #183D32;
    }}

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] span {{
        color: white;
    }}

    /* Success Message */

    [data-testid="stSidebar"] .stAlert {{
        background-color: #39765B;
        border: 1px solid #72A88A;
    }}

    [data-testid="stSidebar"] .stAlert p {{
        color: white !important;
    }}

    /* Navigation Dropdown */

    [data-testid="stSidebar"] [data-baseweb="select"] {{
        background-color: white;
        border-radius: 7px;
    }}

    [data-testid="stSidebar"] [data-baseweb="select"] * {{
        color: #183D32 !important;
    }}

    /* Sidebar Dataset Information */

    [data-testid="stSidebar"] [data-testid="stMetricValue"] {{
        color: white !important;
    }}

    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------
# SIDEBAR NAVIGATION
# --------------------------------

with st.sidebar:

    st.markdown("# 🌸 ORCHID")

    st.caption("BIODIVERSITY RESEARCH PORTAL")

    st.success("Dataset loaded successfully!")

    st.divider()

    st.subheader("Dataset Information")

    st.write("Total Species:", len(df))

    st.write("Total Columns:", len(df.columns))

    st.divider()

    page = st.selectbox(
        "Navigation",
        [
            "Home",
            "Biodiversity Analysis",
            "Conservation Analysis",
            "Species Explorer",
            "Orchid Gallery",
            "Geographic Explorer",
            "Data Quality"
        ]
    )

    st.divider()

    st.caption("ORCHID CONSERVATION PROJECT")


# --------------------------------
# HOME PAGE
# --------------------------------

if page == "Home":

    st.title("🌸 Orchid Biodiversity & Conservation")

    st.write(
        "Exploring orchid diversity, ecological characteristics "
        "and conservation patterns through data analysis."
    )

    st.subheader("Research Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Orchid Species",
        f"{len(df):,}"
    )

    col2.metric(
        "Ecological Regions",
        df["ECO_NAME"].nunique()
    )

    col3.metric(
        "Geographical Realms",
        df["REALM"].nunique()
    )

    st.subheader("Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )


# --------------------------------
# BIODIVERSITY ANALYSIS
# --------------------------------

elif page == "Biodiversity Analysis":

    st.title("🌿 Biodiversity Analysis")

    st.write(
        "Explore orchid species and their ecological characteristics."
    )

    chart_options = {
        "Geographical Realm Distribution": plot_realm_distribution,
        "Top 10 Ecological Regions": plot_ecoregion_distribution,
        "Pollination Strategy": plot_pollination_distribution,
        "Growth Form Distribution": plot_growth_distribution,
        "Fire Susceptibility": plot_fire_distribution,
        "Ecological Region Treemap": plot_ecoregion_treemap
    }

    selected_chart = st.selectbox(
        "Select a Visualization",
        list(chart_options.keys())
    )

    st.divider()

    chart_options[selected_chart](df)


# --------------------------------
# CONSERVATION ANALYSIS
# --------------------------------

elif page == "Conservation Analysis":

    st.title("🛡️ Conservation Analysis")

    st.write(
        "Explore orchid conservation categories and ecological risk patterns."
    )

    chart_options = {
        "Conservation Status Distribution": plot_conservation_categories,
        "Realm vs Fire Susceptibility": plot_realm_fire_heatmap,
        "Realm vs Growth Form": plot_realm_growth_heatmap,
        "Realm vs Pollination Strategy": plot_realm_pollination_heatmap,
        "Fire Susceptibility by Realm": plot_fire_by_realm
    }

    selected_chart = st.selectbox(
        "Select a Visualization",
        list(chart_options.keys())
    )

    st.divider()

    chart_options[selected_chart](df)


# --------------------------------
# SPECIES EXPLORER
# --------------------------------

elif page == "Species Explorer":

    show_species_explorer(df)


# --------------------------------
# ORCHID GALLERY
# --------------------------------

elif page == "Orchid Gallery":

    show_orchid_gallery()


# --------------------------------
# GEOGRAPHIC EXPLORER
# --------------------------------

elif page == "Geographic Explorer":

    show_geographic_explorer(df)


# --------------------------------
# DATA QUALITY
# --------------------------------

elif page == "Data Quality":

    st.title("📊 Data Quality Analysis")

    selected_option = st.selectbox(
        "Select Analysis",
        [
            "Missing Values Report",
            "Missing Values Chart"
        ]
    )

    st.divider()

    if selected_option == "Missing Values Report":

        st.subheader("Missing Values Report")

        st.dataframe(
            missing_report,
            use_container_width=True
        )

    elif selected_option == "Missing Values Chart":

        st.subheader("Missing Values Distribution")

        plot_missing_values(df)

    st.metric(
        "Columns Containing Missing Values",
        len(missing_report)
    )
