from pathlib import Path
import difflib

import pandas as pd
import streamlit as st

try:
    from rapidfuzz import fuzz, process
    RAPIDFUZZ_AVAILABLE = True
except ImportError:
    RAPIDFUZZ_AVAILABLE = False


st.set_page_config(
    page_title="Cheaper Medicine Finder",
    page_icon="💊",
    layout="centered",
    initial_sidebar_state="collapsed"
)

PROJECT_DIR = Path(__file__).resolve().parent

DATA_PATH = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "medicines_phase4.parquet"
)

st.markdown(
    """
    <style>
        #MainMenu, footer, header {visibility: hidden;}
        .block-container {
            max-width: 920px;
            padding-top: 2.5rem;
            padding-bottom: 3rem;
        }
        h1 {
            font-weight: 600;
            letter-spacing: -0.02em;
            margin-bottom: 0;
        }
        h2, h3 {
            font-weight: 600;
            letter-spacing: -0.01em;
        }
        [data-testid="stMetric"] {
            background: rgba(128, 128, 128, 0.07);
            border-radius: 12px;
            padding: 14px 16px;
        }
        [data-testid="stMetricLabel"] {
            opacity: 0.7;
        }
        .app-subtitle {
            opacity: 0.65;
            margin-top: 0.2rem;
            margin-bottom: 1.5rem;
        }
        .disclaimer-box {
            border: 1px solid rgba(128, 128, 128, 0.25);
            border-left: 4px solid #d9822b;
            border-radius: 10px;
            padding: 16px 20px;
            margin: 1rem 0 1.5rem 0;
            background: rgba(217, 130, 43, 0.06);
            font-size: 0.92rem;
            line-height: 1.55;
        }
        .disclaimer-box strong {
            display: block;
            margin-bottom: 6px;
        }
        .detail-line {
            margin: 0.15rem 0;
            font-size: 0.95rem;
        }
        .detail-line span {
            opacity: 0.6;
        }
        hr {
            margin: 1.8rem 0;
            opacity: 0.35;
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("💊 Cheaper Medicine Finder")

st.markdown(
    "<div class='app-subtitle'>Composition-based medicine matching "
    "and informational price comparison</div>",
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class='disclaimer-box'>
        <strong>Important disclaimer</strong>
        This app can identify and compare medicines that have a matching
        composition and strength, based on the data in its dataset.
        It cannot determine whether a medicine is medically suitable for
        a particular person. A matching record does not establish medical
        equivalence or suitability for substitution. Always consult a
        qualified doctor or pharmacist before changing any medicine.
    </div>
    """,
    unsafe_allow_html=True
)


@st.cache_data(show_spinner="Loading medicine database...")
def load_medicines():

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Processed dataset not found: {DATA_PATH}"
        )

    df = pd.read_parquet(DATA_PATH)

    df = df.reset_index(drop=True)

    required_columns = [
        "medicine_id",
        "name",
        "price",
        "price_per_unit",
        "price_group_key",
        "price_eligible"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            "The Phase 4 dataset is missing required columns: "
            + ", ".join(missing_columns)
        )

    df["name"] = df["name"].fillna("").astype(str)

    df["price"] = pd.to_numeric(
        df["price"], errors="coerce"
    )

    df["price_per_unit"] = pd.to_numeric(
        df["price_per_unit"], errors="coerce"
    )

    df["price_eligible"] = (
        df["price_eligible"]
        .fillna(False)
        .astype(bool)
    )

    numeric_columns = [
        "savings_per_pack",
        "savings_percent",
        "savings_per_unit",
        "pack_quantity",
        "group_size"
    ]

    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col], errors="coerce"
            )

    return df


try:
    medicines = load_medicines()

except Exception as error:
    st.error(f"Unable to load the medicine database: {error}")

    st.info(
        "Check that medicines_phase4.parquet exists inside "
        "data/processed/ and that the required packages are installed."
    )

    st.stop()


def is_missing(value):

    if value is None:
        return True

    try:
        return bool(pd.isna(value))
    except (TypeError, ValueError):
        return False


def display_value(value, fallback="Not available"):

    if is_missing(value):
        return fallback

    value = str(value).strip()

    if not value or value.lower() in {"nan", "none", "<na>"}:
        return fallback

    return value


def format_inr(value):

    if is_missing(value):
        return "Not available"

    try:
        return f"₹{float(value):,.2f}"
    except (TypeError, ValueError):
        return "Not available"


def format_number(value):

    if is_missing(value):
        return "Not available"

    try:
        return f"{float(value):,.2f}"
    except (TypeError, ValueError):
        return "Not available"


def detail_line(label, value):

    st.markdown(
        f"<div class='detail-line'><span>{label}</span> &nbsp; "
        f"{value}</div>",
        unsafe_allow_html=True
    )


