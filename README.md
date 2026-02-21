# Simple 백엔드 코드

fastapi + pytest + uv 를 사용한
백엔드 샘플코드입니다.
</br>

### Clone 이후 프로젝트 실행 준비
```shell
uv sync
```

### 서버실행
```shell
uv run uvicorn app.main:app --reload --app-dir src
```

### 실행 후 동작 테스트
백엔드 Response 테스트
```shell
http://127.0.0.1:8000
http://127.0.0.1:8000/items/10?q=kfc
http://127.0.0.1:8000/squre/22
```

문서 보기 
```
http://127.0.0.1:8000/docs
```

### pytest 실행
```shell
uv run pytest
```