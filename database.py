import sqlite3

# Connect to database
conn = sqlite3.connect("chronos.db")
cursor = conn.cursor()

# -----------------------------
# SENSOR DATA TABLE
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS sensor_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    machine_id TEXT,
    temperature REAL,
    pressure REAL,
    humidity REAL,
    motor_speed REAL,
    compression_force REAL,
    flow_rate REAL,
    energy_consumption REAL,
    vibration REAL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

# -----------------------------
# PRODUCTION BATCH TABLE
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS production_batches (
    batch_id INTEGER PRIMARY KEY AUTOINCREMENT,
    granulation_time REAL,
    binder_amount REAL,
    drying_temp REAL,
    drying_time REAL,
    compression_force REAL,
    machine_speed REAL,
    moisture_content REAL,
    tablet_weight REAL,
    hardness REAL,
    dissolution_rate REAL
)
""")

# -----------------------------
# OPERATOR PERFORMANCE TABLE
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS operator_performance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    operator_id TEXT,
    batch_id INTEGER,
    product_quality REAL,
    energy_consumption REAL,
    runtime REAL,
    error_count INTEGER
)
""")

# -----------------------------
# DIGITAL TWIN SIMULATION LOGS
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS simulation_logs (
    sim_id INTEGER PRIMARY KEY AUTOINCREMENT,
    temperature REAL,
    pressure REAL,
    humidity REAL,
    motor_speed REAL,
    compression_force REAL,
    flow_rate REAL,
    predicted_energy REAL,
    predicted_vibration REAL,
    predicted_quality REAL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

# -----------------------------
# MACHINE HEALTH TABLE
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS machine_health (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    machine_id TEXT,
    vibration REAL,
    temperature REAL,
    failure_risk REAL,
    maintenance_needed TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print("Database and tables created successfully.")