from __future__ import annotations

import argparse
import csv
from pathlib import Path

import cv2
import numpy as np


IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


def read_image(path: Path) -> np.ndarray:
    image = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError(f"Could not read image: {path}")
    return image


def estimate_noise(gray: np.ndarray) -> float:
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    residual = gray.astype(np.float32) - blurred.astype(np.float32)
    return float(np.std(residual))


def enhance_local_contrast(image: np.ndarray) -> np.ndarray:
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    l_channel, a_channel, b_channel = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=1.35, tileGridSize=(8, 8))
    enhanced_l = clahe.apply(l_channel)
    blended_l = cv2.addWeighted(l_channel, 0.72, enhanced_l, 0.28, 0)
    return cv2.cvtColor(cv2.merge((blended_l, a_channel, b_channel)), cv2.COLOR_LAB2BGR)


def gamma_lift(image: np.ndarray) -> np.ndarray:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    mean_value = float(np.mean(gray)) / 255.0
    gamma = 0.86 if mean_value < 0.32 else 0.94
    table = np.array(
        [np.clip(((i / 255.0) ** gamma) * 255.0, 0, 255) for i in range(256)],
        dtype=np.uint8,
    )
    return cv2.LUT(image, table)


def denoise_adaptively(image: np.ndarray) -> np.ndarray:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    noise = estimate_noise(gray)
    h = float(np.clip(noise * 0.55, 3.0, 9.0))
    return cv2.fastNlMeansDenoisingColored(
        image,
        None,
        h=h,
        hColor=h,
        templateWindowSize=7,
        searchWindowSize=21,
    )


def sharpen_mildly(image: np.ndarray) -> np.ndarray:
    blurred = cv2.GaussianBlur(image, (0, 0), sigmaX=1.0)
    return cv2.addWeighted(image, 1.12, blurred, -0.12, 0)


def alen_r_refine(image: np.ndarray) -> np.ndarray:
    lifted = gamma_lift(image)
    contrast = enhance_local_contrast(lifted)
    denoised = denoise_adaptively(contrast)
    sharpened = sharpen_mildly(denoised)
    return np.clip(sharpened, 0, 255).astype(np.uint8)


def entropy(gray: np.ndarray) -> float:
    hist = cv2.calcHist([gray], [0], None, [256], [0, 256]).ravel()
    probs = hist / max(float(hist.sum()), 1.0)
    probs = probs[probs > 0]
    return float(-np.sum(probs * np.log2(probs)))


def image_metrics(image: np.ndarray) -> dict[str, float]:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return {
        "brightness": round(float(np.mean(gray)), 2),
        "contrast": round(float(np.std(gray)), 2),
        "entropy": round(entropy(gray), 3),
        "sharpness": round(float(cv2.Laplacian(gray, cv2.CV_64F).var()), 2),
        "noise_estimate": round(estimate_noise(gray), 2),
    }


def resize_for_panel(image: np.ndarray, width: int = 420) -> np.ndarray:
    height = max(1, int(image.shape[0] * (width / image.shape[1])))
    return cv2.resize(image, (width, height), interpolation=cv2.INTER_AREA)


def add_label(image: np.ndarray, label: str) -> np.ndarray:
    header = np.full((48, image.shape[1], 3), 245, dtype=np.uint8)
    cv2.putText(
        header,
        label,
        (16, 32),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.75,
        (24, 24, 24),
        2,
        cv2.LINE_AA,
    )
    return np.vstack((header, image))


def comparison_panel(original: np.ndarray, baseline: np.ndarray, modified: np.ndarray) -> np.ndarray:
    original_r = resize_for_panel(original)
    baseline_r = cv2.resize(baseline, (original_r.shape[1], original_r.shape[0]))
    modified_r = cv2.resize(modified, (original_r.shape[1], original_r.shape[0]))
    spacer = np.full((original_r.shape[0] + 48, 14, 3), 255, dtype=np.uint8)
    return np.hstack(
        (
            add_label(original_r, "Input image"),
            spacer,
            add_label(baseline_r, "ALEN baseline"),
            spacer,
            add_label(modified_r, "ALEN-R modified"),
        )
    )


def find_images(folder: Path) -> list[Path]:
    return sorted(
        path
        for path in folder.iterdir()
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
    )


def resolve_baseline_path(baseline_dir: Path, original_path: Path) -> Path:
    for suffix in IMAGE_EXTENSIONS:
        candidate = baseline_dir / f"{original_path.stem}{suffix}"
        if candidate.exists():
            return candidate
    raise FileNotFoundError(f"No ALEN baseline output found for {original_path.name}")


def run(input_dir: Path, baseline_dir: Path, modified_dir: Path, comparison_dir: Path) -> None:
    modified_dir.mkdir(parents=True, exist_ok=True)
    comparison_dir.mkdir(parents=True, exist_ok=True)
    images = find_images(input_dir)
    if not images:
        raise FileNotFoundError(f"No input images found in {input_dir}")

    summary_path = comparison_dir / "alen_r_metrics.csv"
    with summary_path.open("w", newline="", encoding="utf-8") as csv_file:
        fieldnames = ["image"]
        for prefix in ("input", "alen", "alen_r"):
            fieldnames.extend(
                [
                    f"{prefix}_brightness",
                    f"{prefix}_contrast",
                    f"{prefix}_entropy",
                    f"{prefix}_sharpness",
                    f"{prefix}_noise_estimate",
                ]
            )
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()

        for original_path in images:
            baseline_path = resolve_baseline_path(baseline_dir, original_path)
            original = read_image(original_path)
            baseline = read_image(baseline_path)
            modified = alen_r_refine(baseline)

            modified_path = modified_dir / f"{original_path.stem}_alen_r.png"
            comparison_path = comparison_dir / f"{original_path.stem}_comparison.png"
            cv2.imwrite(str(modified_path), modified)
            cv2.imwrite(str(comparison_path), comparison_panel(original, baseline, modified))

            row: dict[str, str | float] = {"image": original_path.name}
            for prefix, image in (
                ("input", original),
                ("alen", baseline),
                ("alen_r", modified),
            ):
                for key, value in image_metrics(image).items():
                    row[f"{prefix}_{key}"] = value
            writer.writerow(row)
            print(f"Created {comparison_path}")

    print(f"Metrics saved to {summary_path}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Apply ALEN-R refinement to ALEN baseline outputs.")
    parser.add_argument("--input", default="Data/test_images_dicm_5")
    parser.add_argument("--baseline", default="Results/baseline_alen")
    parser.add_argument("--modified", default="Results/modified_alen_r")
    parser.add_argument("--comparisons", default="Results/comparisons")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run(
        Path(args.input),
        Path(args.baseline),
        Path(args.modified),
        Path(args.comparisons),
    )


if __name__ == "__main__":
    main()
