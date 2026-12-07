# AGV Camera Web Project

Intel RealSense 카메라 기반 실시간 웹 스트리밍 및 오버레이 시스템입니다. AGV(자율주행 로봇)에서 카메라 영상을 웹 브라우저로 원격으로 모니터링하고 제어할 수 있습니다.

## 📋 프로젝트 개요

이 프로젝트는 RealSense D435 깊이 센서를 활용하여 실시간 비디오 스트리밍, 오버레이 처리, AGV 제어 기능을 제공합니다. Flask 기반의 웹 서버를 통해 웹 인터페이스로 카메라 제어 및 모니터링이 가능합니다.

### 주요 특징
- ✅ **실시간 비디오 스트리밍**: RealSense 카메라 RGB 영상 웹 스트리밍
- ✅ **Depth 센서 활용**: 깊이 정보 처리 및 활용
- ✅ **오버레이 기능**: 카메라 영상에 정보 표시 (FPS, 거리 등)
- ✅ **원격 제어**: 웹 인터페이스를 통한 AGV 제어
- ✅ **설정 관리**: JSON 기반 카메라 설정 (해상도, FPS)
- ✅ **다중 모드 지원**: 풀 기능 모드 / 비디오 전용 모드

## 📁 프로젝트 구조

```
3.agv_cam_web_proj/
├── Sever.py                      # 메인 웹 서버 (카메라 + AGV 제어)
├── Sever_only_video.py           # 비디오 스트리밍 테스트용 서버
├── realsense_cam_lib.py          # RealSense 카메라 라이브러리
├── rs_cam_overlay.py             # 카메라 오버레이 처리 모듈
├── rs_cam_test.py                # 카메라 기능 테스트
├── Donkibot_i.py                 # AGV(Donkibot) 하드웨어 인터페이스
├── cam_config.jsonc              # 카메라 설정 파일 (해상도, FPS)
├── templates/
│   └── index.html                # 웹 인터페이스 (대시보드)
├── __pycache__/                  # Python 캐시 디렉토리
├── .vscode/                      # VS Code 설정
├── CODE_ANALYSIS_REPORT.md       # 코드 분석 보고서
└── README.md
```

## 🎯 파일 설명

| 파일명 | 설명 |
|--------|------|
| `Sever.py` | 메인 웹 서버: 카메라 스트리밍 + AGV 제어 기능 포함 |
| `Sever_only_video.py` | 카메라 스트리밍만 담당하는 간단한 서버 |
| `realsense_cam_lib.py` | RealSense 카메라 초기화, 스트리밍, Depth 데이터 처리 라이브러리 |
| `rs_cam_overlay.py` | 카메라 영상에 텍스트, 도형 등의 오버레이 그리기 |
| `rs_cam_test.py` | 카메라 연결 및 기본 기능 테스트 스크립트 |
| `Donkibot_i.py` | AGV(Donkibot) 모터, 센서 제어 인터페이스 |
| `cam_config.jsonc` | 카메라 해상도(res_1~8), FPS 설정 |
| `templates/index.html` | 웹 대시보드 UI (비디오 표시, 제어 버튼) |

## ⚙️ 카메라 설정 (cam_config.jsonc)

```jsonc
{
  // 해상도 선택 (res_1 ~ res_8)
  // res_1: 320x240   | res_2: 424x240   | res_3: 640x360   | res_4: 640x480
  // res_5: 640x480   | res_6: 848x480   | res_7: 960x540   | res_8: 1280x720
  "res_choice": 8,
  
  // FPS 설정 (해상도별 지원값 다름)
  "desired_fps": 30
}
```

**권장 설정**: res_choice: 4 (640x480) 또는 res_choice: 8 (1280x720) with 30 FPS

## 🚀 실행 방법

### 1. 필수 환경 설정

```bash
# Python 3.7 이상 필요
python --version

# 필수 패키지 설치
pip install flask opencv-python pyrealsense2 numpy
```

### 2. 서버 실행

#### 전체 기능 서버 (카메라 + AGV 제어)
```bash
python Sever.py
```
- 웹 브라우저에서 `http://localhost:5000` 접속
- 카메라 영상 + AGV 제어 버튼 사용 가능

#### 비디오 전용 서버
```bash
python Sever_only_video.py
```
- 경량 모드: 카메라 스트리밍만 제공
- 메모리 사용량이 적음

#### 카메라 연결 테스트
```bash
python rs_cam_test.py
```
- 카메라 인식 확인
- 기본 설정 테스트
- Depth 센서 동작 확인

## 📋 시스템 요구사항

| 항목 | 사양 |
|------|------|
| **OS** | Linux (Ubuntu 18.04+) 또는 Windows 10+ |
| **Python** | 3.7 이상 |
| **카메라** | Intel RealSense D435 (또는 호환 모델) |
| **처리기** | 멀티코어 프로세서 권장 |
| **메모리** | 최소 2GB RAM (1080p@30fps 기준) |
| **네트워크** | LAN 연결 권장 |

## 📦 필수 의존성

```
flask              # 웹 서버 프레임워크
opencv-python     # 영상 처리
pyrealsense2      # RealSense 카메라 SDK
numpy             # 수치 계산
```

## 🔧 주요 기능 사용법

### 웹 인터페이스 접속
1. 서버 실행: `python Sever.py`
2. 웹 브라우저 접속: `http://<서버IP>:5000`
3. 실시간 카메라 영상 확인 및 제어

### 카메라 설정 변경
- `cam_config.jsonc` 파일 수정
- 해상도: res_choice 값 변경 (1~8)
- FPS: desired_fps 값 변경
- 서버 재시작하여 적용

### 오버레이 커스터마이징
- `rs_cam_overlay.py` 수정으로 영상에 표시할 정보 커스터마이징 가능
- FPS, 거리 정보, 타임스탐프 등 추가 가능

## 🐛 문제 해결

### 카메라 인식 안 됨
```bash
# RealSense 카메라 연결 확인
python rs_cam_test.py

# USB 권한 설정 (Linux)
sudo usermod -a -G plugdev $USER
```

### 웹 접속 불가
- 방화벽 설정 확인 (포트 5000)
- 로컬 테스트: `http://localhost:5000`
- 원격 접속: `http://<서버IP>:5000`

### 프레임 드롭 / 렉
- 카메라 해상도 낮추기
- FPS 감소 (30 → 15)
- 오버레이 처리 최소화

## 📝 개발 환경

- **Python**: 3.7+
- **웹 프레임워크**: Flask
- **영상 처리**: OpenCV
- **카메라 SDK**: pyrealsense2
- **개발 IDE**: VS Code (권장)

## 📄 라이선스

Educational Use Only

## 📞 지원

이 프로젝트에 관한 문제나 개선 사항은 프로젝트 관리자에게 문의하세요.