def get_medicine_label(row):

    name = display_value(row.get("name"), "Unnamed medicine")

    manufacturer = display_value(
        row.get("manufacturer"),
        "Unknown manufacturer"
    )

    medicine_id = display_value(row.get("medicine_id"))

    return (
        f"{name} | {manufacturer} | ID: {medicine_id}"
    )


def search_medicines(query, df, limit=5):

    query = query.strip()

    if len(query) < 2:
        return []

    names = df["name"].tolist()

    query_lower = query.lower()

    exact_indices = []
    prefix_indices = []

    for index, name in enumerate(names):

        name_lower = name.lower()

        if name_lower == query_lower:
            exact_indices.append(index)

        elif name_lower.startswith(query_lower):
            prefix_indices.append(index)

    fuzzy_results = []

    if RAPIDFUZZ_AVAILABLE:

        matches = process.extract(
            query,
            names,
            scorer=fuzz.WRatio,
            limit=30
        )

        for matched_name, score, index in matches:

            if score >= 55:
                fuzzy_results.append((index, score))

    else:

        unique_names = list(dict.fromkeys(names))

        close_names = difflib.get_close_matches(
            query,
            unique_names,
            n=30,
            cutoff=0.45
        )

        for matched_name in close_names:

            score = difflib.SequenceMatcher(
                None,
                query_lower,
                matched_name.lower()
            ).ratio() * 100

            matching_indices = [
                index
                for index, name in enumerate(names)
                if name == matched_name
            ]

            for index in matching_indices:
                fuzzy_results.append((index, score))

    ranked_indices = []

    ranked_indices.extend(exact_indices)
    ranked_indices.extend(prefix_indices)

    fuzzy_results.sort(
        key=lambda item: item[1],
        reverse=True
    )

    ranked_indices.extend(
        index for index, score in fuzzy_results
    )

    unique_indices = list(dict.fromkeys(ranked_indices))

    return unique_indices[:limit]


st.subheader("Find a medicine")

search_query = st.text_input(
    "Search by medicine or brand name",
    placeholder="Example: Dolo 650, Augmentin, Crocin...",
    help="You can enter a full or partial medicine name. "
         "Typographical variations are also supported.",
    label_visibility="collapsed"
)

selected_index = None

if search_query.strip():

    search_results = search_medicines(
        search_query,
        medicines,
        limit=5
    )

    if search_results:

        result_labels = {}

        for index in search_results:

            row = medicines.iloc[index]

            label = get_medicine_label(row)

            result_labels[label] = index

        selected_label = st.selectbox(
            "Select the correct medicine record",
            options=list(result_labels.keys()),
            index=0
        )

        selected_index = result_labels[selected_label]

    else:

        st.warning(
            "No medicine matches were found. "
            "Try another spelling or a shorter search term."
        )

else:

    st.caption(
        "Enter at least two characters in the search box "
        "to find a medicine."
    )


