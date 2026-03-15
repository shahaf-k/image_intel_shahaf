from extractor import *
import random
from datetime import datetime


def create_timeline(images_data):
    if not images_data: return "No data"

    dated_images = [img for img in images_data if img.get("datetime")]
    dated_images.sort(key=lambda x: x["datetime"])

    if not dated_images: return "No dated images"

    html = '''
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <style>
        :root { --line-color: #334155; }
        body { font-family: system-ui, -apple-system, sans-serif; direction: rtl; background: #f1f5f9; padding: 20px; }

        .timeline { position: relative; max-width: 800px; margin: auto; padding: 20px 0; }

        /* הקו המרכזי */
        .timeline::before {
            content: ''; position: absolute; left: 50%; transform: translateX(-50%);
            width: 2px; height: 100%; background: var(--line-color); opacity: 0.2;
        }

        .entry { position: relative; width: 100%; margin: 20px 0; display: flex; justify-content: space-between; align-items: center; }
        .entry:nth-child(even) { flex-direction: row-reverse; }

        .card {
            width: 42%; padding: 15px; border-radius: 10px; background: white;
            border: 1px solid #e2e8f0; box-shadow: 0 2px 4px rgba(0,0,0,0.05);
            transition: all 0.2s ease-in-out; z-index: 2;
        }


        .card:hover { transform: translateY(-3px); border-color: #3b82f6; box-shadow: 0 10px 15px -3px rgba(0,0,0,0.1); }

        .extra-details { 
            display: none; margin-top: 10px; padding-top: 10px; 
            border-top: 1px dashed #cbd5e0; font-size: 0.85em; color: #64748b; 
        }
        .card:hover .extra-details { display: block; }

        .gap-marker {
            width: 100%; text-align: center; margin: 30px 0; position: relative; z-index: 3;
            color: #ef4444; font-weight: bold; font-size: 0.9em;
        }
        .gap-marker span { background: #fee2e2; padding: 5px 15px; border-radius: 20px; border: 1px solid #fecdd3; }

        /* עיגול על הציר */
        .dot { 
            position: absolute; left: 50%; transform: translateX(-50%); 
            width: 12px; height: 12px; background: white; border: 2px solid var(--line-color); 
            border-radius: 50%; z-index: 3; 
        }

        .brand-icon { font-size: 1.2em; margin-left: 8px; color: #475569; }
    </style>
    <div class="timeline">
    '''

    colors = ["#ffffff", "#f0f9ff", "#f5f3ff", "#f0fdf4", "#fffbeb", "#fdf2f8"]
    brand_icons = {"apple": "fa-brands fa-apple", "samsung": "fa-solid fa-mobile-screen", "canon": "fa-solid fa-camera"}

    current_color = random.choice(colors)
    last_day = str(dated_images[0]["datetime"][0:10])

    for i, img in enumerate(dated_images):
        # חישוב פער זמן
        if i > 0:
            fmt = '%Y:%m:%d %H:%M:%S'
            t1 = datetime.strptime(str(dated_images[i - 1]["datetime"]), fmt)
            t2 = datetime.strptime(str(img["datetime"]), fmt)
            if (t2 - t1).total_seconds() >= 12 * 3600:
                html += f'<div class="gap-marker"><span><i class="fa-solid fa-triangle-exclamation"></i> פער של מעל 12 שעות</span></div>'

        day = str(img["datetime"][0:10])
        if day != last_day:
            current_color = random.choice([c for c in colors if c != current_color])
            last_day = day

        make = img.get("camera_make", "").lower()
        icon_class = "fa-solid fa-image"
        for brand, icon in brand_icons.items():
            if brand in make:
                icon_class = icon
                break

        html += f'''
                <div class="entry">
                    <div class="dot"></div>
                    <div class="card" style="background-color: {current_color};">
                        <div style="font-weight: bold; margin-bottom: 5px;">{img["datetime"]}</div>
                        <div style="display: flex; align-items: center;">
                            <i class="{icon_class} brand-icon"></i>
                            <span style="font-size: 0.9em; color: #334155;">{img["filename"]}</span>
                        </div>

                        <div class="extra-details">
                            <div><i class="fa-solid fa-microchip"></i> מודל: {img.get("camera_model", "Unknown")}</div>
                            <div style="color: #059669; font-weight: 500;">
                            </div>
                        </div>
                    </div>
                </div>
                '''

    html += '</div>'
    return html
