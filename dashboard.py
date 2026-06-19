import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.graph_objects as go
import base64
import sqlite3

conn = sqlite3.connect("chronos.db")
cursor = conn.cursor()


def set_bg(image_file):
    import base64

    with open(image_file, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    st.markdown(
        f"""
        <style>

        [data-testid="stAppViewContainer"] {{
            background: linear-gradient(rgba(0,0,0,0.75), rgba(0,0,0,0.85)),
                        url("data:image/jpg;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

    
    
st.set_page_config(page_title="CHRONOS AI", layout="wide")
set_bg("background.jpg")

# -----------------------------
# LOAD DATA + MODELS
# -----------------------------

process_data = pd.read_excel("process_data.xlsx")
production_data = pd.read_excel("production_data.xlsx")
operator_data = pd.read_csv("operator_data.csv")

energy_model = joblib.load("energy_model.pkl")
health_model = joblib.load("health_model.pkl")
quality_model = joblib.load("quality_model.pkl")


# -----------------------------
# GLOBAL STYLE
# -----------------------------

st.markdown("""
<style>

/* MAIN TEXT SIZE */

html, body, [class*="css"]  {
    font-size:20px !important;
}

/* NAVBAR */

.navbar{
display:flex;
justify-content:space-between;
align-items:center;
padding:25px 60px;
background:#111827;
border-bottom:2px solid #1f2937;
}

.logo{
font-size:36px;
font-weight:800;
color:white;
cursor:pointer;
}

.nav-links{
display:flex;
gap:40px;
font-size:22px;
font-weight:500;
}

.nav-links a{
color:#e5e7eb;
text-decoration:none;
}

.nav-links a:hover{
color:#38bdf8;
}

/* HERO SECTION */

.hero{
text-align:center;
padding:90px 20px;
}

.hero-title{
font-size:80px;
font-weight:900;
background: linear-gradient(90deg,#38bdf8,#6366f1);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
}

.hero-subtitle{
font-size:28px;
color:#cbd5f5;
margin-top:20px;
}

/* METRIC CARDS */

.metric-box{
background:#1f2937;
padding:30px;
border-radius:12px;
text-align:center;
font-size:26px;
}

/* SECTION TITLES */

.section-title{
font-size:40px;
font-weight:700;
margin-top:30px;
}

</style>
""", unsafe_allow_html=True)

st.markdown(
    """
    <style>
    .stApp {
        background-image: url("background.jpg");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# NAVIGATION STATE
# -----------------------------

if "page" not in st.session_state:
    st.session_state.page = "Home"

def navigate(page):
    st.session_state.page = page


# -----------------------------
# NAVBAR
# -----------------------------

st.markdown("""
<div class="navbar">
<div class="logo">CHRONOS</div>
<div class="nav-links">
<a href="?page=Overview">Overview</a>
<a href="?page=DigitalTwin">Digital Twin</a>
<a href="?page=Operator">Operator Insights</a>
<a href="?page=Machine">Machine Health</a>
<a href="?page=Upload">Upload Data</a>
<a href="?page=Sensors">IoT Sensors</a>
</div>
</div>
""", unsafe_allow_html=True)

# Query navigation
query = st.query_params
if "page" in query:
    st.session_state.page = query["page"]

page = st.session_state.page


# -----------------------------
# HOME PAGE
# -----------------------------

if page == "Home":

    st.markdown("""
    <div class="hero">
        <div class="hero-title">CHRONOS</div>
        <div class="hero-subtitle">
        Manufacturing Intelligence Platform
        </div>
        <div class="hero-subtitle">
        AI-powered system for predictive maintenance, digital twin simulation,
        and energy-efficient industrial optimization.
        </div>
    </div>
    """, unsafe_allow_html=True)

    col1,col2,col3 = st.columns(3)

    col1.metric("Active Machines", len(process_data))
    col2.metric("Average Energy Usage", round(process_data["Power_Consumption_kW"].mean(),2))
    col3.metric("Average Product Quality", round(production_data["Dissolution_Rate"].mean(),2))

    st.markdown('<div class="section-title">Platform Capabilities</div>', unsafe_allow_html=True)

    col1,col2,col3 = st.columns(3)

    col1.info("Digital Twin Simulation\n\nTest machine parameters before real production.")
    col2.info("Predictive Maintenance\n\nDetect machine degradation early.")
    col3.info("Operator Insights\n\nAnalyze production efficiency patterns.")

# -----------------------------
# OVERVIEW PAGE
# -----------------------------

elif page == "Overview":

    st.markdown('<div class="section-title">Factory Overview</div>', unsafe_allow_html=True)

    col1,col2,col3 = st.columns(3)

    col1.metric("Total Batches", len(production_data))
    col2.metric("Average Energy", round(process_data["Power_Consumption_kW"].mean(),2))
    col3.metric("Average Vibration", round(process_data["Vibration_mm_s"].mean(),2))

    st.line_chart(process_data["Power_Consumption_kW"])

# -----------------------------
# DIGITAL TWIN
# -----------------------------

elif page == "DigitalTwin":

    st.markdown('<div class="section-title">Digital Twin Simulation</div>', unsafe_allow_html=True)

    col1,col2 = st.columns(2)

    with col1:
        temp = st.slider("Temperature",50,100,70)
        pressure = st.slider("Pressure",1.0,5.0,1.5)
        humidity = st.slider("Humidity",20,80,40)

    with col2:
        speed = st.slider("Motor Speed",500,2000,1200)
        force = st.slider("Compression Force",5,15,8)
        flow = st.slider("Flow Rate",1,10,5)

if st.button("Run Simulation"):

    input_data = pd.DataFrame({
    "Temperature_C":[temp],
    "Pressure_Bar":[pressure],
    "Humidity_Percent":[humidity],
    "Motor_Speed_RPM":[speed],
    "Compression_Force_kN":[force],
    "Flow_Rate_LPM":[flow]
})
    # ML predictions
    energy = energy_model.predict(input_data)[0]
    health = health_model.predict(input_data)[0]
    quality_input = np.array([[
    temp,
    pressure * 10,
    temp,
    pressure * 5,
    force,
    speed,
    humidity,
    500,
    6
]])
    quality = quality_model.predict(quality_input)[0]
    # Save simulation results to database
    cursor.execute("""
    INSERT INTO simulation_logs
    (temperature, pressure, humidity, motor_speed, compression_force, flow_rate,
    predicted_energy, predicted_vibration, predicted_quality)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (temp, pressure, humidity, speed, force, flow, energy, health, quality))

    conn.commit()

    # Derived predictions
    production_time = round(120 - (speed/20) + (force*2),2)
    efficiency = round((quality / energy) * 10,2)

    # Layout
    col1,col2,col3 = st.columns(3)

    col1.success(f"Predicted Energy Consumption: {round(energy,2)} kWh")
    col2.warning(f"Predicted Machine Vibration: {round(health,2)} mm/s")
    col3.info(f"Predicted Product Quality: {round(quality,2)} %")

    st.write("")

    col4,col5 = st.columns(2)

    col4.metric("Estimated Production Time (min)", production_time)
    col5.metric("Efficiency Score", efficiency)

    st.write("")

    # AI Recommendation Logic
    

    st.subheader("AI Process Recommendation")

    recommendations = []

    if quality < 85:
     recommendations.append("Product quality predicted to be low. Reduce motor speed and stabilize temperature.")

    if energy > 60:
     recommendations.append("Energy consumption is high. Consider lowering compression force.")

    if health > 4:
     recommendations.append("Machine vibration risk detected. Maintenance recommended.")

    if quality >= 90 and energy < 55 and health < 4:
     recommendations.append("Production parameters are near optimal. Maintain current configuration.")

# If no rule triggered
    if len(recommendations) == 0:
     recommendations.append("System operating within normal parameters. Minor tuning may improve efficiency.")

    for rec in recommendations:
     st.info(rec)
# ----------------------------
# OPERATOR INSIGHTS
# ----------------------------

elif page == "Operator":

    st.markdown('<div class="section-title">Operator Performance Analysis</div>', unsafe_allow_html=True)

    # Average values per operator
    operator_quality = operator_data.groupby("Operator_ID")["Product_Quality"].mean()
    operator_energy = operator_data.groupby("Operator_ID")["Energy_Consumption_kWh"].mean()

    operators = operator_quality.index

    # Create clustered bar + line chart
    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=operators,
        y=operator_quality,
        name="Product Quality",
        marker_color="#3b82f6"
    ))

    fig.add_trace(go.Scatter(
        x=operators,
        y=operator_energy,
        name="Energy Consumption",
        mode="lines+markers",
        line=dict(color="#ef4444", width=4)
    ))

    fig.update_layout(
        title="Operator Quality vs Energy Consumption",
        xaxis_title="Operator",
        yaxis_title="Value",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Determine best operator
    best_operator = operator_quality.idxmax()

    st.success(f"Best Performing Operator: {best_operator}")

    st.write("")

    # ----------------------------
    # AI RECOMMENDATIONS
    # ----------------------------

    st.subheader("AI Operator Coaching Recommendations")

    avg_quality = operator_data["Product_Quality"].mean()
    avg_energy = operator_data["Energy_Consumption_kWh"].mean()

    operators = operator_data["Operator_ID"].unique()

    for op in operators:

        op_data = operator_data[operator_data["Operator_ID"] == op]

        quality = op_data["Product_Quality"].mean()
        energy = op_data["Energy_Consumption_kWh"].mean()

        if op == best_operator:

            st.info(f"{op}: Operating at optimal performance.")

        else:

            if quality < avg_quality:

                st.warning(
                    f"{op}: Product quality below average. "
                    "Recommendation: Reduce motor speed slightly and stabilize temperature."
                )

            elif energy > avg_energy:

                st.warning(
                    f"{op}: Energy consumption higher than average. "
                    "Recommendation: Reduce pressure or optimize flow rate."
                )

            else:

                st.success(f"{op}: Performance within acceptable range.")


# ----------------------------
# UPLOAD DATA
# ----------------------------

elif page == "Upload":

    st.markdown('<div class="section-title">Upload Historical Data</div>', unsafe_allow_html=True)

    file = st.file_uploader("Upload Dataset", type=["xlsx", "csv"])

    if file:

        data = pd.read_excel(file)

        st.success("Dataset uploaded successfully")

        st.dataframe(data.head())

        # Save uploaded data into database
        data.to_sql("production_batches", conn, if_exists="replace", index=False)

        conn.commit()

        st.success("Data saved to database")

# ----------------------------
# MACHINE HEALTH
# ----------------------------

elif page == "Machine":

    st.markdown('<div class="section-title">Machine Health Monitoring</div>', unsafe_allow_html=True)

    vibration = process_data["Vibration_mm_s"]
    temperature = process_data["Temperature_C"]

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        y=vibration,
        mode="lines",
        name="Machine Vibration",
        line=dict(color="#38bdf8", width=3)
    ))

    fig.add_trace(go.Scatter(
        y=temperature,
        mode="lines",
        name="Machine Temperature",
        line=dict(color="#ef4444", width=3)
    ))

    fig.update_layout(
        title="Machine Health Trend",
        xaxis_title="Production Cycle",
        yaxis_title="Sensor Value",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

    avg_vibration = vibration.mean()

    st.write("")

    if avg_vibration > 4:
        st.error("Machine health degradation risk detected.")
    else:
        st.success("Machine operating within safe vibration levels.")

# ----------------------------
# SENSOR INTEGRATION
# ----------------------------

elif page == "Sensors":

    st.markdown('<div class="section-title">IoT Sensor Integration</div>', unsafe_allow_html=True)
    st.warning(
"""
⚠ **Prototype Notice**

The sensor values displayed below are **simulated reference data**.

In a production deployment, these values would come from **real industrial IoT sensors**
connected through protocols such as **MQTT, OPC-UA, or Modbus**.

This section demonstrates how the CHRONOS platform will integrate
with live factory sensor streams in the future.
"""
)

    st.write("")
    st.write("Future-ready integration with industrial IoT sensors.")

    st.write("")

    col1,col2,col3 = st.columns(3)

    col1.metric("Connected Sensors", 12)
    col2.metric("Active Data Streams", 8)
    col3.metric("Data Refresh Rate", "1 sec")

    st.write("")

    st.subheader("Live Sensor Data (Simulated)")

    # Simulated sensor readings
    temp_sensor = np.random.normal(70,2)
    vibration_sensor = np.random.normal(3,0.4)
    pressure_sensor = np.random.normal(1.5,0.1)

    col1,col2,col3 = st.columns(3)

    col1.metric("Temperature Sensor", f"{round(temp_sensor,2)} °C")
    col2.metric("Vibration Sensor", f"{round(vibration_sensor,2)} mm/s")
    col3.metric("Pressure Sensor", f"{round(pressure_sensor,2)} bar")

    st.write("")

    st.subheader("Sensor Data Architecture")

    st.info(
        """
        Future system architecture:

        • IoT sensors connected via MQTT / OPC-UA  
        • Data streamed to CHRONOS platform  
        • Stored in sensor_data database table  
        • Used for real-time ML predictions  
        • Enables predictive maintenance & anomaly detection
        """
    )