
import streamlit as st
import requests
from urllib.parse import quote

GBIF_URL = "https://api.gbif.org/v1"


# Detailed botanical profile
SPECIES_PROFILES = {

    "anacamptis coriophora": {

        "common_name": "Bug Orchid",

        "introduction": """
Anacamptis coriophora, commonly known as the Bug Orchid,
is a terrestrial flowering orchid belonging to the family
Orchidaceae. It is a tuberous perennial plant distributed
across parts of Europe, North Africa and western Asia.

This orchid is particularly interesting because of its
distinctive flower structure and characteristic smell.
It is an important part of the botanical diversity of
grassland and Mediterranean habitats.
""",

        "appearance": """
The Bug Orchid produces an upright flowering stem with
a dense cluster of small flowers arranged in a spike.
The flowers are commonly wine-red, reddish-brown or
purple-brown in appearance.

Each flower has sepals and petals that form a hood-like
structure. Its lower petal, known as the lip or labellum,
is divided into three lobes and is an important identifying
characteristic of the species.

The flowers are also known for their distinctive
unpleasant smell, which gives the plant its common name.
The plant grows from underground tubers and produces
narrow leaves along its stem.
""",

        "habitat": """
Anacamptis coriophora occurs in different types of
grassland environments. Documented habitats include
dry and wet meadows, seasonally wet grasslands,
marshy meadows and open grassy areas.

Some populations are associated with soils that remain
moist for part of the year. Its habitat requirements
can vary between geographical regions and subspecies.

The survival of suitable open grassland habitats is
important for maintaining populations of this orchid.
""",

        "distribution": """
The species has a broad native distribution extending
across Europe towards Iran and north-western Africa.

Botanical distribution records include countries and
regions such as Albania, Austria, France, Germany,
Greece, Hungary, Italy, Poland, Spain, Türkiye and Iran.

Its distribution is not restricted to one country
or one ecological region. Local populations may differ
in their habitat requirements and flowering periods.
""",

        "flowering": """
The flowering period changes according to climate,
altitude and geographical location. Botanical records
report flowering from spring into early summer, with
some populations flowering later in the season.

After flowering, the plant produces seed capsules
containing numerous very small seeds.
""",

        "pollination": """
The flowers of Anacamptis coriophora produce nectar
in a short floral spur. Research has documented
pollination by different bee species.

During flower visits, pollen structures can attach
to visiting insects and be transferred between flowers.
This interaction contributes to sexual reproduction
and the production of seeds.
""",

        "ecology": """
Like many terrestrial orchids, Anacamptis coriophora
depends on suitable environmental conditions for
successful growth and reproduction.

Its underground tubers help the plant survive
unfavourable periods. Its very small seeds have limited
stored food reserves, making successful germination
dependent on suitable environmental conditions and
associations with compatible fungi.
""",

        "threats": """
Changes to natural grassland habitats can affect
populations of this orchid. Documented pressures
include habitat destruction, intensive agriculture,
eutrophication and intensive grazing.

Maintaining suitable meadow habitats and preventing
the loss of natural vegetation are important
considerations for orchid conservation.
""",

        "conservation": """
The species is included in international orchid
trade regulation under CITES Appendix II.

Kew's Plants of the World Online also provides
conservation-related information for this species.
An extinction-risk prediction should not be confused
with a formal global IUCN Red List assessment.

Conservation status can differ between regions,
so local assessments should be checked separately.
"""
    }
}


