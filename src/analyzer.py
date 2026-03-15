import math
from datetime import datetime
from extractor import *


def calculate_distance(lat1, lon1, lat2, lon2):
    """חישוב מרחק במטרים בין שתי נקודות גיאוגרפיות (נוסחת Haversine)"""
    if None in [lat1, lon1, lat2, lon2]:
        return float('inf')
    R = 6371000  # רדיוס כדור הארץ במטרים
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def analyze(images_data):
    # טיפול ב-Edge Case: רשימה ריקה
    if not images_data:
        return {
            "total_images": 0, "images_with_gps": 0, "images_with_datetime": 0,
            "unique_cameras": [], "date_range": {"start": None, "end": None}, "insights": []
        }

    # הכנת נתונים בסיסיים וסטטיסטיקה
    total_images = len(images_data)
    images_with_gps = [img for img in images_data if img.get("latitude") is not None and img.get("longitude") is not None]
    images_with_date = [img for img in images_data if img.get("datetime")]

    # מיון לפי זמן לניתוח דפוסים רציפים
    sorted_images = sorted(images_with_date, key=lambda x: x["datetime"])

    unique_cameras = list(set(img.get("camera_model") for img in images_data if img.get("camera_model")))

    date_range = {"start": None, "end": None}
    if sorted_images:
        date_range = {
            "start": sorted_images[0]["datetime"].split(' ')[0].replace(':', '-'),
            "end": sorted_images[-1]["datetime"].split(' ')[0].replace(':', '-')
        }

    insights = []
    time_fmt = '%Y:%m:%d %H:%M:%S'

    # 1. זיהוי החלפת מכשירים
    for i in range(1, len(sorted_images)):
        prev_cam = sorted_images[i - 1].get("camera_model")
        curr_cam = sorted_images[i].get("camera_model")
        if prev_cam and curr_cam and prev_cam != curr_cam:
            insights.append(f"ב-{sorted_images[i]['datetime']} הסוכן עבר ממכשיר {prev_cam} ל-{curr_cam}")

    if len(unique_cameras) > 1:
        insights.append(f"נמצאו {len(unique_cameras)} מכשירים שונים - ייתכן שהסוכן החליף מכשירים")

    # 2. פערי זמן (12 שעות+)
    for i in range(1, len(sorted_images)):
        try:
            t1 = datetime.strptime(sorted_images[i - 1]["datetime"], time_fmt)
            t2 = datetime.strptime(sorted_images[i]["datetime"], time_fmt)
            diff_hours = (t2 - t1).total_seconds() / 3600
            if diff_hours >= 12:
                insights.append(
                    f"פער זמן גדול של {int(diff_hours)} שעות בין {sorted_images[i - 1]['filename']} ל-{sorted_images[i]['filename']}")
        except:
            continue

    # 3. ריכוז גיאוגרפי וחזרה למיקום (מרחק < 1 ק"מ)
    for i in range(len(images_with_gps)):
        for j in range(i + 1, len(images_with_gps)):
            dist = calculate_distance(images_with_gps[i]['latitude'], images_with_gps[i]['longitude'],
                                      images_with_gps[j]['latitude'], images_with_gps[j]['longitude'])

            if dist < 100:  # חזרה לאותה נקודה (עד 100 מטר)
                insights.append(
                    f"חזרה למיקום: הסוכן ביקר שוב במיקום של {images_with_gps[i]['filename']} בעת צילום {images_with_gps[j]['filename']}")
                break
            elif dist < 1000:  # ריכוז גיאוגרפי (עד 1 ק"מ)
                insights.append(
                    f"ריכוז גיאוגרפי: {images_with_gps[i]['filename']} ו-{images_with_gps[j]['filename']} צולמו באותו אזור")
                break

    # החזרת המילון בפורמט המדויק
    return {
        "total_images": total_images,
        "images_with_gps": len(images_with_gps),
        "images_with_datetime": len(images_with_date),
        "unique_cameras": unique_cameras,
        "date_range": date_range,
        "insights": insights
    }

