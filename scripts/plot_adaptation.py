"""Render the model selection figure from the saved benchmark."""

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def plot(data_path: Path, output: Path) -> None:
    summary = json.loads(data_path.read_text(encoding="utf-8"))
    conditions = summary["reports"]
    scenes = ("nominal", "calibrated_shift", "unseen_shift")
    labels = ("Nominal", "Calibrated shift", "Unseen shift")
    color_scene = ("#236487", "#b35127", "#638343")
    methods = ("nominal", "expanded", "mixture")
    colors = ("#28739b", "#b35127", "#182432")
    fig, (left, right) = plt.subplots(1, 2, figsize=(10.9, 4.55), layout="constrained")

    ticks, ylabels = [], []
    for di, (dimension, result) in enumerate(conditions.items()):
        for si, (scene, scene_label) in enumerate(zip(scenes, labels)):
            record = result["conditions"][f"{scene}/joint"]
            y = 5 - (di * 3 + si)
            ticks.append(y)
            ylabels.append(f"{dimension.upper()} · {scene_label}")
            for mi, method in enumerate(methods):
                loss = record["means"][method]["objective"]
                left.scatter(loss, y + (1 - mi) * 0.18, s=38, color=colors[mi],
                             label=method.capitalize() if di == 0 and si == 0 else None)
            weight = record["mean_expanded_weight"]
            order = ("expanded_weight_tick_0", "expanded_weight_tick_3", "expanded_weight_final")
            right.plot(
                [0, 3, summary["metadata"]["horizon"]], [weight[key] for key in order], marker="o",
                color=color_scene[si], lw=2, ls="-" if di == 0 else "--",
                label=f"{dimension.upper()} · {scene_label}",
            )

    left.set_yticks(ticks, ylabels)
    left.set_ylim(-0.55, 5.55)
    left.set_xscale("log")
    left.set_xlabel("Team loss (log scale, lower is better)")
    left.set_title("Joint policy with each observer", loc="left", weight="bold", pad=13)
    left.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), frameon=False, ncol=3, fontsize=9)
    left.grid(axis="x", color="#dce3ea", lw=0.8)

    right.set_ylim(-0.03, 1.03)
    right.set_xticks([0, 3, summary["metadata"]["horizon"]])
    right.set_xlabel("Observation tick")
    right.set_ylabel("Mean expanded-model weight")
    right.set_title("Mixture weight from live readings", loc="left", weight="bold", pad=13)
    right.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), frameon=False, ncol=2, fontsize=8)
    right.grid(color="#dce3ea", lw=0.8)

    for axis in (left, right):
        axis.spines[["top", "right"]].set_visible(False)
        axis.set_axisbelow(True)
    fig.savefig(output, dpi=170, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("summary", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    plot(args.summary, args.output)
