from PyQt6 import QtWidgets, QtGui, QtCore
import sys
import os
from libs.train_data import update_csv
from libs.feature_engineer import engineer_features
from libs.training import train_model
from libs.predict_next_day import predict_next_day
from libs.diet_check import check_diet
from libs.cost_estimator import estimate_cost
from libs.diet_suggestion import suggest_weekly_plan  # NEW IMPORT


class DietAssistantGUI(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Smart Grocery Diet Assistant")
        self.setGeometry(100, 100, 500, 400)
        self.layout = QtWidgets.QVBoxLayout()

        # Buttons
        self.btn_update_dataset = QtWidgets.QPushButton("Update Dataset from Cloud")
        self.btn_engineer_features = QtWidgets.QPushButton("Feature Engineer Data")
        self.btn_train_model = QtWidgets.QPushButton("Train New Model")
        self.btn_predict_usage = QtWidgets.QPushButton("Predict Next Day Usage")
        self.btn_diet_check = QtWidgets.QPushButton("Check Diet Warnings")
        self.btn_cost_estimate = QtWidgets.QPushButton("Estimate Cost")
        self.btn_weekly_plan = QtWidgets.QPushButton("Suggest Weekly Plan")  # NEW

        # Output Text Area
        self.output = QtWidgets.QTextEdit()
        self.output.setReadOnly(True)

        # Add buttons to layout
        for btn in [self.btn_update_dataset, self.btn_engineer_features, self.btn_train_model,
                    self.btn_predict_usage, self.btn_diet_check, self.btn_cost_estimate, self.btn_weekly_plan]:
            self.layout.addWidget(btn)

        self.layout.addWidget(QtWidgets.QLabel("Output:"))
        self.layout.addWidget(self.output)

        self.setLayout(self.layout)

        # Connect buttons
        self.btn_update_dataset.clicked.connect(self.update_dataset)
        self.btn_engineer_features.clicked.connect(self.engineer_features)
        self.btn_train_model.clicked.connect(self.train_model)
        self.btn_predict_usage.clicked.connect(self.predict_usage)
        self.btn_diet_check.clicked.connect(self.diet_warnings)
        self.btn_cost_estimate.clicked.connect(self.cost_estimate)
        self.btn_weekly_plan.clicked.connect(self.weekly_plan)  # NEW

        self.last_prediction = None

    def update_dataset(self):
        try:
            update_csv()
            self.output.append("✅ Dataset updated from ThingSpeak.")
        except Exception as e:
            self.output.append(f"❌ Error: {str(e)}")

    def engineer_features(self):
        try:
            engineer_features()
            self.output.append("✅ Feature engineering completed.")
        except Exception as e:
            self.output.append(f"❌ Error: {str(e)}")

    def train_model(self):
        try:
            if os.path.exists("grocery_usage_predictor.pkl"):
                os.remove("grocery_usage_predictor.pkl")
            train_model()
            self.output.append("✅ New model trained and saved.")
        except Exception as e:
            self.output.append(f"❌ Error: {str(e)}")

    def predict_usage(self):
        try:
            self.last_prediction = predict_next_day()
            pred = self.last_prediction
            self.output.append("📈 Predicted Next Day Usage:")
            self.output.append(f"  Sugar: {pred['sugar']} kg")
            self.output.append(f"  Rice : {pred['rice']} kg")
            self.output.append(f"  Wheat: {pred['wheat']} kg")
        except Exception as e:
            self.output.append(f"❌ Error: {str(e)}")

    def diet_warnings(self):
        try:
            if not self.last_prediction:
                self.output.append("⚠️ Please run prediction first.")
                return
            warnings = check_diet(self.last_prediction)
            self.output.append("🔍 Diet Warnings:")
            for msg in warnings:
                self.output.append(f"  {msg}")
        except Exception as e:
            self.output.append(f"❌ Error: {str(e)}")

    def cost_estimate(self):
        try:
            if not self.last_prediction:
                self.output.append("⚠️ Please run prediction first.")
                return
            daily, monthly = estimate_cost(self.last_prediction)
            self.output.append(f"💰 Estimated Daily Cost: ₹{daily}")
            self.output.append(f"💰 Estimated Monthly Cost: ₹{monthly}")
        except Exception as e:
            self.output.append(f"❌ Error: {str(e)}")
    
    def weekly_plan(self):
        try:
            plan_df = suggest_weekly_plan()
            self.output.append("📅 Suggested Clean Diet Plan for Next 7 Days:")
            self.output.append(plan_df.to_string(index=True))
        except Exception as e:
            self.output.append(f"❌ Error generating weekly plan: {str(e)}")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = DietAssistantGUI()
    window.show()
    sys.exit(app.exec())
