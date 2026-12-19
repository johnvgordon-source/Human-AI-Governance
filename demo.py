"""Synthetic portfolio demonstration; not a production integration."""
def review(record):
    issues=[]
    if record.get("contains_sensitive_data"): issues.append("minimise or restrict input")
    if not record.get("evidence_checked"): issues.append("check evidence")
    if not record.get("human_approved"): issues.append("obtain approval")
    return issues
if __name__ == "__main__":
    assert review({"evidence_checked":True,"human_approved":True})==[]
    assert len(review({"contains_sensitive_data":True}))==3
    print("Governance review checks passed")
