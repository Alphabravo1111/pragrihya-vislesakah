import streamlit as st

# ------------------------------------------------------------
# प्रगृह्यविश्लेषकः | Pragṛhya Viśleṣakaḥ
# Version 1: Sūtra Explorer + guided rule demonstration
# ------------------------------------------------------------

st.set_page_config(
    page_title="प्रगृह्यविश्लेषकः",
    page_icon="📜",
    layout="wide",
)

# Solid, simple colour palette
NAVY = "#14263D"
TEAL = "#087E78"
GOLD = "#D8A84E"
CREAM = "#F7F4EC"

st.markdown(
    f"""
    <style>
      .stApp {{ background: {CREAM}; }}
      [data-testid="stHeader"] {{ background: transparent; }}
      .hero {{
        background: {NAVY};
        padding: 2rem 2.2rem;
        border-radius: 16px;
        color: white;
        margin-bottom: 1.2rem;
      }}
      .hero h1 {{
        color: white;
        font-size: 2.35rem;
        margin-bottom: .2rem;
      }}
      .hero p {{ color: #DCE8E8; margin-bottom: 0; }}
      .sutra-card {{
        background: white;
        border-left: 6px solid {TEAL};
        border-radius: 10px;
        padding: 1.1rem 1.25rem;
        margin: .5rem 0 1rem 0;
      }}
      .sutra-number {{
        color: {TEAL};
        font-size: .85rem;
        font-weight: 700;
        letter-spacing: .04em;
      }}
      .sutra-text {{
        color: {NAVY};
        font-size: 1.55rem;
        font-weight: 700;
        margin: .25rem 0;
      }}
      .small-note {{ color: #5B6877; font-size: .88rem; }}
      div.stButton > button {{
        background: {TEAL};
        color: white;
        border: 0;
        border-radius: 8px;
      }}
    </style>
    """,
    unsafe_allow_html=True,
)

# The short English descriptions are navigation aids, not substitutes
# for the full Kāśikā explanation. Verify exact conditions and examples
# against the edition prescribed for the seminar before publishing.
SUTRAS = [
    {
        "number": "1.1.11",
        "sutra": "ईदूदेद्द्विवचनं प्रगृह्यम्",
        "topic": "Dual forms",
        "summary": "The specified ī, ū and e endings in the dual receive Pragṛhya-saṃjñā.",
        "keywords": "ई ऊ ए द्विवचन dual",
        "kashika": "यहाँ अपनी निर्धारित काशिकावृत्ति-पाठ्यपुस्तक से मूल व्याख्या जोड़ें।",
        "examples": ["कवी", "माले", "वधू"],
        "note": "A form must satisfy the grammatical conditions; a final vowel alone is not enough.",
    },
    {
        "number": "1.1.12",
        "sutra": "अदसो मात्",
        "topic": "Forms of अदस्",
        "summary": "A Pragṛhya rule concerning specified forms of अदस् and the stated m-ending condition.",
        "keywords": "अदस् मत् मकार",
        "kashika": "काशिकावृत्तेः मूलपाठः अत्र योजनीयः।",
        "examples": ["अमी", "अमू"],
        "note": "Record the exact scope, examples and counterexamples from Kāśikā here.",
    },
    {
        "number": "1.1.13",
        "sutra": "शे",
        "topic": "The affix शि",
        "summary": "A Pragṛhya rule connected with the grammatical element शि.",
        "keywords": "शि शे affix",
        "kashika": "काशिकावृत्तेः मूलपाठः अत्र योजनीयः।",
        "examples": [],
        "note": "The inherited context and the exact form of the rule should be shown with the Kāśikā passage.",
    },
    {
        "number": "1.1.14",
        "sutra": "निपात एकाजनाङ्",
        "topic": "Indeclinables",
        "summary": "A rule concerning a specified class of nipātas, with the stated exclusion.",
        "keywords": "निपात एकाच् आङ् indeclinable",
        "kashika": "काशिकावृत्तेः मूलपाठः अत्र योजनीयः।",
        "examples": [],
        "note": "Do not infer eligibility from spelling alone; the nipāta classification and exclusions matter.",
    },
    {
        "number": "1.1.15",
        "sutra": "ओत्",
        "topic": "ओ-ending nipātas",
        "summary": "A further Pragṛhya rule concerning the specified ओ-ending nipātas.",
        "keywords": "ओत् ओ निपात",
        "kashika": "काशिकावृत्तेः मूलपाठः अत्र योजनीयः।",
        "examples": [],
        "note": "Add the Kāśikā's examples and the precise interpretation of ओत्.",
    },
    {
        "number": "1.1.16",
        "sutra": "सम्बुद्धौ शाकल्यस्येतावनार्षे",
        "topic": "Vocative and Śākalya's view",
        "summary": "A context-specific rule associated with vocative usage and Śākalya's view.",
        "keywords": "सम्बुद्धि शाकल्य इति अनार्ष",
        "kashika": "काशिकावृत्तेः मूलपाठः अत्र योजनीयः।",
        "examples": [],
        "note": "The conditions, optionality and inherited context must be represented precisely.",
    },
    {
        "number": "1.1.17",
        "sutra": "उञः",
        "topic": "The particle उञ्",
        "summary": "A Pragṛhya rule concerning the particle उञ्, interpreted with the relevant carried-forward context.",
        "keywords": "उञ् particle nipāta",
        "kashika": "काशिकावृत्तेः मूलपाठः अत्र योजनीयः।",
        "examples": [],
        "note": "Check the Kāśikā explanation and the scope of anuvṛtti before encoding this rule.",
    },
    {
        "number": "1.1.18",
        "sutra": "ऊँ",
        "topic": "The particle ऊँ",
        "summary": "A Pragṛhya rule concerning ऊँ, with the relevant inherited grammatical context.",
        "keywords": "ऊँ particle",
        "kashika": "काशिकावृत्तेः मूलपाठः अत्र योजनीयः।",
        "examples": [],
        "note": "Add the exact Kāśikā explanation and textual examples before treating this as an automated rule.",
    },
    {
        "number": "1.1.19",
        "sutra": "ईदूतौ च सप्तम्यर्थे",
        "topic": "Locative sense",
        "summary": "A rule concerning specified ī and ū forms in the locative sense.",
        "keywords": "ई ऊ सप्तमी locative",
        "kashika": "काशिकावृत्तेः मूलपाठः अत्र योजनीयः।",
        "examples": [],
        "note": "The locative meaning is a grammatical condition; the final vowel by itself is insufficient.",
    },
]

