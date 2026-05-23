import streamlit as st


def apply_global_theme() -> None:
    st.markdown(
        """
        <style>
        :root {
            --ink: #17211f;
            --muted: #6d7771;
            --line: #ded8cc;
            --paper: #fffdf8;
            --wash: #f6f3ed;
            --green: #0f5b4b;
            --green-2: #17463d;
            --gold: #b88746;
            --blue: #2f6f8f;
            --shadow: 0 18px 55px rgba(27, 38, 35, 0.10);
        }

        .stApp {
            background:
                radial-gradient(circle at 8% 4%, rgba(184, 135, 70, .12), transparent 26rem),
                linear-gradient(180deg, #f8f5ee 0%, #f2eee6 100%);
            color: var(--ink);
        }

        .block-container {
            max-width: 1240px;
            padding-top: 1.8rem !important;
            padding-bottom: 3.5rem !important;
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #163b34 0%, #102b27 100%);
            border-right: 1px solid rgba(255,255,255,.08);
        }

        [data-testid="stSidebar"] * {
            color: rgba(255, 255, 255, .86);
        }

        [data-testid="stSidebar"] a {
            border-radius: 8px;
            margin: .15rem .35rem;
        }

        [data-testid="stSidebar"] a:hover {
            background: rgba(255, 255, 255, .10);
        }

        h1, h2, h3 {
            color: var(--ink);
            letter-spacing: 0;
        }

        h1 {
            font-weight: 850;
        }

        h2, h3 {
            font-weight: 780;
        }

        div[data-testid="stMetric"] {
            background: rgba(255, 253, 248, .82);
            border: 1px solid rgba(222, 216, 204, .92);
            border-radius: 8px;
            padding: .9rem 1rem;
            box-shadow: 0 10px 28px rgba(27, 38, 35, .06);
        }

        div[data-testid="stForm"],
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: rgba(255, 253, 248, .82);
            border: 1px solid rgba(222, 216, 204, .92);
            border-radius: 8px;
            box-shadow: 0 12px 34px rgba(27, 38, 35, .07);
        }

        div[data-testid="stDataFrame"],
        div[data-testid="stDataEditor"] {
            border: 1px solid rgba(222, 216, 204, .92);
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 14px 34px rgba(27, 38, 35, .07);
        }

        .stButton > button,
        .stDownloadButton > button,
        [data-testid="stFormSubmitButton"] button {
            border-radius: 8px;
            border: 1px solid rgba(15, 91, 75, .28);
            background: linear-gradient(180deg, #136553 0%, #0f5145 100%);
            color: white;
            font-weight: 760;
            box-shadow: 0 10px 22px rgba(15, 91, 75, .16);
        }

        .stButton > button:hover,
        .stDownloadButton > button:hover,
        [data-testid="stFormSubmitButton"] button:hover {
            border-color: rgba(184, 135, 70, .55);
            color: white;
            transform: translateY(-1px);
        }

        div[data-baseweb="select"] > div,
        input,
        textarea {
            border-radius: 8px !important;
            border-color: rgba(23, 33, 31, .16) !important;
            background-color: rgba(255, 253, 248, .95) !important;
        }

        hr {
            border-color: rgba(222, 216, 204, .75);
            margin: 1.8rem 0;
        }

        .admin-hero {
            position: relative;
            overflow: hidden;
            padding: 2.05rem 2.15rem;
            border: 1px solid rgba(222, 216, 204, .95);
            border-radius: 8px;
            background:
                linear-gradient(135deg, rgba(15, 91, 75, .98) 0%, rgba(23, 70, 61, .96) 58%, rgba(20, 48, 43, .98) 100%);
            box-shadow: var(--shadow);
        }

        .admin-hero::after {
            content: "";
            position: absolute;
            right: 2rem;
            top: 1.5rem;
            width: 9rem;
            height: 9rem;
            border: 1px solid rgba(184, 135, 70, .26);
            transform: rotate(12deg);
        }

        .hero-kicker {
            color: rgba(255, 255, 255, .72);
            font-size: .82rem;
            font-weight: 800;
            letter-spacing: .08em;
            text-transform: uppercase;
        }

        .hero-title {
            position: relative;
            z-index: 1;
            max-width: min(35rem, 62%);
            margin-top: .45rem;
            color: white;
            font-size: clamp(2.15rem, 5vw, 4.25rem);
            line-height: 1.02;
            font-weight: 900;
        }

        .hero-copy {
            position: relative;
            z-index: 1;
            max-width: min(31rem, 56%);
            margin-top: .8rem;
            color: rgba(255, 255, 255, .78);
            font-size: 1.02rem;
            line-height: 1.75;
        }

        .hero-side {
            position: absolute;
            right: 2.1rem;
            bottom: 2rem;
            width: min(31vw, 22rem);
            padding: .9rem 1rem;
            border: 1px solid rgba(255, 255, 255, .16);
            border-radius: 8px;
            background: rgba(255, 255, 255, .08);
            color: white;
        }

        .hero-side-title {
            color: rgba(255, 255, 255, .92);
            font-size: .9rem;
            font-weight: 850;
        }

        .hero-side-line {
            margin-top: .55rem;
            color: rgba(255, 255, 255, .72);
            font-size: .92rem;
            line-height: 1.6;
        }

        .section-label {
            margin: 1.65rem 0 .8rem;
            color: var(--green-2);
            font-size: .86rem;
            font-weight: 860;
            letter-spacing: .08em;
            text-transform: uppercase;
        }

        .tool-card {
            min-height: 154px;
            padding: 1.05rem 1.05rem .95rem;
            border: 1px solid rgba(222, 216, 204, .96);
            border-radius: 8px;
            background: rgba(255, 253, 248, .86);
            box-shadow: 0 12px 30px rgba(27, 38, 35, .07);
        }

        .tool-card:hover {
            border-color: rgba(15, 91, 75, .28);
            box-shadow: 0 16px 36px rgba(27, 38, 35, .10);
        }

        .tool-title {
            color: var(--ink);
            font-size: 1.06rem;
            font-weight: 850;
        }

        .tool-head {
            display: flex;
            align-items: flex-start;
            justify-content: space-between;
            gap: .75rem;
        }

        .tool-date {
            flex: 0 0 auto;
            padding-top: .12rem;
            color: var(--muted);
            font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
            font-size: .74rem;
            font-weight: 760;
        }

        .tool-meta {
            margin-top: .45rem;
            color: var(--muted);
            font-size: .88rem;
            line-height: 1.55;
        }

        .tool-tag {
            display: inline-block;
            margin-top: .9rem;
            padding: .25rem .55rem;
            border: 1px solid rgba(184, 135, 70, .35);
            border-radius: 999px;
            color: #8a622f;
            background: rgba(184, 135, 70, .08);
            font-size: .76rem;
            font-weight: 760;
        }

        .quote-strip {
            margin-top: 1.4rem;
            padding: .9rem 1.1rem;
            border-left: 4px solid var(--gold);
            background: rgba(255, 253, 248, .68);
            color: #4a544f;
            font-family: "Songti SC", "SimSun", serif;
            font-weight: 650;
        }

        @media (max-width: 900px) {
            .admin-hero {
                background: linear-gradient(180deg, rgba(15, 91, 75, .98), rgba(23, 70, 61, .96));
            }
            .hero-side {
                position: relative;
                right: auto;
                bottom: auto;
                width: auto;
                margin-top: 1.1rem;
                color: white;
            }
            .hero-title,
            .hero-copy {
                max-width: none;
            }
            .hero-side-title,
            .hero-side-line {
                color: rgba(255, 255, 255, .78);
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
