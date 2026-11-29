import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)

def create_report():
    doc = Document()

    # Page setup - 1 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # Styles
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Calibri'
    normal_style.font.size = Pt(11)
    normal_style.font.color.rgb = RGBColor(0x26, 0x26, 0x26)

    NAVY = RGBColor(0x1B, 0x36, 0x5D)
    GRAY = RGBColor(0x55, 0x55, 0x55)
    DARK_BLUE = RGBColor(0x0F, 0x4C, 0x81)

    # Title Section
    title_p = doc.add_paragraph()
    title_p.paragraph_format.space_before = Pt(0)
    title_p.paragraph_format.space_after = Pt(2)
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_num = title_p.add_run("ASSIGNMENT NO. 08\n")
    run_num.font.size = Pt(13)
    run_num.font.bold = True
    run_num.font.color.rgb = DARK_BLUE

    run_title = title_p.add_run("Machine Learning Model Monitoring Using Prometheus and Grafana")
    run_title.font.size = Pt(18)
    run_title.font.bold = True
    run_title.font.color.rgb = NAVY

    sub_p = doc.add_paragraph()
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub_p.paragraph_format.space_after = Pt(16)
    sub_run = sub_p.add_run("Course: Machine Learning Operations (MLOps) | Practical Laboratory Report")
    sub_run.font.size = Pt(10.5)
    sub_run.font.italic = True
    sub_run.font.color.rgb = GRAY

    # Student Details Box (Table)
    details_table = doc.add_table(rows=4, cols=2)
    details_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    details_table.autofit = False

    details_data = [
        ("Student Name:", "Samrudhi Deshmukh"),
        ("Roll Number / Class:", "[Your Roll Number]  |  [Your Class & Division]"),
        ("Git Repository & Branch:", "Machine_lEARNING_AND_OPERATION-MLAO-  (Branch: assignment-8)"),
        ("Date of Submission:", "November 2026")
    ]

    for i, (label, val) in enumerate(details_data):
        row = details_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.3)
        set_cell_background(c0, "F0F4F8")
        set_cell_background(c1, "FAFAFA")
        set_cell_margins(c0, top=70, bottom=70, left=120, right=100)
        set_cell_margins(c1, top=70, bottom=70, left=120, right=100)
        
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(label)
        r0.font.bold = True
        r0.font.size = Pt(10)
        r0.font.color.rgb = NAVY

        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(val)
        r1.font.size = Pt(10)

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    def add_heading_1(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(14)
        h.paragraph_format.space_after = Pt(4)
        h.paragraph_format.keep_with_next = True
        r = h.add_run(text)
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.color.rgb = NAVY
        return h

    def add_heading_2(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(10)
        h.paragraph_format.space_after = Pt(2)
        h.paragraph_format.keep_with_next = True
        r = h.add_run(text)
        r.font.size = Pt(11.5)
        r.font.bold = True
        r.font.color.rgb = DARK_BLUE
        return h

    def add_bullet(p, bold_prefix, text):
        r1 = p.add_run(f"•  {bold_prefix}: ")
        r1.font.bold = True
        r1.font.color.rgb = DARK_BLUE
        r2 = p.add_run(text)
        p.paragraph_format.space_after = Pt(3)

    # 1. Aim
    add_heading_1("1. Aim")
    p = doc.add_paragraph(
        "To build a real-time monitoring system for a deployed Scikit-learn Machine Learning model using "
        "FastAPI, Prometheus, and Grafana in Docker, tracking request count, inference latency, error rates, "
        "and service availability."
    )
    p.paragraph_format.space_after = Pt(6)

    # 2. Problem Statement
    add_heading_1("2. Problem Statement")
    p = doc.add_paragraph(
        "When an ML model is put into production, we cannot just assume it is running smoothly. We need to continuously "
        "track whether the API is alive, how fast it returns predictions, if invalid inputs cause errors, and whether "
        "traffic spikes slow it down. In this assignment, we train an Iris classification model, deploy it via a FastAPI REST API, "
        "instrument it with Prometheus metrics, and visualize live performance on an interactive Grafana dashboard."
    )
    p.paragraph_format.space_after = Pt(6)

    # 3. Objectives
    add_heading_1("3. Objectives")
    objs = [
        ("Deploy ML Service", "Train a classifier on the Iris dataset and expose predictions via a FastAPI endpoint (/predict)."),
        ("Instrument Metrics", "Add real-time Prometheus counters and histograms to capture request volume, errors, and latency."),
        ("Automate Scraping", "Set up Prometheus to pull metrics every 5 seconds over an internal Docker bridge network."),
        ("Build Dashboard", "Create a 6-panel Grafana dashboard showing requests, rates, average/P95 latencies, and availability."),
        ("Simulate Traffic", "Send valid predictions and test failure handling (HTTP 422) to verify dashboard responsiveness.")
    ]
    for b_pre, b_text in objs:
        p = doc.add_paragraph()
        add_bullet(p, b_pre, b_text)

    # 4. Tools & Environment
    add_heading_1("4. Tools, Technologies and Environment")
    env_table = doc.add_table(rows=8, cols=3)
    env_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    env_headers = ["Component", "Technology / Tool", "Role in This Project"]
    for j, h in enumerate(env_headers):
        cell = env_table.rows[0].cells[j]
        set_cell_background(cell, "1B365D")
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.font.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)

    env_rows = [
        ("Operating System", "Windows 11 (64-bit)", "Host development environment with VS Code & PowerShell"),
        ("ML Model & Artifact", "Scikit-learn, Joblib", "RandomForestClassifier (accuracy 0.90) saved as iris_model.pkl"),
        ("REST API Service", "FastAPI, Uvicorn, Pydantic", "Provides /predict, /health, and /metrics with input validation"),
        ("Metrics Client", "prometheus-client (Python)", "Instruments atomic counters and request latency histograms"),
        ("Metrics Engine", "Prometheus (Port 9091)", "Scrapes ml_api:8000 every 5 seconds and stores time-series data"),
        ("Visualization", "Grafana (Port 3001)", "Presents 6 live monitoring panels connected to Prometheus"),
        ("Containers", "Docker & Docker Compose", "Runs 3 isolated microservices on dedicated non-conflicting ports")
    ]

    for i, row in enumerate(env_rows):
        r_cells = env_table.rows[i+1].cells
        bg = "F9FBFD" if i % 2 == 0 else "FFFFFF"
        for j, text in enumerate(row):
            set_cell_background(r_cells[j], bg)
            set_cell_margins(r_cells[j], top=60, bottom=60, left=100, right=100)
            p = r_cells[j].paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(text)
            r.font.size = Pt(9.5)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # 5. System Architecture
    add_heading_1("5. System Architecture")
    p = doc.add_paragraph(
        "The project runs 3 containerized services using Docker Compose. Host ports are isolated to avoid "
        "conflicts with existing local projects:"
    )
    p.paragraph_format.space_after = Pt(4)

    arch_box = doc.add_table(rows=1, cols=1)
    arch_box.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = arch_box.rows[0].cells[0]
    c.width = Inches(6.5)
    set_cell_background(c, "F5F8FA")
    set_cell_margins(c, top=100, bottom=100, left=140, right=140)
    p = c.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(
        "1. Client / User sends POST /predict with flower measurements to http://localhost:8001\n"
        "2. FastAPI receives payload, validates fields (> 0), runs model inference, and increments Prometheus counters.\n"
        "3. Prometheus polls http://ml_api:8000/metrics every 5 seconds and records data in its TSDB.\n"
        "4. Grafana at http://localhost:3001 runs PromQL queries every 5s against Prometheus (http://prometheus:9090) and updates the dashboard."
    )
    r.font.size = Pt(9.5)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # 6. Step-by-Step Procedure
    add_heading_1("6. Step-by-Step Procedure & Implementation")
    
    steps = [
        ("Step 1: Train Model & Save Artifact", 
         "We trained a RandomForestClassifier (100 trees, random_state=42) on the Iris dataset. "
         "Stratified split was 80% train (120 samples) and 20% test (30 samples). "
         "The model achieved 90% accuracy and was saved to artifacts/iris_model.pkl.",
         "python app/train_model.py"),

        ("Step 2: Build FastAPI App with Prometheus Instrumentation",
         "In app/main.py, we created /health, /predict, and /metrics. We added 4 Prometheus metrics: "
         "ml_prediction_requests_total (Counter), ml_predictions_total (Counter), "
         "ml_prediction_errors_total (Counter), and ml_prediction_latency_seconds (Histogram). "
         "A custom middleware measures request latency with time.perf_counter().",
         "uvicorn app.main:app --reload"),

        ("Step 3: Multi-Container Setup via Docker Compose",
         "To prevent port conflicts with our running RAGOps containers (which occupy 8000, 9090, 3000), "
         "Assignment 8 is mapped to host ports 8001 (FastAPI), 9091 (Prometheus), and 3001 (Grafana).",
         "docker-compose up -d --build"),

        ("Step 4: Configure Prometheus Scrape Job",
         "In prometheus/prometheus.yml, we set scrape_interval: 5s and target ml_api:8000. "
         "We verified in the Prometheus UI (http://localhost:9091/targets) that the target state is UP.",
         "http://localhost:9091/targets"),

        ("Step 5: Design Grafana Monitoring Dashboard",
         "In Grafana (http://localhost:3001), we added Prometheus as a data source (http://prometheus:9090) "
         "and built 6 panels: Total Requests, Request Rate (req/s), Prediction Error Rate (Gauge), "
         "Iris API Availability (UP/DOWN), Average Latency, and P95 Tail Latency.",
         "http://localhost:3001/d/iris-ml-monitoring/iris-ml-model-monitoring"),

        ("Step 6: Live Traffic Testing & Validation",
         "We tested the service with valid flower feature vectors (producing setosa, virginica, and versicolor) "
         "and an invalid negative value (sepal_length: -5.0) which correctly returned HTTP 422 and incremented the error counter.",
         "Invoke-RestMethod -Uri 'http://localhost:8001/predict' -Method Post -Body $payload")
    ]

    for title, desc, cmd in steps:
        add_heading_2(title)
        p = doc.add_paragraph(desc)
        p.paragraph_format.space_after = Pt(2)
        
        cmd_p = doc.add_paragraph()
        cmd_p.paragraph_format.space_after = Pt(6)
        r_cmd = cmd_p.add_run(f"Command / URL:  {cmd}")
        r_cmd.font.bold = True
        r_cmd.font.size = Pt(9.5)
        r_cmd.font.color.rgb = DARK_BLUE

    # 7. Results and Screenshots
    add_heading_1("7. Results and Screenshots")
    p = doc.add_paragraph(
        "Below are the verified screenshots captured directly from our running environment:"
    )
    p.paragraph_format.space_after = Pt(6)

    def add_screenshot_box(fig_num, caption, img_path=None):
        p_cap = doc.add_paragraph()
        p_cap.paragraph_format.space_before = Pt(8)
        p_cap.paragraph_format.space_after = Pt(3)
        p_cap.paragraph_format.keep_with_next = True
        r = p_cap.add_run(f"Figure {fig_num}: {caption}")
        r.font.bold = True
        r.font.size = Pt(10.5)
        r.font.color.rgb = DARK_BLUE

        if img_path and os.path.exists(img_path):
            try:
                doc.add_picture(img_path, width=Inches(6.2))
                last_p = doc.paragraphs[-1]
                last_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                last_p.paragraph_format.space_after = Pt(8)
                return
            except Exception as e:
                pass

        # Placeholder box if image not available
        box = doc.add_table(rows=1, cols=1)
        box.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = box.rows[0].cells[0]
        cell.width = Inches(6.2)
        set_cell_background(cell, "F7F9FB")
        set_cell_margins(cell, top=140, bottom=140, left=140, right=140)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(f"[ Screenshot Placeholder: {caption} ]\nPaste your screenshot here from your browser / terminal.")
        r.font.italic = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = GRAY
        doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # Adding actual screenshots from screenshots/ folder
    add_screenshot_box("1", "Model Training Terminal Output & Accuracy (0.90)", "screenshots/image.png")
    add_screenshot_box("2", "FastAPI Swagger Documentation (/docs) and /predict Endpoint", "screenshots/image - Copy.png")
    add_screenshot_box("3", "Prometheus Scrape Target Reporting UP (ml_api:8000)", "screenshots/Screenshot 2026-11-04 182002.png")
    add_screenshot_box("4", "Grafana Prometheus Data Source Successfully Connected", "screenshots/Screenshot 2026-11-04 182404.png")
    add_screenshot_box("5", "Docker Containers Running on Non-Conflicting Ports (docker ps)", None)
    add_screenshot_box("6", "FastAPI Prometheus Raw Metrics Endpoint (/metrics)", None)
    add_screenshot_box("7", "Complete 6-Panel Grafana Monitoring Dashboard", None)
    add_screenshot_box("8", "Simulated Traffic & HTTP 422 Error Validation in Terminal", None)

    # 8. Answers to Review Questions
    add_heading_1("8. Answers to Review Questions")

    qas = [
        ("Q1: Why is monitoring necessary for a deployed ML model?",
         "An ML model in production can fail in ways regular software does not. Regular software fails due to code bugs, "
         "while ML models can degrade silently when incoming data changes (data drift) or when user behavior shifts. "
         "Monitoring ensures the service is up, responses are fast, errors are caught immediately, and engineers know "
         "when performance drops before customers complain."),

        ("Q2: What is the difference between Prometheus and Grafana?",
         "Prometheus is a metrics collector and time-series database. It pulls numbers from apps, stores them, and runs alerts. "
         "Grafana is a visual dashboard. It does not store metrics; it connects to Prometheus (or other databases) and turns "
         "the raw numbers into clean, easy-to-read graphs, gauges, and tables."),

        ("Q3: Why is a histogram suitable for measuring request latency?",
         "A simple average hides bad performance. If 99 requests take 5ms and 1 request takes 5 seconds, the average looks okay "
         "even though one user had a terrible experience. A histogram groups response times into buckets (e.g. <10ms, <50ms, <100ms), "
         "which allows us to calculate exact percentiles like P95 or P99 across any time window."),

        ("Q4: What is the difference between average latency and P95 latency?",
         "Average latency is the sum of all response times divided by total requests. P95 (95th percentile) latency is the time "
         "below which 95% of requests completed. P95 tells us what the slowest 5% of users experienced. In production, P95 is "
         "much more important because it exposes system slowdowns and tail latency issues."),

        ("Q5: How does the dashboard help identify application failures?",
         "The dashboard gives instant visual proof of issues. If the API Availability turns red (DOWN), the service crashed. "
         "If the Error Rate gauge jumps from 0% to 20%, clients are sending bad data or the model is throwing exceptions. "
         "If the latency graph spikes upward, the server is under heavy load or running out of memory."),

        ("Q6: What additional data is required to monitor model accuracy in production?",
         "To monitor real accuracy, we need the true real-world labels (ground truth) to compare against our predictions. "
         "For example, in a medical model, we need the confirmed test result later on. We also need data drift tools "
         "(like Evidently AI) to check if incoming feature distributions still match the training dataset."),

        ("Q7: What are the limitations of monitoring only operational metrics?",
         "Operational metrics only tell us if the server is healthy (uptime, latency, errors). They cannot tell us whether "
         "the model's predictions are correct! A model could respond in 5ms with zero HTTP errors, but predict the completely "
         "wrong flower or classification for every single user.")
    ]

    for q, a in qas:
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(8)
        h.paragraph_format.space_after = Pt(2)
        h.paragraph_format.keep_with_next = True
        r = h.add_run(q)
        r.font.bold = True
        r.font.size = Pt(10.5)
        r.font.color.rgb = DARK_BLUE

        p = doc.add_paragraph(a)
        p.paragraph_format.space_after = Pt(4)

    # 9. Observations & Analysis
    add_heading_1("9. Observations & Analysis")
    obs = [
        ("Port Conflict Avoidance", "By using ports 8001, 9091, and 3001, Assignment 8 ran without any conflicts with our existing RAGOps services on 8000, 9090, and 3000."),
        ("Fast Inference Time", "The Random Forest model on 4 continuous features executed in under 10ms on average, showing that lightweight models have virtually zero latency overhead."),
        ("Input Validation via Pydantic", "Negative values like sepal_length: -5.0 were immediately blocked by Pydantic as HTTP 422, cleanly incrementing ml_prediction_errors_total without crashing the server."),
        ("Live TSDB Updates", "Whenever we sent requests via Swagger or PowerShell, Grafana updated within 5 seconds because of our scrape interval setting.")
    ]
    for b_pre, b_text in obs:
        p = doc.add_paragraph()
        add_bullet(p, b_pre, b_text)

    # 10. Conclusion
    add_heading_1("10. Conclusion")
    p = doc.add_paragraph(
        "In this assignment, we successfully built and tested an end-to-end monitoring system for a deployed Machine Learning model. "
        "We learned how to expose custom metrics using the Prometheus Python client, pull them into Prometheus on a 5-second interval, "
        "and visualize live traffic, latency percentiles, and errors on a Grafana dashboard. This practical experience highlights the "
        "vital role of operational observability in MLOps and production ML systems."
    )
    p.paragraph_format.space_after = Pt(8)

    # 11. References
    add_heading_1("11. References")
    refs = [
        "Prometheus Documentation: https://prometheus.io/docs/introduction/overview/",
        "Grafana Official Documentation: https://grafana.com/docs/grafana/latest/",
        "FastAPI Telemetry & Middleware: https://fastapi.tiangolo.com/tutorial/middleware/",
        "Scikit-learn Documentation: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html"
    ]
    for r_text in refs:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(f"•  {r_text}")
        r.font.size = Pt(9.5)
        r.font.color.rgb = GRAY

    output_path = "reports/Assignment_8_Report.docx"
    doc.save(output_path)
    print(f"Report saved successfully as {output_path}")

if __name__ == "__main__":
    create_report()
