
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Meeting Notes Action Item Extractor",
    page_icon="📝",
    layout="wide"
)

# Main title
st.title("📝 Meeting Notes Action Item Extractor")

st.write(
    "Upload your meeting notes CSV file to extract action items, "
    "summaries, and unanswered questions using AI."
)

st.divider()

# Upload CSV file
st.subheader("1. Upload Meeting Notes")

uploaded_file = st.file_uploader(
    "Choose your meeting_notes.csv file",
    type=["csv"]
)

# Required columns
required_columns = [
    "meeting_id",
    "meeting_date",
    "team",
    "attendees",
    "notes"
]

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        # Check required columns
        missing_columns = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing_columns:
            st.error(
                f"Missing required columns: {missing_columns}"
            )

        elif df.empty:
            st.warning("The uploaded CSV file is empty.")

        else:
            st.success("CSV file uploaded successfully!")

            # Convert meeting date
            df["meeting_date"] = pd.to_datetime(
                df["meeting_date"], errors="coerce"
            )

            # Meeting preview
            st.subheader("2. Meeting Notes Preview")
            st.dataframe(df, use_container_width=True)

            st.write("Total meetings:", len(df))

            st.divider()

            # Team and date filters
            st.subheader("3. Filter Meetings")

            teams = ["All Teams"] + sorted(
                df["team"].dropna().unique().tolist()
            )

            selected_team = st.selectbox(
                "Select Team",
                teams
            )

            valid_dates = df["meeting_date"].dropna()

            filtered_df = df.copy()

            if selected_team != "All Teams":
                filtered_df = filtered_df[
                    filtered_df["team"] == selected_team
                ]

            if not valid_dates.empty:

                start_date = valid_dates.min().date()
                end_date = valid_dates.max().date()

                date_range = st.date_input(
                    "Select Meeting Date Range",
                    value=(start_date, end_date)
                )

                if len(date_range) == 2:
                    filtered_df = filtered_df[
                        filtered_df["meeting_date"].dt.date.between(
                            date_range[0],
                            date_range[1]
                        )
                    ]

            else:
                st.warning("No valid meeting dates found.")

            # Display filtered results
            st.subheader("4. Filtered Meeting Results")

            st.dataframe(
                filtered_df,
                use_container_width=True
            )

            st.success(
                f"Total filtered meetings: {len(filtered_df)}"
            )

    except Exception as e:
        st.error(f"Unable to read the CSV file: {e}")

else:
    st.info("Please upload your meeting_notes.csv file.")
