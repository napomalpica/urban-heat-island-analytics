"""Generate reproducible analytical figures from uhi_timeseries_master.csv.

Outputs:
    assets/paris_uhi_vulnerability_overview.png
    assets/paris_uhi_seasonal_matrix.png
"""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "etapa_2_observatorio" / "uhi_timeseries_master.csv"
ASSETS_DIR = ROOT / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)


def fmt_arr(zone_id: int) -> str:
    n = int(zone_id)
    return "1er" if n == 1 else f"{n}ème"


def load_data() -> pd.DataFrame:
    df = pd.read_csv(CSV_PATH)
    for col in ["LST_Landsat_30m", "NDVI_S2_10m", "Population_Count"]:
        col_min, col_max = df[col].min(), df[col].max()
        df[f"{col}_norm"] = (df[col] - col_min) / (col_max - col_min)
    df["UVI"] = (
        0.5 * df["LST_Landsat_30m_norm"]
        + 0.3 * (1.0 - df["NDVI_S2_10m_norm"])
        + 0.2 * df["Population_Count_norm"]
    ) * 100.0
    df["zone_num"] = df["zone_id"].astype(int)
    df["arr_label"] = df["zone_num"].apply(fmt_arr)
    return df


def configure_style() -> None:
    plt.rcParams.update(
        {
            "figure.facecolor": "#FFFFFF",
            "axes.facecolor": "#FFFFFF",
            "axes.edgecolor": "#CBD5E1",
            "axes.linewidth": 0.8,
            "axes.labelcolor": "#1E293B",
            "xtick.color": "#475569",
            "ytick.color": "#334155",
            "text.color": "#0F172A",
            "font.family": "DejaVu Sans",
            "font.size": 10,
            "grid.color": "#E2E8F0",
            "grid.linewidth": 0.7,
        }
    )


def plot_vulnerability_overview(df: pd.DataFrame) -> None:
    summer = df[df["month"].isin([6, 7, 8])]
    agg = (
        summer.groupby(["zone_num", "arr_label"], as_index=False)
        .agg(
            LST=("LST_Landsat_30m", "mean"),
            NDVI=("NDVI_S2_10m", "mean"),
            Pop=("Population_Count", "mean"),
            UVI=("UVI", "mean"),
        )
        .sort_values("UVI", ascending=True)
    )

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(15.5, 6.8), gridspec_kw={"width_ratios": [1.05, 1.15]}
    )
    fig.subplots_adjust(wspace=0.28, top=0.84, bottom=0.14, left=0.07, right=0.95)

    # Panel A: UVI Ranking colored by Summer LST
    cmap_lst = plt.get_cmap("YlOrRd")
    norm_lst = mcolors.Normalize(vmin=agg["LST"].min() - 0.5, vmax=agg["LST"].max() + 0.3)
    colors = cmap_lst(norm_lst(agg["LST"].values))

    bars = ax1.barh(agg["arr_label"], agg["UVI"], color=colors, edgecolor="#475569", linewidth=0.4, height=0.72)
    ax1.set_xlim(0, 84)
    ax1.set_xlabel("Urban Vulnerability Index — UVI (0–100)", fontsize=10, fontweight="bold", labelpad=8)
    ax1.set_title("A. Summer UVI Ranking by Arrondissement", fontsize=11.5, fontweight="bold", loc="left", pad=10)
    ax1.grid(axis="x", linestyle="--", alpha=0.8)
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    for bar, uvi_val in zip(bars, agg["UVI"]):
        ax1.text(
            uvi_val + 0.9,
            bar.get_y() + bar.get_height() / 2,
            f"{uvi_val:.1f}",
            va="center",
            ha="left",
            fontsize=8.2,
            color="#334155",
        )

    sm = plt.cm.ScalarMappable(cmap=cmap_lst, norm=norm_lst)
    sm.set_array([])
    cbar = fig.colorbar(sm, ax=ax1, orientation="vertical", pad=0.02, aspect=28)
    cbar.set_label("Mean Summer LST (°C)", fontsize=9, color="#334155")
    cbar.ax.tick_params(labelsize=8.5)

    # Panel B: NDVI vs LST bubble chart (size = Population, color = UVI)
    cmap_uvi = plt.get_cmap("RdYlBu_r")
    norm_uvi = mcolors.Normalize(vmin=agg["UVI"].min(), vmax=agg["UVI"].max())
    sizes = (agg["Pop"] / agg["Pop"].max()) * 650 + 70

    sc = ax2.scatter(
        agg["NDVI"],
        agg["LST"],
        s=sizes,
        c=agg["UVI"],
        cmap=cmap_uvi,
        norm=norm_uvi,
        alpha=0.88,
        edgecolors="#1E293B",
        linewidths=0.7,
        zorder=3,
    )

    # Linear trend line
    slope, intercept = np.polyfit(agg["NDVI"], agg["LST"], 1)
    x_line = np.linspace(agg["NDVI"].min() - 0.02, agg["NDVI"].max() + 0.02, 100)
    ax2.plot(x_line, slope * x_line + intercept, color="#475569", linestyle="--", linewidth=1.2, alpha=0.85, zorder=2)

    r_val = agg["LST"].corr(agg["NDVI"])
    ax2.text(
        0.97,
        0.95,
        f"Pearson r = {r_val:.2f}\nBubble size = Population",
        transform=ax2.transAxes,
        ha="right",
        va="top",
        fontsize=9,
        color="#1E293B",
        bbox={"boxstyle": "round,pad=0.45", "facecolor": "#F8FAFC", "edgecolor": "#CBD5E1", "linewidth": 0.8},
    )

    # Label notable arrondissements with explicit offsets to avoid overlap
    label_offsets = {
        "1er": (-22, 10),
        "4ème": (9, -11),
        "11ème": (-38, 2),
        "12ème": (-14, 15),
        "13ème": (-14, -20),
        "15ème": (14, 6),
        "16ème": (-16, -21),
        "18ème": (15, -6),
        "20ème": (13, 4),
    }
    for _, row in agg.iterrows():
        lbl = row["arr_label"]
        if lbl in label_offsets:
            dx, dy = label_offsets[lbl]
            ax2.annotate(
                lbl,
                (row["NDVI"], row["LST"]),
                xytext=(dx, dy),
                textcoords="offset points",
                fontsize=8.5,
                fontweight="bold",
                color="#0F172A",
            )

    ax2.set_xlabel("Mean Summer Vegetation Index — NDVI (Sentinel-2, 10 m)", fontsize=10, fontweight="bold", labelpad=8)
    ax2.set_ylabel("Mean Summer Land Surface Temperature — LST (°C, Landsat 8/9)", fontsize=10, fontweight="bold", labelpad=8)
    ax2.set_title("B. Vegetation Cooling Effect & Demographic Exposure", fontsize=11.5, fontweight="bold", loc="left", pad=10)
    ax2.set_xlim(0.08, 0.52)
    ax2.set_ylim(25.5, 30.6)
    ax2.grid(True, linestyle="--", alpha=0.8)
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    cbar2 = fig.colorbar(sc, ax=ax2, orientation="vertical", pad=0.02, aspect=28)
    cbar2.set_label("Urban Vulnerability Index (UVI)", fontsize=9, color="#334155")
    cbar2.ax.tick_params(labelsize=8.5)

    fig.suptitle(
        "Paris Urban Heat Island (UHI) — Summer Vulnerability & Vegetation Cooling (Jun–Aug, 2016–2026)",
        fontsize=13.5,
        fontweight="bold",
        y=0.95,
    )
    fig.text(
        0.5,
        0.025,
        "Source: uhi_timeseries_master.csv (Landsat 8/9 ST_B10 30 m, Sentinel-2 MSI 10 m, WorldPop). UVI = 50% LST + 30% (1 - NDVI) + 20% Population.",
        ha="center",
        fontsize=8.5,
        color="#64748B",
    )

    out_path = ASSETS_DIR / "paris_uhi_vulnerability_overview.png"
    fig.savefig(out_path, dpi=180)
    plt.close(fig)
    print(f"Saved {out_path}")