st.markdown(
    """
    <div class="hero">
      <h1>प्रगृह्यविश्लेषकः</h1>
      <h3 style="color:#D8A84E; margin-top:0;">PRAGṚHYA VIŚLEṢAKAḤ</h3>
      <p>A simple interactive explorer of the Pragṛhya Sūtras in the Kāśikā.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

tab1, tab2, tab3 = st.tabs(
    ["सूत्रान्वेषणम्  |  Sūtra Explorer", "प्रगृह्यपरीक्षा  |  Guided Checker", "परियोजना  |  About"]
)

with tab1:
    st.subheader("Explore the nine Pragṛhya Sūtras")
    st.write("Select a sūtra to view its topic, short guide and space for the Kāśikā explanation.")

    query = st.text_input(
        "Search by sūtra number, Sanskrit text or keyword",
        placeholder="उदा. 1.1.11, द्विवचनम्, निपातः ..."
    ).strip().lower()

    filtered = []
    for item in SUTRAS:
        searchable = " ".join([
            item["number"], item["sutra"], item["topic"],
            item["summary"], item["keywords"]
        ]).lower()
        if query in searchable:
            filtered.append(item)

    left, right = st.columns([1, 1.7], gap="large")

    with left:
        st.markdown("#### सूत्रसूची")
        options = [f'{x["number"]}  |  {x["sutra"]}' for x in filtered]
        if options:
            chosen_label = st.radio("Choose a sūtra", options, label_visibility="collapsed")
            chosen = filtered[options.index(chosen_label)]
        else:
            chosen = None
            st.info("No matching sūtra. Try another search.")

    with right:
        if chosen:
            st.markdown(
                f"""
                <div class="sutra-card">
                  <div class="sutra-number">AṢṬĀDHYĀYĪ {chosen['number']}</div>
                  <div class="sutra-text">{chosen['sutra']}</div>
                  <div><b>Topic:</b> {chosen['topic']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown("**Short explanation | संक्षिप्तपरिचयः**")
            st.write(chosen["summary"])

            st.markdown("**Kāśikā reference | काशिकावृत्तिः**")
            st.info(chosen["kashika"])

            if chosen["examples"]:
                st.markdown("**Starter examples | उदाहरणानि**")
                st.write(" · ".join(chosen["examples"]))
            else:
                st.caption("Examples will be added after checking the prescribed Kāśikā text.")

            st.warning(chosen["note"])

with tab2:
    st.subheader("Guided Pragṛhya check")
    st.write(
        "This first prototype demonstrates the logic of Sūtra 1.1.11 only. "
        "It does not claim to identify every Pragṛhya form automatically."
    )
    word = st.text_input("Enter a Sanskrit form", placeholder="कवी")
    is_dual = st.selectbox(
        "Is the form grammatically dual (द्विवचनम्)?",
        ["Choose...", "Yes", "No"]
    )
    if st.button("Check 1.1.11"):
        if not word.strip() or is_dual == "Choose...":
            st.warning("Enter a form and select its grammatical number.")
        elif is_dual == "Yes" and word.strip().endswith(("ई", "ऊ", "ए")):
            st.success("Possible match for 1.1.11: ईदूदेद्द्विवचनं प्रगृह्यम्")
            st.write(
                "The entered form ends in ई / ऊ / ए and you identified it as dual. "
                "Confirm the actual morphological form and the relevant Kāśikā conditions."
            )
        else:
            st.info(
                "The entered information does not satisfy this simplified check for 1.1.11. "
                "Other Pragṛhya Sūtras may still be relevant."
            )

    st.caption(
        "Important: this is a guided demonstration, not a full morphological analyser. "
        "The remaining eight rules will be encoded only after their conditions are transcribed and verified."
    )

with tab3:
    st.subheader("परियोजनायाः परिचयः | Project overview")
    st.markdown(
        """
        **Central idea:** To organise the nine Pragṛhya Sūtras (Aṣṭādhyāyī 1.1.11–1.1.19)
        as a searchable, explainable and rule-based learning tool.

        **मुख्य उद्देश्यानि | Objectives**
        - Present all nine sūtras in one simple interface.
        - Connect each sūtra with its Kāśikā explanation.
        - Display examples, counterexamples and grammatical conditions.
        - Demonstrate how explicit grammatical conditions can be represented in Python.
        - Support revision through search and short quizzes.

        **Scope limitation:** This is a focused Pragṛhya explorer, not a complete Sanskrit parser
        or a complete implementation of the Aṣṭādhyāyī.
        """
    )
    st.markdown("---")
    st.caption("Version 1.0 • Python + Streamlit • Sanskrit / English")

st.markdown("---")
st.caption("प्रगृह्यविश्लेषकः  |  A learning prototype. Verify all rule details against the prescribed Kāśikā edition.")
