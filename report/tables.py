"""Write the report's numerical appendix directly from the checked-in results."""

import csv
import json
from pathlib import Path

DATA = Path("results")
PRETTY = {
    "ppo": "PPO", "random": "Random", "stationary_wide": "Wide / wide",
    "stationary_focused": "Focused / focused", "stationary_wide_focused": "Wide / focused",
    "stationary_focused_wide": "Focused / wide", "independent": "Independent", "joint": "Joint",
    "rollout": "Rollout", "one_step": "One-step", "nominal": "Nominal", "expanded": "Expanded",
    "mixture": "Mixture",
}


def read(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def table(headers, rows, numeric_from):
    print("| " + " | ".join(headers) + " |")
    print("| " + " | ".join("---" if i < numeric_from else "---:" for i in range(len(headers))) + " |")
    for row in rows:
        print("| " + " | ".join(str(value) for value in row) + " |")
    print()


def numbers(*values):
    return [f"{value:.5g}".replace("-", "−") for value in values]


def appendix():
    print("# Numerical appendix\n")
    print("Tables below are generated from the checked-in benchmark outputs. Rounding is for display. The repository retains every scenario-level record, full aggregate, and validation score.\n")
    print("## Original simulator and website audit\n")
    original = []
    for path in sorted((DATA / "upstream").glob("*.json")):
        original.append((path.stem, json.loads(path.read_text(encoding="utf-8"))))
    rows = []
    for label, report in original:
        selected = report["observer"]["selected"]
        observer = report["observer"]["held_out"]
        branches = ",".join(str(channel) for channel in selected["channels"])
        rows.append([
            label, branches, selected["history"], selected["kernel_size"],
            *numbers(observer["patch_mse"], observer["forecast_mse"], observer["loss"]),
        ])
    table(["Run", "Channels", "History", "Kernel", "Patch MSE", "Forecast MSE", "Combined loss"], rows, 2)

    with (DATA / "website-comparison.csv").open(encoding="utf-8") as stream:
        entries = list(csv.DictReader(stream))
    rows = [
        [f'{r["dimensions"]}D · {r["experiment_seed"]}', PRETTY[r["policy"]],
         *numbers(float(r["website_mean_return"]), float(r["rerun_mean_return"]), float(r["difference"]))]
        for r in entries
    ]
    print("Mean return is larger when performance improves. The wide and focused controls in this table each use one stationary camera.\n")
    table(["Run", "Policy", "Published", "Rerun", "Rerun − published"],
          [[a,b.replace(" / wide","").replace(" / focused",""),*c] for a,b,*c in rows], 2)

    print("Original StarSystem test MSEs were measured before validation-based route selection.\n")
    names = ("D1 -> D5", "D2 -> D5", "D1 -> D2 -> D5", "D2 -> D1 -> D5", "D5 training mean")
    table(
        ["Run", "D1 → D5", "D2 → D5", "D1 → D2 → D5", "D2 → D1 → D5", "Training mean"],
        [[label, *numbers(*(r["star_system"]["held_out_mse"][name] for name in names))] for label, r in original],
        1,
    )

    print("## Single-camera Fourier observer\n")
    print("Motion and focus columns are fractions of requested actions. Depth is the fraction of actual changes in layer.\n")
    rows = []
    for result in read("summary.json")["runs"]:
        for name, metrics in result["new_observer_policy_means"].items():
            label = f'{result["dimensions"]}D · {result["experiment_seed"]}'
            policy = PRETTY[name].replace(" / wide","").replace(" / focused","")
            rows.append([label, policy, *numbers(
                metrics["return"], metrics["patch_mse"], metrics["forecast_mse"],
                metrics["move_fraction"], metrics["focus_fraction"], metrics["depth_move_fraction"],
            )])
    table(["Run", "Policy", "Return", "Patch MSE", "Forecast MSE", "Moves", "Focus", "Depth"], rows, 2)

    print("## Coordinated sensing and supervised transfer\n")
    print("Labels give the test field followed by the training family. In a fixed pair, the first lens belongs to the first camera. Repeat is the mean duplicate-reading fraction.\n")
    team = read("team/summary.json")
    for dimension, data in team["reports"].items():
        print(f"### {dimension.upper()} fitted models\n")
        rows = []
        for condition, results in data["conditions"].items():
            for name, score in results["means"].items():
                short = condition.replace("nominal", "nom.").replace("expanded", "exp.").replace("shifted", "shift.")
                rows.append([short, PRETTY[name], *numbers(
                    score["objective"], score["global_mse"], score["forecast_mse"],
                    score["mean_action_cost"], score["duplicate_fraction"],
                )])
        table(["Field / model", "Policy or lenses", "Loss", "Field MSE", "Forecast MSE", "Cost", "Repeat"], rows, 2)

    print("## Online adaptation and fixed-model controls\n")
    print("Each cell gives the mean team loss. Fixed wide uses both cameras stationary with the wide lens and the same schedule under all three observers.\n")
    new = read("adaptation/summary.json")
    rows = []
    for dimension, data in new["reports"].items():
        for condition, result in data["conditions"].items():
            field, action = condition.split("/")
            label = field.replace("_", " ").capitalize()
            policy = "Joint" if action == "joint" else "Fixed wide"
            values = [result["means"][m]["objective"] for m in ("nominal", "expanded", "mixture")]
            rows.append([dimension.upper(), label, policy, *numbers(*values)])
    table(["Dimension", "Field", "Policy", "Nominal", "Expanded", "Mixture"], rows, 3)

    print("The next table records the mean posterior weight on the expanded component in the mixture.\n")
    rows = []
    for dimension, data in new["reports"].items():
        for condition, result in data["conditions"].items():
            field, action = condition.split("/")
            label = field.replace("_", " ").capitalize()
            policy = "Joint" if action == "joint" else "Fixed wide"
            values = result["mean_expanded_weight"]
            keys = ("expanded_weight_tick_0", "expanded_weight_tick_3", "expanded_weight_final")
            rows.append([dimension.upper(), label, policy, *numbers(*(values[key] for key in keys))])
    table(["Dimension", "Field", "Policy", "Tick 0", "Tick 3", "Final tick"], rows, 3)

    print("[All machine-readable results and output trajectories](https://github.com/Ali-Al-Habsyi/FINALREPORT/tree/main/results)\n")


if __name__ == "__main__":
    appendix()
