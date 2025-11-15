import streamlit as st
import time

# --- Game Configuration & Core Concepts ---

# This dictionary defines the "Brownfield" problem.
# It maps the legacy protocol to the correct gateway solution from Chapter 5.
LEGACY_MACHINES = {
    "CAL-STATION-01 (RS232 Serial)": {
        "protocol": "RS232 Serial",
        "solution": "Serial-to-Ethernet Gateway",
        "concept": "Legacy point-to-point protocols are non-IP and must be translated by a gateway.",
        "status": "Offline",
    },
    "ASSEMBLY-LINE-A (Field Bus)": {
        "protocol": "Field Bus",
        "solution": "Field Bus Encapsulator",
        "concept": "Proprietary bus systems are non-IP. Their data must be 'wrapped' (encapsulated) by a gateway to travel over an IP network.",
        "status": "Offline",
    },
    "PRESSURE-TEST-BAY (4-20ma Loop)": {
        "protocol": "4-20ma Current Loop",
        "solution": "Analogue-to-Digital Gateway",
        "concept": "Analogue signals (like 4-20ma) are the most challenging. They require a gateway to perform a physical A-to-D conversion.",
        "status": "Offline",
    },
    "CNC-ROUTER-04 (Industrial Ethernet)": {
        "protocol": "Industrial Ethernet",
        "solution": "No Gateway Needed (Native IP)",
        "concept": "Modern industrial protocols are already IP-based and can connect directly to the Ethernet network.",
        "status": "Offline",
    }
}

# These are the incorrect options for the Brownfield challenge
GATEWAY_OPTIONS = [
    "Select Solution...",
    "Serial-to-Ethernet Gateway",
    "Field Bus Encapsulator",
    "Analogue-to-Digital Gateway",
    "No Gateway Needed (Native IP)",
    "Plug into a Wi-Fi Router",  # A distractor
]

# --- Helper Functions ---

def initialize_session_state():
    """Sets up the initial game state."""
    if "page" not in st.session_state:
        st.session_state.page = "Home"
    
    if "machine_selections" not in st.session_state:
        # This will store the player's choices for the brownfield
        st.session_state.machine_selections = {machine: None for machine in LEGACY_MACHINES}

    if "machines_online" not in st.session_state:
        st.session_state.machines_online = 0

    if "greenfield_choice" not in st.session_state:
        st.session_state.greenfield_choice = None

def navigate_to(page_name):
    """Utility function to change the game page."""
    st.session_state.page = page_name
    st.rerun()

# --- Game Pages ---

def show_home_page():
    """Displays the game's title screen and introduction."""
    st.title("The IIoT Integrator: A Chapter 5 Simulation 🏭")
    st.image("https://i.imgur.com/v82HqfL.png") # Placeholder image for a factory
    
    st.markdown("""
    You are **Sarah Jenkins, Director of Operations** at Precision-Flow Dynamics. 
    
    Your 60-year-old company is losing business to "smarter" competitors.
    Your mandate is to **digitize your factory** and **launch a new "smart" service**.
    
    This game is in two parts, just like your challenge:
    1.  **The "Brownfield" Factory:** Connect your existing legacy machines.
    2.  **The "Greenfield" Service:** Design a new wireless network for your customer's sites.
    
    Your choices will determine if PFD succeeds or fails. Good luck.
    """)
    st.button("Start Integration (Problem 1: The Factory)", on_click=navigate_to, args=("Brownfield",))

def show_brownfield_page():
    """Displays the 'Brownfield' challenge: connecting legacy machines."""
    st.title("Problem 1: The 'Brownfield' Factory")
    st.markdown("""
    Your goal is to get all legacy machines on the IP network. 
    Choose the correct **Gateway Solution** for each machine based on its protocol.
    """)
    st.info("This simulates the core challenge of **heterogeneous proximity networks** from Chapter 5.", icon="💡")

    machines_correct = 0
    
    for machine, details in LEGACY_MACHINES.items():
        st.subheader(machine)
        
        # Get the player's choice from the selectbox
        selection = st.selectbox(
            f"Select gateway for {details['protocol']}:",
            options=GATEWAY_OPTIONS,
            key=f"select_{machine}"
        )
        
        # Store the selection in session state
        st.session_state.machine_selections[machine] = selection
        
        # Check if the player's choice is correct and provide feedback
        if selection == details["solution"]:
            st.success(f"**ONLINE:** Correct! {details['concept']}")
            machines_correct += 1
        elif selection is not None and selection != "Select Solution...":
            st.error(f"**OFFLINE:** Incorrect. A '{selection}' is not compatible with a {details['protocol']} machine.")
        else:
            st.warning("**OFFLINE:** Awaiting solution...")
        
        st.divider()

    st.session_state.machines_online = machines_correct
    
    # --- Progress and Navigation ---
    st.header("Integration Progress")
    progress = st.session_state.machines_online / len(LEGACY_MACHINES)
    st.progress(progress)
    st.write(f"**{st.session_state.machines_online} of {len(LEGACY_MACHINES)} machines are online.**")

    if progress == 1.0:
        st.balloons()
        st.success("All factory machines are connected! You've solved the 'Brownfield' problem.")
        st.button("Go to Problem 2: The New Service", on_click=navigate_to, args=("Greenfield",))