# API request function
def get_api_data(url):

    try:
        response = requests.get(
            url,
            timeout=20,
            headers={"User-Agent": "OrchidBiodiversityResearch/1.0"}
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException:
        return None


# GBIF API function
def get_gbif_data(endpoint):

    return get_api_data(f"{GBIF_URL}/{endpoint}")


# Wikipedia article retrieval
def get_wikipedia_article(species_name):

    url = (
        "https://en.wikipedia.org/w/api.php"
        "?action=query&format=json&prop=extracts"
        "&explaintext=true&redirects=1"
        f"&titles={quote(species_name)}"
    )

    data = get_api_data(url)

    if not data:
        return None

    pages = data.get("query", {}).get("pages", {})

    for page in pages.values():

        if page.get("missing") is not None:
            continue

        extract = page.get("extract", "").strip()

        if extract:
            return extract

    return None


# Main Species Explorer
def show_species_explorer(df):

    st.title("🌸 Orchid Species Explorer")

    st.write(
        "Explore detailed botanical descriptions, physical "
        "characteristics, habitat, reproduction and conservation "
        "information about orchid species."
    )

    st.divider()

    species_name = st.text_input(
        "Search Orchid Species",
        placeholder="Example: Anacamptis coriophora"
    )

    if st.button("Explore Species"):

        if not species_name.strip():

            st.warning("Please enter a species name.")
            return

        with st.spinner("Researching botanical information..."):

            # Search species in GBIF
            match = get_gbif_data(
                "species/match?name="
                + quote(species_name.strip())
                + "&kingdom=Plantae"
            )

            if not match or not match.get("usageKey"):

                st.error("Species could not be identified in GBIF.")
                return

            key = match["usageKey"]

            # Retrieve species information
            details = get_gbif_data(
                f"species/{key}"
            ) or {}

            distributions = get_gbif_data(
                f"species/{key}/distributions"
            )

            scientific_name = details.get(
                "canonicalName",
                species_name.strip()
            )

            # Retrieve external article
            article = get_wikipedia_article(scientific_name)

        # Find curated species profile
        profile = SPECIES_PROFILES.get(
            scientific_name.lower()
        )

        st.divider()

        st.header(f"🌿 {scientific_name}")

        st.caption("Botanical Research Profile")

        # Detailed botanical information
        if profile:

            st.subheader("Introduction")
            st.write(profile["introduction"])

            st.subheader("Common Name")
            st.write(profile["common_name"])

            st.subheader("Physical Description")
            st.write(profile["appearance"])

            st.subheader("Natural Habitat")
            st.write(profile["habitat"])

            st.subheader("Geographical Distribution")
            st.write(profile["distribution"])

            st.subheader("Flowering Season")
            st.write(profile["flowering"])

            st.subheader("Pollination and Reproduction")
            st.write(profile["pollination"])

            st.subheader("Ecological Characteristics")
            st.write(profile["ecology"])

            st.subheader("Threats and Habitat Loss")
            st.write(profile["threats"])

            st.subheader("Conservation Information")
            st.write(profile["conservation"])

        else:

            st.subheader("About This Orchid")

            if article:

                paragraphs = [
                    paragraph.strip()
                    for paragraph in article.split("\n")
                    if len(paragraph.strip()) > 80
                ]

                if paragraphs:

                    for paragraph in paragraphs:
                        st.write(paragraph)

                else:

                    st.info(
                        "A detailed botanical article was not found."
                    )

            else:

                st.info(
                    "A detailed article was not found in the "
                    "available sources for this species. "
                    "Please consult the botanical references below."
                )

        st.divider()

        # Scientific classification
        st.subheader("Scientific Classification")

        family = details.get("family", "Not available")
        genus = details.get("genus", "Not available")
        status = details.get("taxonomicStatus", "Not available")

        st.write(
            f"{scientific_name} belongs to the family {family} "
            f"and genus {genus}. Its GBIF taxonomic status is {status}."
        )

        # Distribution records
        st.subheader("GBIF Distribution Records")

        if distributions and distributions.get("results"):

            places = sorted(set(
                item.get("locality") or item.get("country")
                for item in distributions["results"]
                if item.get("locality") or item.get("country")
            ))

            if places:

                st.write(
                    "GBIF distribution records include: "
                    + ", ".join(places[:40])
                    + "."
                )

            else:

                st.write(
                    "No detailed distribution records available."
                )

        else:

            st.write(
                "Distribution records are not available."
            )

        st.divider()

        # Trusted botanical references
        st.subheader("Trusted Botanical Sources")

        st.write(
            "Use these external references to verify "
            "the botanical information about this orchid."
        )

        st.markdown(
            f"[🌿 Open Kew Botanical Record]"
            f"(https://powo.science.kew.org/results?q={quote(scientific_name)})"
        )

        st.markdown(
            f"[🌍 Open GBIF Species Record]"
            f"(https://www.gbif.org/species/{key})"
        )

        st.markdown(
            f"[📚 Find Scientific Research Papers]"
            f"(https://scholar.google.com/scholar?q={quote(scientific_name)})"
        )

        st.caption(
            "External websites are independently maintained. "
            "Their advertisements and page content are not controlled "
            "by this application."
        )
