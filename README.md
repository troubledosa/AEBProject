# AEB AI Web Application

Web-приложение для прототипирования системы **Automatic Emergency Braking (AEB)** на основе компьютерного зрения.

Система обнаруживает пешеходов на видео или через веб-камеру, оценивает уровень риска столкновения и определяет состояние системы:

* **SAFE** — опасность не обнаружена;
* **WARNING** — обнаружена потенциально опасная ситуация;
* **BRAKE** — высокий риск столкновения, требуется экстренное торможение.

Проект построен на Python, FastAPI, OpenCV и YOLO и упакован в Docker.

---

## Features

* обнаружение пешеходов с помощью YOLO;
* обработка загруженных видео;
* оценка риска столкновения;
* определение состояния AEB;
* визуализация bounding boxes и параметров риска;
* WebSocket-поток с веб-камеры;
* REST API для загрузки и обработки видео;
* web-интерфейс;
* Docker-контейнеризация.

---

## Architecture

Основной pipeline:

```text
Video / Webcam
      ↓
   FastAPI
      ↓
 PersonDetector
      ↓
 RiskAssessment
      ↓
 BrakeController
      ↓
 Visualizer
      ↓
 Processed Video / WebSocket
```

### Main components

**PersonDetector**

Использует YOLO для обнаружения объектов класса `person`.

**RiskAssessment**

Рассчитывает уровень риска на основе параметров обнаруженных объектов и определяет состояние системы.

**BrakeController**

Определяет действие системы в зависимости от уровня риска:

```text
SAFE
  ↓
WARNING
  ↓
BRAKE
```

**Visualizer**

Отображает bounding boxes, confidence, risk score и текущее состояние AEB.

**VideoProcessor**

Объединяет компоненты детекции, оценки риска, управления торможением и визуализации в единый pipeline.


## Technologies

* **Python 3.13**
* **FastAPI**
* **Uvicorn**
* **OpenCV**
* **NumPy**
* **PyTorch**
* **Ultralytics YOLO**
* **HTML / CSS / JavaScript**
* **Docker / Docker Compose**