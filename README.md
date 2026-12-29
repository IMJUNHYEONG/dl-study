# Deep Learning Specialization

[강의](https://www.coursera.org/specializations/deep-learning) · 2026.12.28 – 2027.02.28

## 첫 주

- [ ] C1 W1 수강 후 01번 요약 작성
- [ ] C1 W2 수강 후 02번 요약 작성
- [ ] [과제 0 · NumPy 워밍업 실습 안내](src/assignments/00-numpy-warmup/README.md) — 네 문제를 풀고 [보고서](src/assignments/00-numpy-warmup/notes.md)에 결과와 질문 답변 작성
- [ ] [과제 1 · 로지스틱 회귀 실습 안내](src/assignments/01-logistic-regression/README.md) — 기울기 검증과 실험 A–C 수행 후 [보고서](src/assignments/01-logistic-regression/notes.md) 작성
- [ ] 1월 3일까지 GitHub에서 그림과 문서 확인 후 메일 보고

## Windows PowerShell 환경 준비

저장소 최상위 폴더에서 실행한다.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -c "import numpy, matplotlib, sklearn"
```

VS Code에서 위 가상환경의 Python을 선택한다. 과제 00은 NumPy와 Matplotlib만 사용하고 과제 01에서 scikit-learn은 데이터 로딩에만 사용한다. 각 과제의 images 폴더에 그림을 저장하고 보고서에서 상대 경로로 삽입한다.

## 9주 계획



| 주 | 기간 | 강의 | 요약 문서 | 숙제 |
|---|---|---|---|---|
| 1 | 12/28–1/3 | C1 W1–W2 | 01–02 | 과제 00 `00-numpy-warmup`, 과제 01 `01-logistic-regression` |
| 2 | 1/4–1/10 | C1 W3 | 03 | 과제 02 `02-shallow-nn` |
| 3 | 1/11–1/17 | C1 W4 | 04 | 과제 03 `03-deep-nn` |
| 4 | 1/18–1/24 | C2 W1 | 05 | 과제 04 `04-practical` |
| 5 | 1/25–1/31 | C2 W2 | 06 | 과제 05 `05-optimization` |
| 6 | 2/1–2/7 | C2 W3 | 07 | 과제 06 `06-tuning-bn` |
| 7 | 2/8–2/14 (설) | C3 W1–W2, C4 W1 | 08–10 | C3 개념 질문 `07-ml-strategy` |
| 8 | 2/15–2/21 | C4 W2–W4 | 11–13 | C4 개념 질문 `08-cnn` |
| 9 | 2/22–2/28 | C5 W1–W4 (W3–W4 중심) | 14–17 | C5 개념 질문 `09-sequence-models` |


## 강의 요약 · 각 A4 한 장 이내

- [01 · Course 1 Week 1](notes/01-c1-w1.md)
- [02 · Course 1 Week 2](notes/02-c1-w2.md)
- [03 · Course 1 Week 3](notes/03-c1-w3.md)
- [04 · Course 1 Week 4](notes/04-c1-w4.md)
- [05 · Course 2 Week 1](notes/05-c2-w1.md)
- [06 · Course 2 Week 2](notes/06-c2-w2.md)
- [07 · Course 2 Week 3](notes/07-c2-w3.md)
- [08 · Course 3 Week 1](notes/08-c3-w1.md)
- [09 · Course 3 Week 2](notes/09-c3-w2.md)
- [10 · Course 4 Week 1](notes/10-c4-w1.md)
- [11 · Course 4 Week 2](notes/11-c4-w2.md)
- [12 · Course 4 Week 3](notes/12-c4-w3.md)
- [13 · Course 4 Week 4](notes/13-c4-w4.md)
- [14 · Course 5 Week 1](notes/14-c5-w1.md)
- [15 · Course 5 Week 2](notes/15-c5-w2.md)
- [16 · Course 5 Week 3](notes/16-c5-w3.md)
- [17 · Course 5 Week 4](notes/17-c5-w4.md)

## 과제 보고서

- [00-numpy-warmup](src/assignments/00-numpy-warmup/notes.md)
- [01-logistic-regression](src/assignments/01-logistic-regression/notes.md)
- [02-shallow-nn](src/assignments/02-shallow-nn/notes.md)
- [03-deep-nn](src/assignments/03-deep-nn/notes.md)
- [04-practical](src/assignments/04-practical/notes.md)
- [05-optimization](src/assignments/05-optimization/notes.md)
- [06-tuning-bn](src/assignments/06-tuning-bn/notes.md)
- [07-ml-strategy](src/assignments/07-ml-strategy/notes.md)
- [08-cnn](src/assignments/08-cnn/notes.md)
- [09-sequence-models](src/assignments/09-sequence-models/notes.md)

## 개발 환경

| 항목 | 버전 |
|---|---|
| OS | Windows 11 |
| IDE | Visual Studio Code |
| Python | 3.11.9 |
| NumPy | 2.4.6 |
| Matplotlib | 3.11.2 |
| Scikit-learn | 1.9.1 |