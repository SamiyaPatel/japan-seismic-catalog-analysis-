import requests
import pandas as pd
import matplotlib.pyplot as plt

url = "https://usgs.gov"
params = {
    "format": "geojson",
    "starttime": "2025-01-01",
    "endtime": "2026-12-01",
    "minmagnitude": 4.0,
    "minlatitude": 24.0,
    "maxlatitude": 46.0,
    "minlongitude": 122.0,
    "maxlongitude": 150.0,
}

print("Fetching seismic catalog data from USGS...")
response = requests.get(url, params=params, timeout=30)
response.raise_for_status()
data = response.json()

records = []
for feature in data["features"]:
    props = feature["properties"]
    coords = feature["geometry"]["coordinates"]
    records.append({
        "time": pd.to_datetime(props["time"], unit="ms"),
        "place": props["place"],
        "magnitude": props["mag"],
        "longitude": coords[0],
        "latitude": coords[1],
        "depth_km": coords[2],
    })

df = pd.DataFrame(records).dropna()

def classify_depth(depth):
    if depth < 70:
        return "Shallow (<70 km)"
    elif depth < 300:
        return "Intermediate (70-300 km)"
    return "Deep (>300 km)"

df["depth_class"] = df["depth_km"].apply(classify_depth)

print(f"\nTotal Earthquakes Analyzed (M >= 4.0): {len(df)}")
print(f"Maximum Magnitude Recorded: M{df['magnitude'].max():.1f}")
print(f"Mean Focal Depth: {df['depth_km'].mean():.1f} km\n")
print(df["depth_class"].value_counts())

df.to_csv("japan_earthquakes_catalog.csv", index=False)

fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

sc = axes[0].scatter(
    df["longitude"],
    df["latitude"],
    c=df["depth_km"],
    s=(df["magnitude"] ** 2.5),
    cmap="viridis_r",
    alpha=0.75,
    edgecolors="black",
    linewidth=0.3,
)
axes[0].set_title("Japan Seismic Epicenters (M >= 4.0)")
axes[0].set_xlabel("Longitude (°E)")
axes[0].set_ylabel("Latitude (°N)")
axes[0].grid(True, linestyle="--", alpha=0.4)
cbar = plt.colorbar(sc, ax=axes[0])
cbar.set_label("Focal Depth (km)")

axes[1].hist(df["magnitude"], bins=15, color="#2b5c8f", edgecolor="white", alpha=0.9)
axes[1].set_title("Earthquake Magnitude Frequency Distribution")
axes[1].set_xlabel("Magnitude (Mw / Mb)")
axes[1].set_ylabel("Number of Events")
axes[1].grid(True, linestyle="--", alpha=0.4)

plt.tight_layout()
plt.savefig("japan_seismicity_analysis.png", dpi=300)
print("\nDone! Files created successfully.")
