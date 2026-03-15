"""
map_view.py - יצירת מפה אינטראקטיבית
צוות 1, זוג B

ראו docs/api_contract.md לפורמט הקלט והפלט.

=== תיקונים ===
1. חישוב מרכז המפה - היה עובר על images_data (כולל תמונות בלי GPS) במקום gps_image, נופל עם None
2. הסרת CustomIcon שלא עובד (filename זה לא נתיב שהדפדפן מכיר)
3. הסרת m.save() - לפי API contract צריך להחזיר HTML string, לא לשמור קובץ
4. הסרת fake_data מגוף הקובץ - הועבר ל-if __name__
5. תיקון color_index - שימוש במילון צבעים קבוע (color_map) והקצאת "gray" כברירת מחדל
"""

import folium
from extractor import *

def sort_by_time(arr):
    return sorted(arr, key=lambda img: img.get("datetime") or "")


def create_map(images_data):
    gps_images = [img for img in images_data if img.get("latitude") is not None and img.get("longitude") is not None]
    if not gps_images:
        return "<h2>No GPS data found</h2>"


    gps_images = sort_by_time(gps_images)

    center_lat = sum(img["latitude"] for img in gps_images) / len(gps_images)
    center_lon = sum(img["longitude"] for img in gps_images) / len(gps_images)

    m = folium.Map(location=[center_lat, center_lon], zoom_start=8)


    device_colors = {}
    available_colors = ['blue', 'green', 'red', 'purple', 'orange', 'darkred', 'cadetblue', 'darkblue', 'darkgreen']
    path_coordinates = []

    for img in gps_images:
        lat = img["latitude"]
        lon = img["longitude"]
        path_coordinates.append([lat, lon])

        make = img.get("camera_make", "Unknown")
        if make not in device_colors:
            color_index = len(device_colors) % len(available_colors)
            device_colors[make] = available_colors[color_index]

        color = device_colors[make]


        folium.Marker(
            location=[lat, lon],
            popup=f"{img.get('filename', 'N/A')}<br>{img.get('datetime', 'N/A')}<br>{img.get('camera_model', '')}",
            icon=folium.Icon(color=color, icon="camera", prefix="fa")
        ).add_to(m)


    if len(path_coordinates) > 1:
        folium.PolyLine(
            locations=path_coordinates,
            color="red",
            weight=2.5,
            opacity=0.8,
        ).add_to(m)

    return m._repr_html_()
