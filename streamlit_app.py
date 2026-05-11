import streamlit as st

 

# --- Page Configuration ---

st.set_page_config(page_title="E-8 Transition Planner", page_icon="🦅", layout="centered")

 

# --- Session State for Saving Data (Required for Web Apps) ---

if 'saved_properties' not in st.session_state:

    st.session_state.saved_properties = []

 

# --- Baseline Financials (Estimated 2027) ---

E8_PENSION = 3700.00

VA_DISABILITY = 4158.00

TOTAL_BASE_INCOME = E8_PENSION + VA_DISABILITY

INTEREST_RATE = 0.06  # 6.0% VA Loan Estimate

 

st.title("🦅 E-8 / FSO Retirement Planner")

st.markdown("Plan your transition, track academics, and calculate VA housing costs.")

 

# --- Create Tabs ---

tab_school, tab_housing, tab_career = st.tabs(["🎓 School (UHM BAM)", "🏠 Housing (Hawaii)", "🇺🇸 Career (FSO)"])

 

# ==========================================

# TAB 1: SCHOOL

# ==========================================

with tab_school:

    st.header("Academic Plan: UHM BA-MA")

   

    default_school_plan = """--- PHASE 1: FOUNDATION (Fall 2027 - Spring 2028) ---

- Fall 2027: Chinese 101 + UHM 300-level Core

- Spring 2028: Chinese 102 + UHM 300/400-level Core

  * Action: Apply for Summer FLAS Fellowship

 

--- PHASE 2: IMMERSION (Summer 2028) ---

- Summer 2028: NTU ICLP (Taipei) 8-Week Intensive

  * Status: Fulfills BA Language Requirement + Protects Wife's Green Card.

 

--- PHASE 3: MASTER'S TRANSITION (Fall 2028 - Spring 2029) ---

- Fall 2028: Finish BA Core, Double-Count 600-level Grad courses

- Spring 2029: Wife applies for US Citizenship (N-400)

 

--- PHASE 4: FINALIZATION (Fall 2029 - Spring 2030) ---

- Fall 2029: Take FSOT (October)

- Spring 2030: Graduate with MA in Asian Studies. Take State Dept Language Exam."""

   

    # Text area allows you to edit the text directly on the app

    st.text_area("Update your academic phases below:", value=default_school_plan, height=350)

 

# ==========================================

# TAB 2: HOUSING

# ==========================================

with tab_housing:

    st.success(f"**Guaranteed Monthly Income: ${TOTAL_BASE_INCOME:,.2f}** (E-8 Pension + 100% VA)")

   

    st.subheader("VA Loan Mortgage Estimator")

    st.caption("30-Year Fixed | 0% Down | 6.0% Interest Estimate")

   

    # Slider for Home Price

    home_price = st.slider("Select Home Price ($):", min_value=100000, max_value=1000000, value=700000, step=10000)

   

    # Mortgage Math

    r = INTEREST_RATE / 12

    n = 30 * 12

    if r > 0:

        mortgage = home_price * (r * (1 + r)**n) / ((1 + r)**n - 1)

    else:

        mortgage = home_price / n

       

    taxes = 50.00  # 100% VA property tax exemption buffer

    insurance_hoa = 800.00 # Standard Honolulu condo HOA buffer

    total_payment = mortgage + taxes + insurance_hoa

    remaining_income = TOTAL_BASE_INCOME - total_payment

   

    # Display Metrics beautifully

    col1, col2, col3 = st.columns(3)

    col1.metric("P&I Mortgage", f"${mortgage:,.2f}")

    col2.metric("Taxes/Ins/HOA", f"${taxes + insurance_hoa:,.2f}")

    col3.metric("Total Housing Cost", f"${total_payment:,.2f}")

   

    if remaining_income > 0:

        st.info(f"Remaining Base Income (Excluding MHA): **${remaining_income:,.2f} / mo**")

    else:

        st.error(f"Income Deficit: **${remaining_income:,.2f} / mo**")

       

    st.divider()

   

    # Saved Properties Section

    st.subheader("Saved Properties")

   

    with st.form("property_form", clear_on_submit=True):

        c1, c2 = st.columns([3, 1])

        with c1:

            prop_url = st.text_input("Property Link or Address")

        with c2:

            prop_cost = st.number_input("Est. $/mo", min_value=0, step=100)

           

        submit_btn = st.form_submit_button("Save Property")

        if submit_btn and prop_url:

            st.session_state.saved_properties.append({"url": prop_url, "cost": prop_cost})

            st.rerun() # Refresh to show new property

           

    # Display saved properties

    if st.session_state.saved_properties:

        for i, prop in enumerate(st.session_state.saved_properties):

            st.markdown(f"- **${prop['cost']:,.2f}/mo** | [{prop['url']}]({prop['url']})")

    else:

        st.caption("No properties saved yet.")

 

# ==========================================

# TAB 3: CAREER

# ==========================================

with tab_career:

    st.header("Foreign Service Officer (FSO) Pipeline")

   

    career_markdown = """

### Pipeline Milestones

- [ ] **October 2029:** Pass the Foreign Service Officer Test (FSOT)

- [ ] **Late 2029:** Qualifications Evaluation Panel (QEP) Review

- [ ] **Early 2030:** Pass Foreign Service Oral Assessment (FSOA) in D.C.

- [ ] **Veterans Preference:** Apply 100% Disabled E-8 Points

- [ ] **Language Bonus:** Pass Mandarin Phone / In-Person Exam

- [ ] **Security:** DSS Clearance Crossover (Expedited via active TS/SCI)

- [ ] **Mid-2030:** Enter A-100 Orientation Class

 

### Financial Outlook

As an FSO, you will earn a civilian salary **ON TOP** of your military pension and VA disability. Your 20 years of active duty service counts toward your federal civilian leave accrual rate, meaning you start earning **8 hours of leave per pay period** on day one.

"""

    st.markdown(career_markdown)
