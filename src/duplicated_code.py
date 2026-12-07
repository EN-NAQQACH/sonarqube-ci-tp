def summarize_sales(sales):
    result = {}
    result["count"] = len(sales)
    result["total"] = sum(sales)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(sales) if sales else 0
    result["maximum"] = max(sales) if sales else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["label"] = "ventes"
    result["currency"] = "MAD"
    result["count_label"] = f"{result['count']} elements"
    result["total_label"] = f"{result['total']:.2f} MAD"
    result["average_label"] = f"{result['average']:.2f} MAD"
    return result


def summarize_purchases(purchases):
    result = {}
    result["count"] = len(purchases)
    result["total"] = sum(purchases)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(purchases) if purchases else 0
    result["maximum"] = max(purchases) if purchases else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["label"] = "achats"
    result["currency"] = "MAD"
    result["count_label"] = f"{result['count']} elements"
    result["total_label"] = f"{result['total']:.2f} MAD"
    result["average_label"] = f"{result['average']:.2f} MAD"
    return result
