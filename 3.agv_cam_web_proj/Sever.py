# -*- coding: utf-8 -*-
import threading
import time
from flask import Flask, Response, render_template, request, jsonify
from realsense_cam_lib import RealSenseOverlay
from realsense_cam_lib import load_camera_config, get_resolution_from_config, get_fps_from_config
from Donkibot_i import Comm
from Donkibot_i import detect_serial_port

app = Flask(__name__)

last_key = ""
last_key_time = 0
streaming = False
frame_lock = threading.Lock()

# ============================================
# 2️⃣ AGV(로봇) 제어 설정
# ============================================
# 키보드 입력에 따른 모터 속도 (좌바퀴, 우바퀴)
KEY_SPEED_MAP = {
    0: (0,0),
    1: (0,0),   # 키 릴리즈 시 정지 처리
    2: (250,250),   # ↑ 전진
    3: (-250,-250),   # ↓ 후진
    4: (-100,100),   # ← 좌회전
    5: (100,-100)    # → 우회전
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/toggle_stream', methods=['POST'])
def toggle_stream():
    global streaming, last_key
    data = request.get_json()
    streaming = bool(data.get('streaming', False))
    if not streaming:
        last_key = ""
    return jsonify(success=True)

@app.route('/key_event', methods=['POST'])
def key_event():
    global last_key, streaming, last_key_time
    if not streaming:
        return jsonify(success=False)
    
    if agv is None:
        print("[Error] AGV not initialized")
        return jsonify(success=False, error="AGV not connected")
    
    data = request.get_json()
    key = data.get('key', '')
    now = time.time()
    # 0.2초 이내 같은 키는 무시 (debounce)
    if key == last_key and now - last_key_time < 0.1:
        return jsonify(success=True)
    last_key = key
    last_key_time = now

    try: 
        left_speed, right_speed = KEY_SPEED_MAP.get(key,(0,0))
        agv.CLR(left_speed,right_speed)

    except Exception as e:
        print(f'[Error] AGV 제어 실패:{e}')
        return jsonify(success = False)

    return jsonify(success=True)


@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

def generate_frames():
    global streaming, last_key
    while True:
        with frame_lock:
            if not streaming:
                # 스트리밍이 꺼져 있으면 빈 프레임 반환
                time.sleep(0.1)
                continue
            frame = camera.get_frame(last_key)
            if frame:
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

if __name__ == '__main__':

    config = load_camera_config('cam_config.jsonc')
    res = get_resolution_from_config(config)
    fps = get_fps_from_config(config)
    camera = RealSenseOverlay(f'res_{res}',  fps)

    # 시리얼 포트 자동 감지 및 연결
    serial_port = detect_serial_port()
    if serial_port:
        agv = Comm(serial_port, 115200)
    else: #'None'이라면
        print("[ERROR] Failed to initialize AGV: No serial port available")
        agv = None 


    app.run(host='0.0.0.0', port=5000)
