from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QGridLayout
)
from PyQt6.QtCore import Qt
import pyqtgraph as pg

class StatCard(QFrame):
    def __init__(self, title, value, color):
        super().__init__()
        self.setObjectName("StatCard")
        self.setStyleSheet(f"""
            #StatCard {{
                background-color: white;
                border-radius: 8px;
                border-left: 5px solid {color};
            }}
        """)
        
        layout = QVBoxLayout(self)
        
        title_label = QLabel(title)
        title_label.setStyleSheet("color: #666666; font-size: 14px; font-weight: bold;")
        layout.addWidget(title_label)
        
        value_label = QLabel(str(value))
        value_label.setStyleSheet("color: #333333; font-size: 24px; font-weight: bold;")
        layout.addWidget(value_label)

class DashboardView(QWidget):
    def __init__(self, dashboard_controller):
        super().__init__()
        self.controller = dashboard_controller
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        # Header
        header = QLabel("Dashboard Overview")
        header.setObjectName("HeaderLabel")
        layout.addWidget(header)

        # Statistics Cards
        stats = self.controller.get_statistics()
        
        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(20)
        
        cards_layout.addWidget(StatCard("Total Patients", stats["total_patients"], "#3b82f6"))
        cards_layout.addWidget(StatCard("Today's Appointments", stats["todays_appointments"], "#10b981"))
        cards_layout.addWidget(StatCard("Total Revenue", f"${stats['total_revenue']:.2f}", "#f59e0b"))
        
        layout.addLayout(cards_layout)

        # Chart
        chart_frame = QFrame()
        chart_frame.setStyleSheet("background-color: white; border-radius: 8px;")
        chart_layout = QVBoxLayout(chart_frame)
        
        chart_title = QLabel("Revenue Overview")
        chart_title.setStyleSheet("font-size: 16px; font-weight: bold; margin-bottom: 10px;")
        chart_layout.addWidget(chart_title)

        self.plot_widget = pg.PlotWidget()
        self.plot_widget.setBackground('w')
        self.plot_widget.showGrid(x=True, y=True, alpha=0.3)
        
        x_data, y_data = self.controller.get_revenue_data()
        
        pen = pg.mkPen(color='#3b82f6', width=3)
        self.plot_widget.plot(x_data, y_data, pen=pen, symbol='o', symbolSize=8, symbolBrush='#3b82f6')
        
        chart_layout.addWidget(self.plot_widget)
        
        layout.addWidget(chart_frame)
        layout.addStretch()
