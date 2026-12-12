
import streamlit as st
import folium
from streamlit_folium import st_folium
import base64
from pathlib import Path
# Φάκελος φωτογραφιών
PHOTOS_DIR = Path(__file__).parent / "Photos"

def photo_popup(title, filename):
    photo_path = PHOTOS_DIR / filename

    if photo_path.exists():
        image_data = base64.b64encode(
            photo_path.read_bytes()
        ).decode("utf-8")

        extension = photo_path.suffix.lower()
        mime_type = "image/png" if extension == ".png" else "image/jpeg"

        html = f"""
        <div style="width:300px; text-align:center;">
            <h3>{title}</h3>
            <img src="data:{mime_type};base64,{image_data}"
                 style="width:100%; border-radius:8px;">
        </div>
        """
    else:
        html = f"<h3>{title}</h3><p>Δεν βρέθηκε η φωτογραφία.</p>"

    return folium.Popup(html, max_width=350)

st.set_page_config(
    page_title="Ψηφιακή Κυδωνιά",
    page_icon="🏔️",
    layout="wide"
)

LAT = 38.71008856585887
LON = 21.962173778819984

st.title("🏔️ Ψηφιακός Χάρτης Κυδωνιάς")
st.subheader("Κυδωνιά (παλιά Ζηλίστα) Ναυπακτίας")

st.write(
    "Εξερευνήστε τη γεωγραφία, την ιστορία "
    "και την πολιτιστική κληρονομιά του χωριού."
)

# Δημιουργία χάρτη
m = folium.Map(
    location=[LAT, LON],
    zoom_start=15,
    tiles=None
)

# Ομάδες σημείων του χάρτη

churches = folium.FeatureGroup(name="⛪ Εκκλησίες")
central_places = folium.FeatureGroup(name="🌳 Πλατεία και κέντρο")
village_places = folium.FeatureGroup(name="🏘️ Σημεία χωριού")
fountains = folium.FeatureGroup(name="💧 Παραδοσιακές βρύσες")

churches.add_to(m)
central_places.add_to(m)
village_places.add_to(m)
fountains.add_to(m)

# Δορυφορικός χάρτης
folium.TileLayer(
    tiles=(
        "https://server.arcgisonline.com/ArcGIS/rest/services/"
        "World_Imagery/MapServer/tile/{z}/{y}/{x}"
    ),
    attr="Esri",
    name="Δορυφορικός χάρτης",
    overlay=False,
    control=True
).add_to(m)

# Χάρτης δρόμων
folium.TileLayer(
    "OpenStreetMap",
    name="Χάρτης δρόμων",
    overlay=False,
    control=True
).add_to(m)

# Κεντρικό σημείο
folium.Marker(
    [LAT, LON],
    popup="<b>Κυδωνιά - Παλιά Ζηλίστα</b>",
    tooltip="Κέντρο Κυδωνιάς",
    icon=folium.Icon(
        color="blue",
        icon="map-marker",
        prefix="fa"
    )
).add_to(m)

# Κεντρική Πλατεία Κυδωνιάς
folium.Marker(
    [38.71008856585887, 21.962173778819984],
    popup=photo_popup("Κεντρική Πλατεία Κυδωνιάς", "Plateia.jpg"),
    tooltip="Κεντρική Πλατεία",
    icon=folium.Icon(
        color="green",
        icon="tree",
        prefix="fa"
    )
).add_to(central_places)

# Ιερός Ναός Αγίου Νικολάου
folium.Marker(
    [38.71089598842717, 21.96385345672474],
    popup=photo_popup("Ιερός Ναός Αγίου Νικολάου", "AiNikolas.jpg"),
    tooltip="Ιερός Ναός Αγίου Νικολάου",
    icon=folium.Icon(
       color="red",
       icon="bell",
       prefix="fa"
    )
).add_to(churches)

