# -*- coding: utf-8 -*-
import threading
import time
import numpy as np
import cv2
from flask import Flask, Response, render_template_string
from realsense_cam_lib import RealSenseOverlay
from realsense_cam_lib import load_camera_config, get_resolution_from_config, get_fps_from_config


# ============================================
# 🌐 Flask 웹 서버
# ============================================
app = Flask(__name__)

@app.route('/')
def index():
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Video Streaming Program</title>
        <style>
            body { margin: 0; background-color: black; display: flex; justify-content: center; align-items: center; height: 100vh; flex-direction: column; }
            h1 { color: white; margin-bottom: 20px; }
            img { max-width: 90%; border: 4px solid white; border-radius: 8px; }
        </style>
    </head>
    <body>
        <h1>Video Streaming Program</h1>
        <img src="/video_feed">
    </body>
    </html>
    """
    return render_template_string(html)

# ============================================
# 📹 프레임 생성 함수
# ============================================
def generate_frames(hCam, bStreamming):
    """
    카메라에서 계속 프레임을 읽어 JPEG로 인코딩하여 전송합니다.
    
    동작 흐름:
    1. 무한 루프로 프레임을 계속 획득
    2. 스트리밍이 활성화되지 않으면 대기
    3. 카메라에서 프레임을 받으면 JPEG로 압축
    4. 클라이언트에게 스트림 형식으로 전송
    5. 카메라 에러 시 검은색 프레임 대신 전송
    """
    
    global streaming
    height = camera.height
    width = camera.width
    
    while True:
        with frame_lock:
            # 🛑 스트리밍이 비활성화면 대기
            if not bStreamming:
                time.sleep(0.1)
                continue

            # 📷 카메라에서 프레임 획득
            frame = camera.get_frame("")
            
            if frame:
                # ✅ 정상 프레임: JPEG로 인코딩되어 반환
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
            else:
                # ❌ 카메라 오류: 검은색 프레임 대신 표시
                # np.zeros: (높이, 너비, 채널수)
                # (480, 640, 3) = 480x640 크기의 RGB 3채널
                # 모든 값이 0 = 검은색
                black_frame = np.zeros((height, width, 3), dtype=np.uint8)
                _, jpeg = cv2.imencode('.jpg', black_frame)
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + jpeg.tobytes() + b'\r\n')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(camera, streaming),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


# ============================================
# 🚀 메인 실행부
# ============================================
def main():
    # 설정 파일에서 camera 설정 로드
    config = load_camera_config('cam_config.jsonc')
    res = get_resolution_from_config(config)
    fps = get_fps_from_config(config)
    
    global camera, frame_lock, streaming
    camera = RealSenseOverlay(f"res_{res}", fps)  # 로드된 설정으로 카메라 초기화
    frame_lock = threading.Lock()
    streaming = True

    app.run(host='0.0.0.0', port=5000)
    
if __name__ == '__main__':
    main()
