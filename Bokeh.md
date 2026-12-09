```python
from bokeh.plotting import figure, show

p = figure(title="Динаміка показника", x_axis_label="Місяць", y_axis_label="Значення")
p.line([1, 2, 3, 4], [10, 15, 13, 18], line_width=2, legend_label="Тренд")
p.circle([1, 2, 3, 4], [10, 15, 13, 18], size=8, color="navy")

show(p)  # Відкриє інтерактивний графік у браузері
```