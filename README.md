# Simple 백엔드 코드

fastapi + pytest + uv 를 사용한
백엔드 샘플코드입니다.


### Clone 이후 프로젝트 실행 준비
```shell
uv sync
```

### 서버실행
```shell
uv run uvicorn app.main:app --reload --app-dir src
```

### pytest 실행
```shell
uv run pytest
```