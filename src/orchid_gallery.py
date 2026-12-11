
import streamlit as st
import requests
from urllib.parse import quote


# 50 Orchid Species
ORCHID_SPECIES = [
    ("Phalaenopsis amabilis", "Moon Orchid"),
    ("Dactylorhiza fuchsii", "Common Spotted Orchid"),
    ("Anacamptis morio", "Green-winged Orchid"),
    ("Ophrys apifera", "Bee Orchid"),
    ("Cattleya labiata", "Crimson Cattleya"),
    ("Vanilla planifolia", "Vanilla Orchid"),
    ("Vanda coerulea", "Blue Vanda"),
    ("Dendrobium nobile", "Noble Dendrobium"),
    ("Paphiopedilum insigne", "Lady's Slipper Orchid"),
    ("Ophrys insectifera", "Fly Orchid"),
    ("Ophrys bombyliflora", "Bumblebee Orchid"),
    ("Anacamptis pyramidalis", "Pyramidal Orchid"),
    ("Orchis mascula", "Early Purple Orchid"),
    ("Orchis italica", "Naked Man Orchid"),
    ("Serapias lingua", "Tongue Orchid"),
    ("Himantoglossum hircinum", "Lizard Orchid"),
    ("Platanthera bifolia", "Lesser Butterfly Orchid"),
    ("Gymnadenia conopsea", "Fragrant Orchid"),
    ("Neotinea ustulata", "Burnt-tip Orchid"),
    ("Spiranthes spiralis", "Autumn Lady's-tresses"),
    ("Cypripedium calceolus", "Yellow Lady's Slipper"),
    ("Epidendrum radicans", "Fire-star Orchid"),
    ("Oncidium sphacelatum", "Dancing Lady Orchid"),
    ("Miltonia spectabilis", "Pansy Orchid"),
    ("Brassia caudata", "Spider Orchid"),
    ("Bulbophyllum medusae", "Medusa Orchid"),
    ("Dracula simia", "Monkey Face Orchid"),
    ("Masdevallia veitchiana", "Veitch's Masdevallia"),
    ("Coelogyne cristata", "Crested Coelogyne"),
    ("Cymbidium tracyanum", "Tracy's Cymbidium"),
    ("Rossioglossum grande", "Tiger Orchid"),
    ("Zygopetalum maculatum", "Zygopetalum Orchid"),
    ("Angraecum sesquipedale", "Darwin's Orchid"),
    ("Aerides odorata", "Fragrant Aerides"),
    ("Rhynchostylis gigantea", "Foxtail Orchid"),
    ("Renanthera imschootiana", "Red Renanthera"),
    ("Grammatophyllum speciosum", "Giant Orchid"),
    ("Phragmipedium besseae", "Besse's Phragmipedium"),
    ("Laelia anceps", "Laelia Orchid"),
    ("Encyclia cochleata", "Cockleshell Orchid"),
    ("Prosthechea cochleata", "Clamshell Orchid"),
    ("Psychopsis papilio", "Butterfly Orchid"),
    ("Lycaste aromatica", "Fragrant Lycaste"),
    ("Maxillaria tenuifolia", "Coconut Orchid"),
    ("Stanhopea tigrina", "Tiger Stanhopea"),
    ("Catasetum macrocarpum", "Catasetum Orchid"),
    ("Eulophia alta", "Wild Coco Orchid"),
    ("Bletilla striata", "Chinese Ground Orchid"),
    ("Calanthe triplicata", "Christmas Orchid"),
    ("Goodyera repens", "Creeping Lady's-tresses")
]


# Search Wikimedia Commons
@st.cache_data(ttl=86400, show_spinner=False)
def get_orchid_image(species_name):

    url = "https://commons.wikimedia.org/w/api.php"

    params = {
        "action": "query",
        "generator": "search",
        "gsrsearch": f'filetype:bitmap "{species_name}" orchid',
        "gsrnamespace": 6,
        "gsrlimit": 5,
        "prop": "imageinfo",
        "iiprop": "url",
        "iiurlwidth": 500,
        "format": "json"
    }

    try:

        response = requests.get(
            url,
            params=params,
            timeout=15,
            headers={
                "User-Agent": "OrchidBiodiversityResearch/1.0"
            }
        )

        response.raise_for_status()

        pages = response.json().get(
            "query", {}
        ).get("pages", {})

        for page in pages.values():

            image_info = page.get("imageinfo", [])

            if image_info:

                return image_info[0].get(
                    "thumburl",
                    image_info[0].get("url")
                )

    except (requests.RequestException, ValueError):

        return None

    return None


# Main Gallery Function
def show_orchid_gallery():

    st.title("🌸 Orchid Gallery")

    st.write(
        "Explore 50 orchid species through their scientific "
        "names, common names and botanical photographs."
    )

    st.info(
        "Click the link below an orchid to explore its botanical information."
    )

    st.divider()

    # Gallery Styling
    st.markdown("""
    <style>

    .orchid-name {
        color: #123D2A !important;
        background-color: #E4F1E8;
        font-size: 14px;
        font-weight: 800;
        text-align: center;
        padding: 9px 5px;
        margin-top: 8px;
        border-radius: 7px;
        min-height: 42px;
        line-height: 1.4;
    }

    .orchid-scientific {
        color: #FFFFFF !important;
        font-size: 12px;
        font-weight: 600;
        font-style: italic;
        text-align: center;
        padding: 6px 3px;
        min-height: 38px;
        line-height: 1.4;
    }

    </style>
    """, unsafe_allow_html=True)

    st.caption(
        f"Showing {len(ORCHID_SPECIES)} orchid species"
    )

    # Five Gallery Columns
    for start in range(0, len(ORCHID_SPECIES), 5):

        columns = st.columns(5, gap="medium")

        for column, orchid in zip(
            columns,
            ORCHID_SPECIES[start:start + 5]
        ):

            scientific_name, common_name = orchid

            with column:

                image_url = get_orchid_image(
                    scientific_name
                )

                wikipedia_url = (
                    "https://en.wikipedia.org/wiki/"
                    + quote(scientific_name.replace(" ", "_"))
                )

                # Display Image
                if image_url:

                    st.image(
                        image_url,
                        use_container_width=True
                    )

                else:

                    st.warning("Photograph unavailable")

                # Common Name
                st.markdown(
                    f"""
                    <div class="orchid-name">
                        {common_name}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                # Scientific Name
                st.markdown(
                    f"""
                    <div class="orchid-scientific">
                        {scientific_name}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                # Wikipedia Link
                st.markdown(
                    f"[Explore Orchid Information]({wikipedia_url})"
                )

        st.divider()
