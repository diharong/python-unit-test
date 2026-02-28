📌 프로젝트 개요

Python과 pytest를 활용하여 간단한 계산 로직에 대한 단위 테스트를 구성함.
예외 상황까지 검증하여 테스트의 신뢰성을 확보하는 데 목적을 두었음.

📌 테스트 대상
```python
add(a, b) : 두 수의 합 반환

divide(a, b) : 두 수의 나눗셈 반환
```


📌 테스트 구성
1️⃣ 정상 케이스 테스트
```python
add(2, 3) == 5

divide(10, 2) == 5
```
기본 동작이 올바르게 수행되는지 검증하였습니다.

2️⃣ 예외 케이스 테스트

divide(10, 0) 실행 시 `ZeroDivisionError` 발생 여부 검증

`pytest.raises`를 활용하여 예외 발생을 명시적으로 테스트하였습니다.

📌 학습 포인트

pytest는 `test_` 접두어 규칙을 통해 테스트를 자동 인식함을 이해

`assert` 기반 검증 구조 학습

실패 케이스를 의도적으로 생성하여 AssertionError 로그 분석

예외 상황까지 테스트해야 안정성이 확보된다는 점을 체감

📌 실행 방법
```bash
pip install pytest
pytest -q
```