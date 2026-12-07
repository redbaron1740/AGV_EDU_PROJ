import pyrealsense2 as rs
import numpy as np
import cv2

color_width = 960
color_height = 540
depth_width = 848   
depth_height = 480

fps_setting = 15


def main():
    pipeline = rs.pipeline()
    config = rs.config()

    config.enable_stream(rs.stream.color, color_width,  color_height, rs.format.bgr8,  fps_setting)
    config.enable_stream(rs.stream.depth, depth_width,  depth_height, rs.format.z16,  fps_setting)
    pipeline.start(config)


    try:
        while True:
            frames = pipeline.wait_for_frames()
            color_frame = frames.get_color_frame()
            depth_frame = frames.get_depth_frame()

            if not color_frame or not depth_frame:
                continue

            frame = np.asanyarray(color_frame.get_data())
            height, width = frame.shape[:2]
            frame = cv2.resize(frame, None, fx=color_width/width, fy=color_height/height)

            cv2.imshow('D435 color stream', frame)
            key = cv2.waitKey(1)
             
            if key & 0xff == ord('q') or key == 27:  # 'q' or ESC to quit
                break

    finally:

            pipeline.stop()
            cv2.destroyAllWindows()

if __name__ == '__main__':
    main()

