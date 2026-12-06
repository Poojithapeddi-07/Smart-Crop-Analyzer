def calculate_profit(area, investment, yield_qtl, price_per_quintal):
    revenue = area * yield_qtl * price_per_quintal
    profit = revenue - investment
    roi = (profit / investment * 100) if investment > 0 else 0
    return {
        "area": area,
        "investment": investment,
        "estimated_revenue": round(revenue, 2),
        "estimated_profit": round(profit, 2),
        "roi_percent": round(roi, 2),
    }
