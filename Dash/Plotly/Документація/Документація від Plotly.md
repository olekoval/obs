---
tags:
  - dash
  - plotly
---

- [Plotly](https://plotly.com/)
- [Basic Charts](https://plotly.com/python/basic-charts/)
## Документація по побудові графіків
### <span style="color: teal;">Histograms</span>
- **Туторіал і приклади гістограм (Plotly Express та Graph Objects):** [Histograms in Python — Plotly](https://plotly.com/python/histograms/)
    
- **API-довідник `plotly.express.histogram` (усі параметри, агрегації та нормалізація):** [plotly.express.histogram documentation](https://plotly.github.io/plotly.py-docs/generated/plotly.express.histogram.html)
    
- **Довідник атрибутів trace для низькорівневого `go.Histogram`:** [Python Figure Reference: histogram Traces — Plotly](https://plotly.com/python/reference/histogram/)
    
- **2D-гістограми / Density Heatmaps:** [2D Histograms in Python — Plotly](https://plotly.com/python/2D-Histogram/)
### <span style="color: teal;">Scatter</span>
- **Scatter plots in Python (основний гайд + розділ про Dash):** [Scatter plots in Python — Plotly](https://plotly.com/python/line-and-scatter/) — містить приклади побудови scatter plots через `plotly.express.scatter`, налаштування кольору, розміру (`bubble charts`), символів, групування точок (`scattermode="group"`) та приклад використання всередині Dash-додатку.
    
- **API-довідник `plotly.express.scatter`:** [plotly.express.scatter — 7.1.0 documentation](https://plotly.com/python-api-reference/generated/plotly.express.scatter.html) — повний список параметрів (`x`, `y`, `color`, `size`, `symbol`, `hover_data`, `custom_data` для колбеків Dash тощо).
    
- **API-довідник `plotly.graph_objects.Scatter`:** [plotly.graph_objects.Scatter — 7.1.0 documentation](https://plotly.com/python-api-reference/generated/plotly.graph_objects.Scatter.html) — низькорівневий об'єкт для тонкого налаштування точок, ліній і маркерів.
    
- **Практичний гід зі scatter plots:** [Scatter Plots: A Complete Guide with 17 Examples — Plotly Blog](https://plotly.com/blog/scatter-plot-guide/) — додаткові приклади з трендлініями (`OLS`), логарифмічними осями та великими обсягами даних.