# Open Telco AI: Shared Knowledge & Benchmarking Prototype

이 프로젝트는 통신 표준 규격(3GPP) 정보의 공통 학습과 네트워크 장비 벤더사의 AI 에이전트 성능을 객관적으로 측정하는 **벤치마킹 생태계**를 실현하기 위한 기술 프로토타입입니다.

## 核心 비전 (Core Vision)
1. **공통 학습 (Shared Training)**: 모든 통신사가 파편화된 표준 학습을 하는 대신, 퍼블릭 소스(GSMA, 3GPP)를 기반으로 미리 학습된 공통 데이터셋을 활용하여 효율을 극대화합니다.
2. **상황 기반 대응 (RCA Logic)**: 실제 망에서 발생하는 실시간 로그를 기반으로 근본 원인을 분석(Root Cause Analysis)하는 지능형 에이전트 기능을 제공합니다.
3. **객관적 성능 척도 (Benchmarking)**: 벤더사가 납품하는 AI 에이전트가 통신사 공통 테스트셋에서 몇 점을 받는지 정량적으로 측정하여 성능 지표로 활용합니다.

## 프로젝트 구조
- `main.py`: 전체 흐름을 시연하는 메인 엔진
- `knowledge_base.py`: 3GPP 표준 문서를 기반으로 답변하는 지식 베이스 (RAG)
- `troubleshooter.py`: 장애 로그를 분석하여 원인을 찾는 RCA 에이전트
- `benchmarker.py`: AI 에이전트의 답변을 'Golden Answer'와 비교하여 점수를 매기는 검증기
- `docs/concept_visualization.md`: **비주얼 컨셉 및 아키텍처 설명 자료 (그림 포함)**
- `data/`: 3GPP 표준 문서 스니펫 및 테스트용 네트워크 로그

## 설치 및 실행 방법

### 1. 라이브러리 설치
```bash
pip install -r requirements.txt
```

### 2. 데모 실행
기본적으로 **MOCK 모드**로 실행되어 별도의 OpenAI API 키 없이도 로직 확인이 가능합니다.
```bash
cd telecom_ai_prototype
python3 main.py
```

## 시스템 아키텍처
```mermaid
graph TD
    A[3GPP Public Standards] --> B[Common Dataset - TSpec-LLM]
    B --> C[Knowledge Base - RAG]
    D[Real Network Logs] --> E[Troubleshooter - RCA]
    C & E --> F[AI Agent Response]
    F --> G[Benchmarker - Performance Indicator]
    G --> H[Compliance Score & Leaderboard]
```

## 기술적 포인트
- **RAG (Retrieval-Augmented Generation)**: 대규모 표준 문서를 효율적으로 검색하여 답변에 활용합니다.
- **Match-Rate Scoring**: AI의 답변 내 핵심 기술 용어 및 인과 관계가 정답(Golden Answer)과 얼마나 일치하는지 측정합니다.
- **Vendor-Neutrality**: 특정 장비 제조사에 종속되지 않는 공통의 벤치마킹 데이터셋을 활용합니다.

---
이 프로토타입은 **GSMA Open Telco AI**의 가이드라인과 사용자님의 "공통 학습 및 통합 성능 지표" 아이디어를 구체화하기 위해 작성되었습니다.
