def analyze_health(glucose, haemoglobin, cholesterol):
    findings = []

    # Glucose Analysis
    if glucose < 70:
        findings.append("Low blood glucose (Hypoglycemia Risk)")
    elif glucose <= 99:
        findings.append("Normal blood glucose")
    elif glucose <= 125:
        findings.append("Prediabetes range")
    else:
        findings.append("High blood glucose (Diabetes Risk)")

    # Haemoglobin Analysis
    if haemoglobin < 12:
        findings.append("Low haemoglobin (Possible Anemia)")
    elif haemoglobin <= 17:
        findings.append("Normal haemoglobin")
    else:
        findings.append("High haemoglobin")

    # Cholesterol Analysis
    if cholesterol < 200:
        findings.append("Desirable cholesterol level")
    elif cholesterol <= 239:
        findings.append("Borderline high cholesterol")
    else:
        findings.append("High cholesterol")

    return findings