def plot_seasonal_matrix(df: pd.DataFrame) -> None:
    pivot = df.pivot_table(index="zone_num", columns="month", values="LST_Landsat_30m", aggfunc="mean")
    summer_order = pivot[[6, 7, 8]].mean(axis=1).sort_values(ascending=False).index
    pivot = pivot.loc[summer_order]

    month_labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    row_labels = [fmt_arr(z) for z in pivot.index]

    fig, ax = plt.subplots(figsize=(13.5, 7.2))
    fig.subplots_adjust(top=0.86, bottom=0.12, left=0.08, right=0.94)

    im = ax.imshow(pivot.values, cmap="RdYlBu_r", aspect="auto", vmin=5, vmax=35)

    ax.set_xticks(np.arange(len(month_labels)))
    ax.set_xticklabels(month_labels, fontsize=9.5, fontweight="bold")
    ax.set_yticks(np.arange(len(row_labels)))
    ax.set_yticklabels(row_labels, fontsize=9)

    ax.set_xticks(np.arange(-0.5, len(month_labels), 1), minor=True)
    ax.set_yticks(np.arange(-0.5, len(row_labels), 1), minor=True)
    ax.grid(which="minor", color="#FFFFFF", linestyle="-", linewidth=1.2)
    ax.tick_params(which="minor", bottom=False, left=False)

    for i in range(pivot.shape[0]):
        for j in range(pivot.shape[1]):
            val = pivot.values[i, j]
            txt_color = "#FFFFFF" if (val >= 28.5 or val <= 10.5) else "#0F172A"
            ax.text(j, i, f"{val:.1f}", ha="center", va="center", fontsize=8, color=txt_color)

    cbar = fig.colorbar(im, ax=ax, pad=0.02, aspect=26)
    cbar.set_label("Mean Land Surface Temperature — LST (°C)", fontsize=9.5, color="#334155")
    cbar.ax.tick_params(labelsize=8.5)

    ax.set_xlabel("Month", fontsize=10, fontweight="bold", labelpad=8)
    ax.set_ylabel("Arrondissement (ordered by summer LST)", fontsize=10, fontweight="bold", labelpad=8)
    fig.suptitle(
        "Paris Monthly Mean Land Surface Temperature (LST, °C) by Arrondissement (2016–2026)",
        fontsize=13,
        fontweight="bold",
        y=0.95,
    )
    fig.text(
        0.5,
        0.025,
        "Source: uhi_timeseries_master.csv (Landsat 8/9 Collection 2 Level-2, ST_B10, 30 m).",
        ha="center",
        fontsize=8.5,
        color="#64748B",
    )

    out_path = ASSETS_DIR / "paris_uhi_seasonal_matrix.png"
    fig.savefig(out_path, dpi=180)
    plt.close(fig)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    configure_style()
    dataframe = load_data()
    plot_vulnerability_overview(dataframe)
    plot_seasonal_matrix(dataframe)
