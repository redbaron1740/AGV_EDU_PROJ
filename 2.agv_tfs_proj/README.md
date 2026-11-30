# AGV TFS Project (Traffic Sign Following System)

교통 신호 인식 및 제어 시스템입니다.

## 📁 프로젝트 구조

```
2.agv_tfs_proj/
├── agv_tfs_control.py       # 메인 제어 프로그램
├── agv_tfs_lat_control.py   # 횡방향 제어 (조향)
├── agv_tfs_long_control.py  # 종방향 제어 (속도)
├── agv_tfs_display.py       # 디스플레이/모니터링
├── Donkibot_i.py            # AGV 하드웨어 인터페이스
├── templates/               # 웹 인터페이스 템플릿
└── README.md
```

## 🚀 주요 기능

- **교통 신호 인식**: 카메라를 통한 신호 감지
- **횡방향 제어**: PID 기반 조향 제어
- **종방향 제어**: 속도 제어 및 안전거리 유지
- **실시간 모니터링**: 웹 인터페이스를 통한 상태 확인

## 💻 실행 방법

```bash
python agv_tfs_control.py
```

실시간 대시보드는 저장소 루트에서 의존성을 설치한 후 실행합니다.

```bash
python3 -m pip install -r requirements.txt
python3 2.agv_tfs_proj/agv_tfs_display.py
```

AGV 시리얼 장치 `/dev/ttyMCU`가 연결되어 있어야 합니다. 실행 후 브라우저에서
프로그램이 출력하는 주소의 5000번 포트로 접속하세요. 차트와 Socket.IO 클라이언트는
CDN에서 불러오므로 브라우저에 인터넷 연결이 필요합니다.

## 📝 개발 환경

- Python 3.x
- Donkibot AGV 하드웨어
- 카메라 센서

## 📄 라이선스

Educational Use Only
