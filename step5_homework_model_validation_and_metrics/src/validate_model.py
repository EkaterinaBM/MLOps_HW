import sys
import json
import yaml


def main():
    with open("params.yaml", "r") as f:
        params = yaml.safe_load(f)

    accuracy_min = params.get("evaluate", {}).get("accuracy_min", 0.7)

    with open("metrics/metrics.json", "r") as f:
        metrics = json.load(f)
    current_accuracy = metrics.get("accuracy", 0.0)

    print(f"Текущая Accuracy: {current_accuracy}, Минимальный порог: {accuracy_min}")

    if current_accuracy < accuracy_min:
        print("Ошибка: Качество модели ниже допустимого порога!")
        sys.exit(1)

    print("Валидация модели успешно прошла!")
    sys.exit(0)

if __name__ == "__main__":
    main()