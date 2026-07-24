# False - использовать видео
# True - использовать веб-камеру
USE_WEBCAM = False

# Индекс камеры (если USE_WEBCAM=True)
CAMERA_ID = 0

# Номер тестового видео
VIDEO_NUMBER = 6

# Путь к видео
VIDEO_PATH = f"videos/test{VIDEO_NUMBER}.mp4"


# Название модели
MODEL_PATH = "yolo11n.pt"

# Минимальная уверенность детекции
CONFIDENCE_THRESHOLD = 0.50

# Класс Person в COCO
PERSON_CLASS_ID = 0


# НАСТРОЙКИ AEB
# Порог предупреждения
WARNING_THRESHOLD = 40

# Порог экстренного торможения
BRAKE_THRESHOLD = 70

# Максимальный Risk Score
MAX_RISK_SCORE = 100


# ВИЗУАЛИЗАЦИЯ

WINDOW_NAME = "AEB AI Prototype"

FONT_SCALE = 0.7

FONT_THICKNESS = 2

BOX_THICKNESS = 2


# ЦВЕТА (BGR)

GREEN = (0, 255, 0)

YELLOW = (0, 255, 255)

RED = (0, 0, 255)

WHITE = (255, 255, 255)

BLACK = (0, 0, 0)

BLUE = (255, 0, 0)


# НАСТРОЙКИ ПРОЕКТА
# Отображение информации
SHOW_FPS = True
SHOW_CONFIDENCE = True
SHOW_RISK = True

# Масштабирование окна
RESIZE_WINDOW = True
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720

# Сохранение обработанного видео
SAVE_OUTPUT_VIDEO = False
OUTPUT_VIDEO = "outputs/result.mp4"
