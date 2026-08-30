from functools import lru_cache

from app.ml.detector import PersonDetector
from app.services.risk_assessment import RiskAssessment
from app.visualization.visualizer import Visualizer
from app.services.video_processor import VideoProcessor
from app.services.brake_controller import BrakeController

@lru_cache
def get_video_processor():
    detector = PersonDetector()
    risk_system = RiskAssessment()
    visualizer = Visualizer()
    brake_controller = BrakeController()

    return VideoProcessor(
        detector,
        risk_system,
        visualizer,
        brake_controller
    )