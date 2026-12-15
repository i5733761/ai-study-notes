# AI Study Notes

4학년 AI 학부연구생이 공부한 내용을 코드로 확인하는 저장소입니다.
티스토리 AI 스터디 글과 함께 봅니다: https://stere1366.tistory.com/

## Topics

- Gradient descent: `gradient_descent/gradient_descent.py`
  - 손실함수, 학습률, 배치/SGD/미니배치 차이를 코드로 확인
- Overfitting and underfitting (과적합과 과소적합): `overfitting_underfitting/overfitting_underfitting.py`
  - 다항식 차수 1, 3, 9에 따른 train/test MSE 비교

## Run

```bash
python3 -m gradient_descent.gradient_descent
python3 -m overfitting_underfitting.overfitting_underfitting
python3 -m unittest discover -s tests -v
```

실행 결과 (overfitting_underfitting):

```text
degree=1 train_mse=0.2710 test_mse=0.2159
degree=3 train_mse=0.0082 test_mse=0.0086
degree=9 train_mse=0.0000 test_mse=0.0122
```
