def _summarize(values, label):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values) if values else 0
    result["maximum"] = max(values) if values else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["label"] = label
    result["currency"] = "MAD"
    result["count_label"] = f"{result['count']} elements"
    result["total_label"] = f"{result['total']:.2f} MAD"
    result["average_label"] = f"{result['average']:.2f} MAD"
    return result


def summarize_sales(sales):
    return _summarize(sales, "ventes")


def summarize_purchases(purchases):
    return _summarize(purchases, "achats")
