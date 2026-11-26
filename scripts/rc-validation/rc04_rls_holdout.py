"""Offline PI36 prediction check. Run: python rc04_rls_holdout.py evidence.zip"""
import csv
import hashlib
import io
import sys
import zipfile

import numpy as np


def evaluate(archive):
    with zipfile.ZipFile(archive) as package:
        raw = package.read("amostras.csv")
    digest = hashlib.sha256(raw).hexdigest()
    if digest != "b87fabf5fe24e0a2c9c7ad5c5e5b118ed8e9d506f76dbe119b4c204af71d5909":
        raise ValueError("Expected the 2026-11-21 PI36 CSV")
    rows = [r for r in csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))) if r["fase"] == "PI"]
    assert [int(r["k"]) for r in rows] == list(range(1, 241))
    assert [float(r["sp"]) for r in rows] == [1]*40 + [2]*100 + [1]*100
    y = np.array([float(r["adc_r"]) for r in rows]) - 1
    u = np.array([float(r["acao_lida"]) for r in rows]) - 1
    requested = np.array([float(r["acao_solicitada"]) for r in rows]) - 1
    mismatch = np.max(np.abs(u[1:] - requested[:-1]))
    print("Max command readback mismatch:", mismatch)
    assert mismatch < 1e-5

    # u[k] below is the readback acquired with y[k], before the next write.
    def regressors(history, k):
        return np.array([history[k-1], history[k-2], u[k], u[k-1]])

    theta = np.zeros(4)
    covariance = np.eye(4) * 1e4
    for k in range(2, 140):
        phi = regressors(y, k)
        gain = covariance @ phi / (1 + phi @ covariance @ phi)
        theta += gain * (y[k] - phi @ theta)
        covariance -= np.outer(gain, phi @ covariance)

    one_step = np.array([regressors(y, k) @ theta for k in range(140, 240)])
    rollout = y.copy()
    for k in range(140, 240):
        rollout[k] = regressors(rollout, k) @ theta
    print("Frozen coefficients:", theta)
    for label, prediction in [("one-step", one_step), ("recursive", rollout[140:]),
                              ("persistence one-step", y[139:239])]:
        error = prediction - y[140:]
        print(label, "RMSE", np.sqrt(np.mean(error**2)), "MAE", np.mean(abs(error)),
              "max absolute error", np.max(abs(error)))
    return rows, one_step + 1, rollout[140:] + 1


if __name__ == "__main__":
    evaluate(sys.argv[1])
