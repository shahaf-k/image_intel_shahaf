from datetime import datetime


def create_report(images_data, map_html, timeline_html, analysis):
    """
    בונה דו"ח HTML מלא על בסיס נתוני המטא-דאטה והניתוח האמיתיים של המערכת.
    """
    now = datetime.now().strftime("%d/%m/%Y %H:%M")

    # עיבוד תובנות - הפיכה לרשימת HTML
    insights_html = "".join([f"<li class='insight-item'>{insight}</li>" for insight in analysis.get("insights", [])])

    # עיבוד מכשירים/מצלמות - הפיכה לתגיות
    cameras_html = "".join([f"<span class='badge'>{cam}</span> " for cam in analysis.get("unique_cameras", [])])

    # HTML template בעיצוב Bento Grid
    html = f"""
    <!DOCTYPE html>
    <html lang="he" dir="rtl">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Image Intel Report</title>
        <style>
            :root {{
                --bg-color: #f3f4f6;
                --card-bg: #ffffff;
                --text-main: #111827;
                --text-muted: #6b7280;
                --accent-primary: #2563eb;
                --accent-secondary: #dbeafe;
                --border-radius: 16px;
            }}

            body {{
                font-family: system-ui, -apple-system, sans-serif;
                background-color: var(--bg-color);
                color: var(--text-main);
                margin: 0;
                padding: 2rem;
            }}

            .dashboard {{
                display: grid;
                grid-template-columns: repeat(12, 1fr);
                gap: 1.5rem;
                max-width: 1400px;
                margin: 0 auto;
            }}

            .bento-card {{
                background: var(--card-bg);
                border-radius: var(--border-radius);
                padding: 1.5rem;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
            }}

            /* מיקומי גריד */
            .header-card {{ grid-column: span 12; display: flex; justify-content: space-between; align-items: center; background: var(--text-main); color: white; }}
            .stats-card {{ grid-column: span 12; }}
            .insights-card {{ grid-column: span 4; }}
            .map-card {{ grid-column: span 8; min-height: 400px; }}
            .timeline-card {{ grid-column: span 12; }}
            .devices-card {{ grid-column: span 12; }}

            /* אלמנטים פנימיים */
            h1 {{ margin: 0; font-size: 1.5rem; font-weight: 600; letter-spacing: 0.5px; }}
            h2 {{ margin-top: 0; font-size: 1.25rem; color: var(--text-main); border-bottom: 2px solid var(--bg-color); padding-bottom: 0.5rem; margin-bottom: 1.25rem; }}

            .stats-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; }}
            .stat-box {{ background: var(--accent-secondary); padding: 1.5rem; border-radius: 12px; text-align: center; border: 1px solid #bfdbfe; }}
            .stat-num {{ font-size: 2.5rem; font-weight: 700; color: var(--accent-primary); line-height: 1; margin-bottom: 0.5rem; }}
            .stat-label {{ color: var(--text-main); font-weight: 500; }}

            ul {{ padding-right: 1.5rem; margin: 0; }}
            .insight-item {{ margin-bottom: 0.75rem; color: var(--text-muted); line-height: 1.5; }}

            .badge {{ background: var(--text-main); color: white; padding: 0.4rem 0.8rem; border-radius: 9999px; font-size: 0.875rem; display: inline-block; margin: 0.25rem; font-weight: 500; }}

            .placeholder-box {{ background: var(--bg-color); border: 2px dashed #d1d5db; border-radius: 8px; height: 100%; min-height: 200px; display: flex; align-items: center; justify-content: center; color: var(--text-muted); }}
        </style>
    </head>
    <body>
        <div class="dashboard">
            <div class="bento-card header-card">
                <div>
                    <h1>Image Intel Report</h1>
                    <div style="font-size: 0.875rem; color: #9ca3af; margin-top: 0.25rem;">דו"ח חקירת תמונות ומטא-דאטה</div>
                </div>
                <div style="text-align: left;">
                    <div style="font-size: 0.875rem; color: #9ca3af;">הופק בתאריך</div>
                    <div style="direction: ltr;">{now}</div>
                </div>
            </div>

            <div class="bento-card stats-card">
                <div class="stats-grid">
                    <div class="stat-box">
                        <div class="stat-num">{analysis.get('total_images', 0)}</div>
                        <div class="stat-label">סה"כ תמונות</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-num">{analysis.get('images_with_gps', 0)}</div>
                        <div class="stat-label">בעלות נתוני GPS</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-num">{len(analysis.get('unique_cameras', []))}</div>
                        <div class="stat-label">מכשירים מזוהים</div>
                    </div>
                </div>
            </div>

            <div class="bento-card insights-card">
                <h2>תובנות מרכזיות</h2>
                <ul>
                    {insights_html}
                </ul>
            </div>

            <div class="bento-card map-card">
                <h2>מפה</h2>
                {map_html if map_html else '<div class="placeholder-box">ממתין לנתוני מפה...</div>'}
            </div>

            <div class="bento-card timeline-card">
                <h2>ציר זמן</h2>
                {timeline_html if timeline_html else '<div class="placeholder-box">ממתין לנתוני ציר זמן...</div>'}
            </div>

            <div class="bento-card devices-card">
                <h2>מכשירים שאותרו</h2>
                <div>
                    {cameras_html}
                </div>
            </div>
        </div>

        <div style="text-align:center; color:#9ca3af; margin-top:2rem; font-size: 0.875rem;">
            Image Intel | 2026
        </div>
    </body>
    </html>
    """
    return html