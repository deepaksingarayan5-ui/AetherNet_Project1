import streamlit as st
import time
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px

# ==========================================
# 0. SECURITY GATEWAY (GITHUB DEPLOYMENT)
# ==========================================
def check_login():
    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = False

    if not st.session_state["authenticated"]:
        st.markdown("<h1 style='text-align: center;'>🛰️ AETHER-NET LOGIN</h1>", unsafe_allow_html=True)
        
        # Centered Login Box
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.info("Authorized Access Only - Deep Space Network Node")
            username = st.text_input("User ID", placeholder="Enter Username")
            password = st.text_input("Security Key", type="password", placeholder="Enter Password")
            
            if st.button("Initialize System Link"):
                if username == "Nerd" and password == "Arise":
                    st.session_state["authenticated"] = True
                    st.success("Access Granted. Booting Kernel...")
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error("Invalid Credentials")
        return False
    return True

# Trigger Security Check
if not check_login():
    st.stop()

# ==========================================
# 1. CORE PROJECT MODULES (PHYSICS & BRAIN)
# ==========================================

class AetherBrain:
    def __init__(self):
        self.stations = ["Goldstone (US)", "Madrid (Spain)", "Canberra (Australia)"]

    def check_handover_requirement(self, health, current_station):
        if health == "CRITICAL":
            next_station = [s for s in self.stations if s != current_station][0]
            return True, next_station
        return False, current_station

    def predict_correction(self, jitter, weather):
        multiplier = 1.8 if weather == "Stormy" else 1.0
        return -jitter * 0.75 * multiplier

def simulate_photon_stream(distance_au, laser_power_mw, weather="Clear"):
    base_signal = 5.0 / (distance_au ** 2) 
    turbulence_map = {"Clear": 0.05, "Cloudy": 0.2, "Stormy": 0.5}
    noise_level = turbulence_map.get(weather, 0.05)
    
    channels = {}
    for i in range(1, 65):
        scintillation = np.random.normal(0, noise_level)
        val = max(0.05, min(0.95, base_signal + scintillation))
        channels[f"CH{i}"] = val
    return channels

def get_system_health(channels):
    avg_signal = sum(channels.values()) / 64
    if avg_signal > 0.5: return "OPTIMAL"
    if avg_signal > 0.2: return "STABLE"
    return "CRITICAL"

def encode_packet(channel_data):
    best_channel = max(channel_data, key=channel_data.get)
    peak_value = channel_data[best_channel]
    return {
        "header": "AETHER_PRO_V2",
        "primary_ch": best_channel,
        "throughput_mhz": round(peak_value * 125, 2),
        "status": "ACTIVE" if peak_value > 0.15 else "DROPPED"
    }

# ==========================================
# 2. VISUALIZATION ENGINE (CHARTS)
# ==========================================

def get_3d_vector_chart(jitter):
    safe_jitter = max(0.001, abs(jitter))
    x_val = np.random.normal(0, safe_jitter)
    y_val = np.random.normal(0, safe_jitter)
    
    fig = go.Figure(data=[go.Scatter3d(
        x=[0, x_val], y=[0, y_val], z=[0, 5],
        mode='lines+markers',
        line=dict(color='cyan', width=8),
        marker=dict(size=5, color='red')
    )])
    fig.update_layout(scene=dict(
        xaxis=dict(range=[-1, 1], title="X-Offset"),
        yaxis=dict(range=[-1, 1], title="Y-Offset"),
        zaxis=dict(range=[0, 5], title="Distance")),
        margin=dict(l=0, r=0, b=0, t=0), height=400, template="plotly_dark")
    return fig

def get_channel_chart(data):
    df = pd.DataFrame(list(data.items()), columns=['Channel', 'Signal'])
    fig = px.bar(df, x='Channel', y='Signal', color='Signal', color_continuous_scale='Viridis')
    fig.update_layout(template="plotly_dark", margin=dict(l=0, r=0, b=0, t=0), height=400)
    return fig

# ==========================================
# 3. DASHBOARD UI (MAIN EXECUTION)
# ==========================================

st.set_page_config(page_title="Aether-Net Dashboard", layout="wide", page_icon="🛰️")

if 'brain' not in st.session_state:
    st.session_state.brain = AetherBrain()

# Sidebar Control Panel
st.sidebar.title("📡 Mission Control")
station = st.sidebar.selectbox("Active Ground Station", st.session_state.brain.stations)
weather = st.sidebar.radio("Atmospheric Condition", ["Clear", "Cloudy", "Stormy"])
dist = st.sidebar.slider("Distance (AU)", 0.1, 5.0, 1.2)
jitter = st.sidebar.slider("Pointing Jitter (µrad)", 0.0, 1.5, 0.3)

# Core Logical Flow
data = simulate_photon_stream(dist, 250, weather)
health = get_system_health(data)
packet = encode_packet(data)
handover_needed, target_station = st.session_state.brain.check_handover_requirement(health, station)
ai_correction = st.session_state.brain.predict_correction(jitter, weather)

# Main UI Display
st.title("Aether-Net: AI-Adaptive Optical Protocol")
st.caption(f"Authenticated Session: Nerd | Intel i3 13th Gen Architecture | Node: {station}")

if handover_needed:
    st.error(f"🚨 SIGNAL CRITICAL: AI Initiating Handover to {target_station}")

# Performance Metrics Row
m1, m2, m3, m4 = st.columns(4)
m1.metric("System Health", health)
m2.metric("Primary Channel", packet["primary_ch"])
m3.metric("Throughput", f"{packet['throughput_mhz']} MHz")
m4.metric("AI Correction", f"{ai_correction:.3f} µrad")

st.markdown("---")
cl, cr = st.columns([1, 1])

with cl:
    st.subheader("🛰️ 3D Beam Path Analysis")
    st.plotly_chart(get_3d_vector_chart(jitter + ai_correction), use_container_width=True)

with cr:
    st.subheader("📟 64-Channel Telemetry")
    st.plotly_chart(get_channel_chart(data), use_container_width=True)

st.info("Hardware Status: Telemetry streaming optimized for 512GB SSD throughput.")