# Ιερός Ναός Αγίου Ιωάννη
folium.Marker(
    [38.71005117556373, 21.961084604011447],
    popup=photo_popup("Ιερός Ναός Αγίου Ιωάννη", "AiGiannis.jpg"), 
    tooltip="Ιερός Ναός Αγίου Ιωάννη",
    icon=folium.Icon(
       color="red",
       icon="bell",
       prefix="fa"
    )
).add_to(churches)

folium.Marker(
    [38.70877879520799, 21.95726544374739],
    popup="<b>Ιερός Ναός Αγίας Παρασκευής</b>",
    tooltip="Ιερός Ναός Αγίας Παρασκευής",
    icon=folium.Icon(
       color="red",
       icon="bell",
       prefix="fa"
    )
).add_to(churches)

# Νεκροταφείο Κυδωνιάς
folium.Marker(
    [38.71134700845561, 21.95947233469059],
    popup="<b>Νεκροταφείο Κυδωνιάς</b>",
    tooltip="Νεκροταφείο",
    icon=folium.Icon(color="gray", icon="landmark", prefix="fa")
).add_to(village_places)

# Καφενείο Κυδωνιάς
folium.Marker(
    [38.7101569618524, 21.96195962159543],
    popup="<b>Καφενείο Κυδωνιάς</b>",
    tooltip="Καφενείο",
    icon=folium.Icon(color="orange", icon="coffee", prefix="fa")
).add_to(village_places)

# Γήπεδα Κυδωνιάς
folium.Marker(
    [38.710698793639885, 21.959225775641947],
    popup="<b>Γήπεδα Κυδωνιάς</b>",
    tooltip="Γήπεδα",
    icon=folium.Icon(color="blue", icon="futbol", prefix="fa")
).add_to(village_places)

# Παιδική χαρά Κυδωνιάς
folium.Marker(
    [38.7110599003302, 21.964134197575024],
    popup="<b>Παιδική χαρά Κυδωνιάς</b>",
    tooltip="Παιδική χαρά",
    icon=folium.Icon(color="pink", icon="child", prefix="fa")
).add_to(village_places)

# Ξενώνας Κυδωνιάς
folium.Marker(
    [38.71122269373578, 21.96394074355224],
    popup="<b>Ξενώνας Κυδωνιάς</b>",
    tooltip="Ξενώνας",
    icon=folium.Icon(color="purple", icon="bed", prefix="fa")
).add_to(village_places)

# Βρύση Ταχήρ Παπούλ
folium.Marker(
    [38.7100682090273, 21.962048941953142],
    popup=photo_popup("Βρύση Ταχήρ Παπούλ", "Taxir_Papoul.jpg"),
    tooltip="Βρύση Ταχήρ Παπούλ",
    icon=folium.Icon(color="cadetblue", icon="tint", prefix="fa")
).add_to(fountains)

# Βρύση Ασημάνι
folium.Marker(
    [38.709714856909876, 21.960511530523917],
    popup="<b>Βρύση Ασημάνι</b>",
    tooltip="Βρύση Ασημάνι",
    icon=folium.Icon(color="cadetblue", icon="tint", prefix="fa")
).add_to(fountains)

# Επιλογή χαρτογραφικού υποβάθρου
folium.LayerControl(
    position="topright",
    collapsed=False
).add_to(m)

# Εμφάνιση χάρτη

st.markdown("## 🗺️ Υπόμνημα Χάρτη Κυδωνιάς")

st.markdown("""
| Εικονίδιο | Κατηγορία |
|:---:|---|
| 🔔 | Εκκλησίες |
| 🌳 | Κεντρική πλατεία |
| 📍 | Κεντρικό σημείο χωριού |
| 🏛️ | Νεκροταφείο |
| ☕ | Καφενείο |
| ⚽ | Γήπεδα |
| 🧒 | Παιδική χαρά |
| 🛏️ | Ξενώνας |
| 💧 | Παραδοσιακές βρύσες |
""")

st_folium(
    m,
    width=None,
    height=650,
    use_container_width=True
)

st.caption("Ψηφιακό αρχείο Κυδωνιάς - Έκδοση 1.0")