def show_greenfield_page():
    """Displays the 'Greenfield' challenge: choosing a WSN protocol."""
    st.title("Problem 2: The 'Greenfield' PdM Service")
    st.markdown("""
    Now for the new service. You must deploy **low-power wireless sensors** at customer sites. 
    This is a "Greenfield" design—you can choose the best new technology.
    
    This is the **critical strategic choice** from Chapter 5. Your decision will have 10-year consequences.
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.header("Option 1: The 'Walled Garden'")
        st.subheader("Protocol: ZigBee")
        st.markdown("""
        * **How it works:** A mature, reliable standard (IEEE 802.15.4) that creates a robust **mesh network**.
        * **PRO:** Very reliable for control, mature technology, easy to deploy.
        * **CON (The "Walled Garden"):** It is **NOT an IP protocol**. It requires a complex, proprietary **Gateway** to translate data for the cloud.
        * **RISK:** High **Vendor Lock-in**. You are dependent on the gateway manufacturer forever.
        """)
        if st.button("Choose ZigBee", use_container_width=True):
            st.session_state.greenfield_choice = "ZigBee"
            navigate_to("Simulation")
            
    with col2:
        st.header("Option 2: The 'Future-Proof'")
        st.subheader("Protocol: 6LoWPAN / IPv6")
        st.markdown("""
        * **How it works:** A protocol that enables **IPv6 over low-power networks**.
        * **PRO:** "IP-to-the-edge." Every sensor gets a unique, public **IPv6 address**. It's open, scalable, and avoids vendor lock-in.
        * **CON (The "Lossy Network"):** More complex. You must manage a "lossy" (unreliable) wireless network.
        * **RISK:** High **Implementation Complexity**. It will be harder and slower to get working.
        """)
        if st.button("Choose 6LoWPAN", type="primary", use_container_width=True):
            st.session_state.greenfield_choice = "6LoWPAN"
            navigate_to("Simulation")

def show_simulation_page():
    """Displays the 5-year simulation result based on the player's choice."""
    st.title("Running the 5-Year Simulation...")
    
    choice = st.session_state.greenfield_choice
    if not choice:
        st.error("Error: No choice made. Please go back.")
        st.button("Go Back", on_click=navigate_to, args=("Greenfield",))
        return

    st.header(f"You chose: **{choice}**")
    st.write("Simulating the business impact of your architectural decision...")
    
    placeholder = st.empty()
    
    with placeholder.container():
        with st.spinner("Year 1: Deploying first 100 customer sites..."):
            time.sleep(2)
        
        with st.spinner("Year 2: Scaling to 1,000 sites. A competitor releases a new sensor..."):
            time.sleep(2)
        
        with st.spinner("Year 3: Economic downturn. Your gateway vendor just tripled their licensing fees..."):
            time.sleep(2)
        
        with st.spinner("Year 4: Scaling to 10,000 sites. Customers are demanding new features..."):
            time.sleep(2)
        
        with st.spinner("Year 5: Calculating final profitability..."):
            time.sleep(2)

    placeholder.empty()

    if choice == "ZigBee":
        st.error("### Simulation Complete: **Functional, but Unprofitable.**", icon="📉")
        st.markdown("""
        * **Year 2:** Your service launched quickly! You hit initial targets.
        * **Year 3:** Your gateway vendor **tripled their licensing fees**. Your service cost just skyrocketed.
        * **Year 4:** A new, cheaper sensor is on the market, but you can't use it. Your proprietary gateway doesn't support it. You are locked-in.
        * **Year 5:** Your service is too expensive and inflexible. Competitors who chose an open standard are stealing your customers.
        
        **Core Concept Learned (Chapter 5):** The "Walled Garden" (non-IP) approach leads to **vendor lock-in** and creates data silos, which kill long-term scalability and profitability.
        """)
    
    elif choice == "6LoWPAN":
        st.success("### Simulation Complete: **Scalable and Profitable!**", icon="📈")
        st.markdown("""
        * **Year 2:** Deployment was slow. Your team struggled with the "lossy" network complexity and dropped packets.
        * **Year 3:** Your team has mastered the network. You got a promotion!
        * **Year 4:** A new, cheaper sensor is on the market. Because it's an **open IP network**, your team integrates it in two weeks.
        * **Year 5:** Your service is flexible, low-cost, and infinitely scalable. You are the market leader.
        
        **Core Concept Learned (Chapter 5):** "IP-to-the-edge" (like 6LoWPAN/IPv6) is complex initially but creates an **open, future-proof, and scalable foundation** for long-term success.
        """)

    st.button("Play Again", on_click=navigate_to, args=("Home",))

# --- Main Application Router ---

def main():
    """Main function to control page navigation."""
    
    st.set_page_config(page_title="IIoT Integrator", layout="wide")
    
    # Initialize session state if it doesn't exist
    initialize_session_state()
    
    # Page routing logic
    if st.session_state.page == "Home":
        show_home_page()
    elif st.session_state.page == "Brownfield":
        show_brownfield_page()
    elif st.session_state.page == "Greenfield":
        show_greenfield_page()
    elif st.session_state.page == "Simulation":
        show_simulation_page()

if __name__ == "__main__":
    main()
