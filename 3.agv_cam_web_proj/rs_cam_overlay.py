
import os

import pyrealsense2 as rs
import numpy as np
import cv2
import subprocess
import time
import signal

rs_cam_setting = {
    "res_choice":  {"res_1": {"color_width": 320, "color_height": 240, "depth_width": 424, "depth_height": 240}, 
                    "res_2": {"color_width": 424, "color_height": 240, "depth_width": 424, "depth_height": 240},
                    "res_3": {"color_width": 640, "color_height": 360, "depth_width": 640, "depth_height": 360},
                    "res_4": {"color_width": 640, "color_height": 480, "depth_width": 640, "depth_height": 480},
                    "res_5": {"color_width": 640, "color_height": 480, "depth_width": 848, "depth_height": 480},
                    "res_6": {"color_width": 848, "color_height": 480, "depth_width": 848, "depth_height": 480},
                    "res_7": {"color_width": 960, "color_height": 540, "depth_width": 1280, "depth_height": 720},
                    "res_8": {"color_width": 1280, "color_height": 720, "depth_width": 1280, "depth_height": 720},
                    },  # Default to Color: 640x480, Depth: 640x480
    
    "fps_setting":  30
}

class RealSenseOverlay:
    def __init__(self, res_choice="res_4", fps_setting=rs_cam_setting["fps_setting"]):
        res_choice = rs_cam_setting["res_choice"][res_choice]  # Default to res_4 (640x480)
        self.width = res_choice["color_width"]
        self.height = res_choice["color_height"]
        self.depth_width = res_choice["depth_width"]
        self.depth_height = res_choice["depth_height"]
        self.fps_setting = fps_setting
        # RealSense 파이프라인 및 스트림 설정
        self.pipeline = rs.pipeline()
        cfg=rs.config()
        cfg.enable_stream(rs.stream.color,self.width,self.height, rs.format.bgr8,self.fps_setting)
        cfg.enable_stream(rs.stream.depth,self.depth_width,self.depth_height, rs.format.z16,self.fps_setting)
        self.pipeline.start(cfg)
        
        # FPS 계산용 변수
        self.prev_time=time.time()
        self.frame_count=0
        
        # 우아한 종료 플래그
        self.running = True
        
    def signal_handler(self, signum, frame):
        self.stop()
        exit(0)
        
    def draw_overlay(self,frame,depth,fps):
        # 오버레이 텍스트 준비
        text =f"Res: {self.width}x{self.height}| FPS: {fps:.2f}| Depth: {depth:.2f}m"
        font =cv2.FONT_HERSHEY_SIMPLEX
        scale =0.5
        thickness =1
        # 텍스트 크기 측정
        (text_w,text_h),_=cv2.getTextSize(text,font,scale,thickness)
        margin =10
        padding =5
        # 하단 오른쪽 좌표 계산
        x1 =self.width -margin
        y1 =self.height-margin
        x0 =x1 -(text_w +2 *padding)
        y0 =y1 -(text_h+2 *padding)
        # 배경 박스 (흰색) 그리기
        cv2.rectangle(frame,(x0,y0),(x1,y1),(255,255,255),-1)
        # 텍스트 (빨간색, 얇게) 그리기
        text_org=(x0 +padding, y0 +text_h+padding)
        cv2.putText(frame,text,text_org,font,scale,(0,0,255),thickness)
        
    def start(self):
        # 시스템 신호 핸들러 등록
        signal.signal(signal.SIGINT, self.signal_handler)   # Ctrl+C
        signal.signal(signal.SIGTERM, self.signal_handler)  # 종료 신호
                
        try:
            print('Press "q" to quit the application')
            while self.running:
                frames =self.pipeline.wait_for_frames()
                color_frame=frames.get_color_frame()
                depth_frame=frames.get_depth_frame()
                
                if not color_frame or not depth_frame:
                    continue
                # 컬러 프레임 → NumPy 배열
                frame = np.asanyarray(color_frame.get_data())
                frame = cv2.resize(frame,(self.width,self.height))
                # 중앙 픽셀 깊이(m) 취득
                cx, cy = self.width//2, self.height //2
                depth =depth_frame.get_distance(cx,cy)
                # FPS 계산
                self.frame_count+=1
                now =time.time()
                elapsed = now -self.prev_time
                fps = self.frame_count/elapsed if elapsed >0 else 0
                # 오버레이 그리기
                self.draw_overlay(frame,depth,fps)
                # 화면 표시 및 종료 조건
                cv2.imshow('D435 Stream With Overlay',frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    print("'q' pressed, quitting application")
                    self.running = False
        except Exception as e:
            print(f"Exception occurred: {e}")
        finally:
            self.stop()
            
    def stop(self):
        """우아한 종료: 리소스 정리"""
        print("리소스 정리 중...")
        try:
            self.pipeline.stop()
            cv2.destroyAllWindows()
            print("애플리케이션 종료 완료")
        except Exception as e:
            print(f"종료 중 오류: {e}")
        
def list_resolutions():
    print("Refer to the available resolutions below:")
    print("## 1. Color: 320x240, Depth: 424x240 ##")
    print("## 2. Color: 424x240, Depth: 424x240 ##")
    print("## 3. Color: 640x360, Depth: 640x360 ##")
    print("## 4. Color: 640x480, Depth: 640x480 ##")
    print("## 5. Color: 640x480, Depth: 848x480 ##")
    print("## 6. Color: 848x480, Depth: 848x480 ##")
    print("## 7. Color: 960x540, Depth: 1280x720 ##")
    print("## 8. Color: 1280x720, Depth: 1280x720 ##")
        
if __name__== "__main__":
    
    if os.name == "posix":  # Clear terminal for Unix-like systems
        subprocess.run(["clear"])  # Example command to list files in the current directory
    elif os.name == "nt":
        subprocess.run(["cls"], shell=True)  # Clear the terminal before starting the application
        
    print("Starting RealSense Overlay Application")
    list_resolutions()

    res_choice = int(input("Choose color resolution (1-8): "))
    
    if res_choice == 1:
        desired_fps = int(input("Choose desired FPS(6, 30, 60): "))
        if desired_fps <= 6:
            desired_fps = 6
        elif desired_fps <= 30:
            desired_fps = 30
        elif desired_fps <= 60:
            desired_fps = 60
            
    elif 1 < res_choice and res_choice < 7:
        desired_fps = int(input("Choose desired FPS(6, 15, 30, 60): "))
        if desired_fps <= 6:
            desired_fps = 6
        elif desired_fps <= 15:
            desired_fps = 15
        elif desired_fps <= 30:
            desired_fps = 30
        elif desired_fps <= 60:
            desired_fps = 60
    elif res_choice < 9:
        desired_fps = int(input("Choose desired FPS(6, 15,30): "))
        if desired_fps <= 6:
            desired_fps = 6
        elif desired_fps <= 15:
            desired_fps = 15
        elif desired_fps <= 30:
            desired_fps = 30
    else:
        print("Invalid choice, defaulting to FPS 30")
        desired_fps = 30
    
    app = RealSenseOverlay(f"res_{res_choice}", desired_fps)
    app.start()