if selected_index is not None:

    selected = medicines.iloc[selected_index]

    st.divider()

    st.subheader(display_value(selected.get("name")))

    manufacturer = display_value(
        selected.get("manufacturer")
    )

    medicine_id = display_value(
        selected.get("medicine_id")
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Listed Price",
            format_inr(selected.get("price"))
        )

    with col2:
        st.metric(
            "Price per Unit",
            format_inr(selected.get("price_per_unit"))
        )

    with col3:
        st.metric(
            "Medicine ID",
            medicine_id
        )

    st.write("")

    detail_col1, detail_col2 = st.columns(2)

    with detail_col1:

        st.markdown("**Medicine information**")

        detail_line("Manufacturer", manufacturer)

        detail_line(
            "Composition 1",
            display_value(selected.get("composition1"))
        )

        detail_line(
            "Composition 2",
            display_value(selected.get("composition2"))
        )

        dosage_form = selected.get(
            "dosage_form_normalized",
            selected.get("dosage_form")
        )

        detail_line("Dosage form", display_value(dosage_form))

        detail_line(
            "Formulation",
            display_value(selected.get("formulation_detail"))
        )

    with detail_col2:

        st.markdown("**Packaging and pricing**")

        detail_line(
            "Pack size",
            display_value(selected.get("pack_size"))
        )

        detail_line(
            "Pack quantity",
            format_number(selected.get("pack_quantity"))
        )

        detail_line(
            "Pack unit",
            display_value(selected.get("pack_unit"))
        )

        detail_line(
            "Delivery form",
            display_value(selected.get("delivery_form"))
        )

        detail_line(
            "Price eligible",
            "Yes" if bool(selected.get("price_eligible")) else "No"
        )

    st.divider()

    st.subheader("Potential savings")

    savings_col1, savings_col2 = st.columns(2)

    with savings_col1:

        st.metric(
            "Savings per Pack",
            format_inr(selected.get("savings_per_pack"))
        )

    with savings_col2:

        savings_percent = selected.get("savings_percent")

        if is_missing(savings_percent):
            savings_display = "Not available"
        else:
            savings_display = f"{float(savings_percent):.2f}%"

        st.metric(
            "Savings Percentage",
            savings_display
        )

    st.caption(
        "Savings are calculated from the processed comparison "
        "group and are estimates, not guaranteed savings."
    )

    st.divider()

    st.subheader("Price-comparison records")

    selected_group = selected.get("price_group_key")

    if is_missing(selected_group) or not str(selected_group).strip():

        st.warning(
            "A valid price-comparison group is not available "
            "for this medicine record."
        )

    elif not bool(selected.get("price_eligible")):

        st.warning(
            "This record is not eligible for price comparison "
            "in the processed dataset."
        )

    else:

        same_group = medicines[
            medicines["price_group_key"].eq(selected_group)
        ].copy()

        same_group = same_group[
            same_group["price_eligible"].fillna(False)
        ].copy()

        if "is_discontinued" in same_group.columns:

            same_group = same_group[
                ~same_group["is_discontinued"].fillna(True)
            ]

        same_group = same_group[
            same_group["price_per_unit"].notna()
        ]

        same_group = same_group.sort_values(
            by=["price_per_unit", "price"],
            ascending=[True, True],
            na_position="last"
        )

        same_group = same_group.drop_duplicates(
            subset=["medicine_id"]
        )

        other_records = same_group[
            same_group["medicine_id"]
            != selected.get("medicine_id")
        ]

        if other_records.empty:

            st.info(
                "No other eligible price-comparison records "
                "were found for this medicine in the current dataset."
            )

        else:

            st.success(
                f"Found {len(other_records)} other eligible "
                "records in the same price-comparison group."
            )

        if not same_group.empty:

            display_df = pd.DataFrame()

            display_df["Medicine"] = same_group["name"]

            display_df["Manufacturer"] = (
                same_group["manufacturer"]
                if "manufacturer" in same_group.columns
                else "Not available"
            )

            display_df["Pack Size"] = (
                same_group["pack_size"]
                if "pack_size" in same_group.columns
                else "Not available"
            )

            display_df["Pack Unit"] = (
                same_group["pack_unit"]
                if "pack_unit" in same_group.columns
                else "Not available"
            )

            display_df["Listed Price (₹)"] = (
                same_group["price"]
            )

            display_df["Price per Unit (₹)"] = (
                same_group["price_per_unit"]
            )

            display_df["Potential Savings per Pack (₹)"] = (
                same_group["savings_per_pack"]
                if "savings_per_pack" in same_group.columns
                else pd.NA
            )

            display_df["Potential Savings (%)"] = (
                same_group["savings_percent"]
                if "savings_percent" in same_group.columns
                else pd.NA
            )

            display_df["Selected Medicine"] = (
                same_group["medicine_id"]
                == selected.get("medicine_id")
            ).map({
                True: "Yes",
                False: "No"
            })

            numeric_display_columns = [
                "Listed Price (₹)",
                "Price per Unit (₹)",
                "Potential Savings per Pack (₹)",
                "Potential Savings (%)"
            ]

            for column in numeric_display_columns:

                display_df[column] = display_df[column].apply(
                    lambda value: (
                        format_number(value)
                        if not is_missing(value)
                        else "Not available"
                    )
                )

            st.dataframe(
                display_df,
                use_container_width=True,
                hide_index=True
            )

            st.markdown("##### Price per unit comparison")

            chart_df = same_group[
                ["name", "price_per_unit"]
            ].dropna().copy()

            if not chart_df.empty:

                chart_df = chart_df.set_index("name")

                st.bar_chart(
                    chart_df,
                    use_container_width=True
                )

        with st.expander("Understand the comparison criteria"):

            st.write(
                "These records were retrieved using the "
                "price_group_key generated by the existing "
                "Phase 4 processing pipeline."
            )

            st.write(
                "The grouping incorporates the processed "
                "ingredient identity, strength, formulation "
                "and relevant form and pack-unit distinctions."
            )

            st.write(
                "The application does not independently establish "
                "clinical equivalence or recommend substitution."
            )

    st.divider()

    st.markdown(
        """
        <div class='disclaimer-box'>
            <strong>Medical disclaimer</strong>
            This application can identify and compare medicines that
            share a matching composition and strength, based on the
            dataset. It cannot determine whether a medicine is medically
            suitable for any particular person. Similarity in composition
            or dataset matching attributes does not establish that two
            medicines are clinically interchangeable. This app is for
            informational and educational purposes only. Consult a
            qualified doctor or pharmacist before changing medicines.
            <br><br>
            Price information comes from the project's processed dataset.
            Actual prices and availability may vary.
        </div>
        """,
        unsafe_allow_html=True
    )


st.divider()

st.caption(
    "Cheaper Medicine Finder | Built with Python, Pandas and Streamlit"
)