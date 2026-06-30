import time
import random
from datetime import datetime

# In-memory storage for task statuses (for prototype purposes)
# In production, use Redis/Celery or a Database
tasks_db = {}

def allowed_file(filename, allowed_extensions):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_extensions

def generate_mock_mask_svg(phase, title, color, border_color):
    """Generates a simulated SVG of an ultrasound frame with a segmentation mask."""
    # Simulates the contraction difference between ED (larger) and ES (smaller)
    scale = "scale(1)" if phase == "ED" else "scale(0.75) translate(30px, 30px)"
    
    return f"""
    <svg viewBox="0 0 400 300" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; background-color: #1a1a1a; border-radius: 8px; box-shadow: inset 0 0 20px #000;">
        <path d="M 200,10 L 20,290 A 200,200 0 0,0 380,290 Z" fill="#2a2a2a" stroke="#333" stroke-width="1"/>
        
        <circle cx="200" cy="150" r="100" fill="#3a3a3a" filter="blur(6px)"/>
        <circle cx="180" cy="140" r="60" fill="#222" filter="blur(4px)"/>
        
        <g transform="{scale}">
            <path d="M 160,80 C 120,150 140,230 200,240 C 260,230 280,150 240,80 C 215,55 185,55 160,80 Z" 
                  fill="{color}" stroke="{border_color}" stroke-width="3" stroke-dasharray="4" filter="blur(1px)"/>
        </g>
        
        <text x="15" y="30" fill="white" font-family="sans-serif" font-size="16" font-weight="bold">{title}</text>
        <text x="15" y="55" fill="#aaa" font-family="sans-serif" font-size="12">AI Segmented Boundary</text>
    </svg>
    """

def process_echocardiogram(task_id, filepath, filename):
    """
    Simulates the Multi-Task CNN pipeline defined in the documentation.
    Includes 45-60 second delay with continuous logging.
    """
    start_time = time.time()
    
    tasks_db[task_id] = {
        "status": "processing",
        "logs": ["[AGENT PROCESSING LOG] System initialized. Upload received."],
        "results": None
    }
    
    def add_log(msg):
        timestamp = datetime.now().strftime("%H:%M:%S")
        tasks_db[task_id]["logs"].append(f"[{timestamp}] {msg}")

    # Determine delay type (Docs require 45-60s for images/videos, 25-30s for data/csv)
    is_video = filename.lower().endswith(('.avi', '.mp4'))
    total_delay = random.randint(45, 60) if is_video else random.randint(25, 30)
    
    # 1. Ingestion & Preprocessing
    time.sleep(5)
    add_log(f"Ingesting file: {filename}. Formatting to standard tensor schema.")
    
    # 2. Frame Extraction / Normalization
    time.sleep(10)
    add_log("Extracting frames and applying Grayscale conversion. Resizing to 112x112.")
    
    # 3. Model Inference: Shared Encoder (ResNet backbone simulation)
    time.sleep(10)
    add_log("Passing normalized tensors through Shared Encoder (ResNet backbone).")
    
    # 4. Task 1: Segmentation & ED/ES Identification
    time.sleep(10)
    add_log("Isolating Left Ventricular cavity. Identifying End-Diastole (ED) and End-Systole (ES) frames.")
    
    # 5. Task 2 & 3: Multi-task heads (EF, View, Abnormality)
    remaining_time = total_delay - 35
    if remaining_time > 0:
        time.sleep(remaining_time)
        
    add_log("Generating segmentation overlays and running task-specific heads.")
    
    # Calculate simulated results based on documentation metrics
    end_time = time.time()
    processing_time = round(end_time - start_time, 2)
    
    ef_value = round(random.uniform(35.0, 70.0), 2) # Simulate clinical range
    abnormality = "Normal" if ef_value >= 50.0 else "Abnormal (Reduced EF)"
    views = ["Apical 4-Chamber (A4C)", "Apical 2-Chamber (A2C)", "Parasternal Long Axis (PLAX)", "Parasternal Short Axis (PSAX)"]
    
    tasks_db[task_id]["status"] = "completed"
    tasks_db[task_id]["results"] = {
        "filename": filename,
        "ejection_fraction": f"{ef_value}%",
        "abnormality_status": abnormality,
        "view_classification": random.choice(views),
        "processing_time": f"{processing_time} seconds",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S IST"),
        "ed_mask_visual": generate_mock_mask_svg("ED", "End-Diastole (ED) Frame", "rgba(231, 76, 60, 0.3)", "#e74c3c"),
        "es_mask_visual": generate_mock_mask_svg("ES", "End-Systole (ES) Frame", "rgba(52, 152, 219, 0.3)", "#3498db")
    }