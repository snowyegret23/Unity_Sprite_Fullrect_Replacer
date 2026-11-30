[English](README.md) | **한국어**

# Unity Sprite FullRect Replacer

Unity Sprite 추출/교체 도구입니다.
본 문서는 **PyInstaller로 빌드된 exe 사용 기준**으로 작성되어 있습니다.

## 주요 기능

1. Sprite 정보 추출(JSON)
2. Sprite 교체 (JSON 기반 / 파일명 기반)
3. Sprite 전체 추출(PNG + JSON)
4. Sprite 일괄 Import(변경분만 반영, 없는 파일은 기본 스킵)
5. 필터 추출
   - 파일명 + PathID 기반(`--ids`, `--id`)
   - 이름 기반(`--names`, `--name-contains`)
6. 교체 모드
   - `fullrect`: FullRect 강제
   - `tightclip`: 이미지 알파 영역 기준 bbox로 타이트 클리핑
   - `tightmesh`: 이미지 알파 외곽선 기반 폴리곤 메쉬로 타이트 클리핑
7. 에셋 스캔
   - 기본적으로 `_Data` 전체 재귀 스캔
   - `.assets` 외 Unity 직렬화 파일 후보도 대상으로 시도(`UnityPy.load` 실패 파일은 자동 스킵)

## 실행 파일 준비

배포판을 받았으면 아래 exe를 바로 실행하시면 됩니다.

- `unity_sprite_fullrect_replacer.exe`
- `unity_sprite_fullrect_replacer_en.exe`
- `UABEA_sprite_json_edit.exe`
- `UABEA_sprite_json_edit_en.exe`

소스에서 직접 빌드하는 경우:

```bash
py -3.12 -m pip install -U pyinstaller UnityPy Pillow opencv-python-headless mapbox-earcut numpy
py -3.12 -m PyInstaller --onefile --name unity_sprite_fullrect_replacer unity_sprite_fullrect_replacer.py
py -3.12 -m PyInstaller --onefile --name unity_sprite_fullrect_replacer_en unity_sprite_fullrect_replacer_en.py
py -3.12 -m PyInstaller --onefile --name UABEA_sprite_json_edit UABEA_sprite_json_edit.py
py -3.12 -m PyInstaller --onefile --name UABEA_sprite_json_edit_en UABEA_sprite_json_edit_en.py
```

빌드 후 exe 위치:

```text
dist\unity_sprite_fullrect_replacer.exe
dist\unity_sprite_fullrect_replacer_en.exe
dist\UABEA_sprite_json_edit.exe
dist\UABEA_sprite_json_edit_en.exe
```

## CLI 레퍼런스 (unity_sprite_fullrect_replacer.exe)

기본 형식:

```bat
unity_sprite_fullrect_replacer.exe [옵션]
```

옵션 목록(추출 / 삽입 / 공통):

### 공통

- `--gamepath PATH`
  - 게임 루트 / `_Data` / 단일 Unity 자산 파일 경로(확장자 무관)
  - 기본값: 없음(미지정 시 실행 중 입력)
- `--mode fullrect|tightclip|tightmesh`
  - 교체 모드 기본값
  - 기본값: `fullrect`
- `--verbose`
  - 콘솔 로그를 `verbose.txt`에도 저장
  - 기본값: `False`

### 추출

- `--parse`
  - Sprite 메타 JSON 추출
  - 기본값: `False`
- `--extract-all`
  - Sprite PNG 전체(또는 필터 대상) 추출 + JSON 생성(옵션)
  - 기본값: `False`
- `--ids IDS` / `--id IDS`
  - 파일명+PathID 필터, 콤마/반복 지정 가능
  - 예: `--ids "sharedassets0.assets:186,sharedassets0.assets:200"`
  - 기본값: 없음
- `--name NAME` / `--names NAME`
  - Sprite 이름 필터 (반복/콤마 지정 가능)
  - 기본값: 없음
- `--name-contains TEXT`
  - Sprite 이름 부분일치 필터 (반복/콤마 지정 가능)
  - 기본값: 없음
- `--output-dir PATH`
  - `--extract-all` PNG 출력 폴더
  - 기본값: `<스크립트폴더>\<게임이름>_sprites`
- `--json-out PATH`
  - `--parse`/`--extract-all` JSON 출력 파일 경로
  - 기본값: `<스크립트폴더>\<게임이름>_sprites.json`

### 삽입

- `--list JSON_FILE`
  - JSON 기반 Sprite 교체
  - 기본값: 없음
- `--replace-dir DIR`
  - JSON 없이 파일명 기준으로 Sprite 교체할 PNG 폴더
  - 기본값: 없음
- `--replace-recursive`
  - `--replace-dir`에서 하위 폴더까지 PNG 탐색
  - 기본값: `False`
- `--skip-missing` / `--no-skip-missing`
  - `Replace_to` 파일 누락 시 스킵 여부
  - 기본값: `--skip-missing`(켜짐)
- `--changed-only` / `--no-changed-only`
  - 실제 변경분만 반영할지 여부
  - 기본값: `--changed-only`(켜짐)
- 주의: `--list`와 `--replace-dir`는 동시에 사용할 수 없습니다.

실행 예시:

1. Sprite 메타 JSON 추출
```bat
unity_sprite_fullrect_replacer.exe --gamepath "D:\Games\Game" --parse
```

2. 전체 Sprite PNG 추출 + JSON 생성
```bat
unity_sprite_fullrect_replacer.exe --gamepath "D:\Games\Game" --extract-all --output-dir ".\sprites_out" --json-out ".\sprites.json"
```

3. 파일명+PathID 필터 추출
```bat
unity_sprite_fullrect_replacer.exe --gamepath "D:\Games\Game_Data\sharedassets0.assets" --extract-all --ids "sharedassets0.assets:186"
```

4. 이름 필터 추출 (`--name` / `--names` 동일)
```bat
unity_sprite_fullrect_replacer.exe --gamepath "D:\Games\Game" --extract-all --name "字 A"
unity_sprite_fullrect_replacer.exe --gamepath "D:\Games\Game" --extract-all --names "字 A"
```

5. JSON 기반 교체 (fullrect)
```bat
unity_sprite_fullrect_replacer.exe --gamepath "D:\Games\Game" --list ".\sprites.json" --mode fullrect
```

6. JSON 기반 교체 (tightclip)
```bat
unity_sprite_fullrect_replacer.exe --gamepath "D:\Games\Game" --list ".\sprites.json" --mode tightclip
```

7. JSON 기반 교체 (tightmesh)
```bat
unity_sprite_fullrect_replacer.exe --gamepath "D:\Games\Game" --list ".\sprites.json" --mode tightmesh
```

8. 파일명 기반 교체 (JSON 없이)
```bat
unity_sprite_fullrect_replacer.exe --gamepath "D:\Games\Game" --replace-dir ".\sprites" --mode fullrect
```

## JSON 형식

`--parse` 또는 `--extract-all`로 생성한 JSON을 수정해서 `--list`에 넣으면 됩니다.
`Replace_to`를 상대경로로 적으면 **exe(또는 스크립트) 위치 기준**으로 해석됩니다.

```json
{
  "sharedassets0.assets|sharedassets0.assets|字 A|Sprite|186": {
    "Type": "Sprite",
    "File": "sharedassets0.assets",
    "assets_name": "sharedassets0.assets",
    "Path_ID": 186,
    "Name": "字 A",
    "TextureRect_X": 125,
    "TextureRect_Y": 369,
    "TextureRect_Width": 468,
    "TextureRect_Height": 696,
    "Mode": "fullrect",
    "Replace_to": "C:\\path\\to\\字 A.sprite.png"
  }
}
```

## UABEA JSON 보정 스크립트 (UABEA_sprite_json_edit.exe / UABEA_sprite_json_edit_en.exe)

`UABEA_sprite_json_edit.exe`(한국어), `UABEA_sprite_json_edit_en.exe`(영어)는 UABEA로 덤프한 Sprite JSON을 모드별로 보정합니다.

역할(모드별):
- `fullrect`
  - `settingsRaw`를 FullRect 비트로 변경
  - (기본) 현재 `textureRect` 유지
  - `--expand-rect` 사용 시 `textureRect`를 `m_Rect`로 확장
  - `textureRectOffset`을 `(0,0)`으로 보정
  - 쿼드 메쉬(4정점)로 보정
- `tightclip` (`--image` 필요)
  - PNG 알파 bbox 기준으로 `textureRect`를 타이트하게 재설정
  - `textureRectOffset`을 `textureRect.xy`로 보정
  - 쿼드 메쉬(4정점)로 보정
- `tightmesh` (`--image` 필요)
  - PNG 알파 기준으로 `textureRect`를 타이트하게 재설정
  - `textureRectOffset`을 `textureRect.xy`로 보정
  - 가능하면 폴리곤 메쉬 재생성(환경 의존), 실패 시 기존 메쉬 유지

동작 규칙:
- **인자 있음**: `<원본이름>.<mode>.json` 파일 생성 (원본 유지)
- **인자 없음**: 현재 폴더(또는 `--dir`)의 JSON 중 `.fullrect/.tightclip/.tightmesh.json` 제외 파일을 직접 수정

CLI 옵션(전체):

- `inputs` (위치 인자, 0개 이상)
  - 지정 시 각 입력 JSON으로부터 `<이름>.<mode>.json` 생성
  - 기본값: 없음
- `--dir PATH`
  - 인자 없을 때 배치 대상 폴더
  - 기본값: 현재 폴더(`.`)
- `--recursive`
  - 인자 없을 때 하위 폴더까지 재귀 탐색
  - 기본값: `False`
- `--mode fullrect|tightclip|tightmesh`
  - 목표 모드
  - 기본값: `fullrect`
- `--image PATH`
  - `tightclip`/`tightmesh`에서 사용할 PNG 이미지
  - `fullrect`에서는 선택 사항
- `--expand-rect`
  - `fullrect`에서 `textureRect`를 `m_Rect`로 확장
  - 기본값: `False` (즉, 기본은 확장 안 함)

예시:

1. 단일 파일 입력 -> `<이름>.fullrect.json` 생성
```bat
UABEA_sprite_json_edit.exe "字 A-sharedassets0.assets.bak_before_sprite_replace-186.json"
```

2. 단일 파일 입력 -> `<이름>.tightclip.json` 생성 (`--image` 필수)
```bat
UABEA_sprite_json_edit.exe --mode tightclip --image "C:\path\to\字 A.sprite.png" "字 A-sharedassets0.assets.bak_before_sprite_replace-186.json"
```

3. 단일 파일 입력 -> `<이름>.tightmesh.json` 생성 (`--image` 필수)
```bat
UABEA_sprite_json_edit.exe --mode tightmesh --image "C:\path\to\字 A.sprite.png" "字 A-sharedassets0.assets.bak_before_sprite_replace-186.json"
```

4. 현재 폴더 일괄 수정 (보정 JSON suffix 제외)
```bat
UABEA_sprite_json_edit.exe
```

5. 특정 폴더 일괄 수정
```bat
UABEA_sprite_json_edit.exe --dir "C:\path\to\json_folder"
```

6. 특정 폴더 재귀 일괄 수정
```bat
UABEA_sprite_json_edit.exe --dir "C:\path\to\json_folder" --recursive
```

## 참고

- `Managed` 폴더는 Sprite 수정 작업에 필요하지 않습니다.
- 입력 경로는 게임 루트 / `_Data` / 단일 Unity 자산 파일(확장자 무관)을 지원합니다.
- `fullrect` 교체 시 `settingsRaw`/메쉬/`textureRectOffset`은 FullRect 규칙으로 보정됩니다.
  (`textureRect`는 기본적으로 JSON 값 유지, 필요 시 `tightclip -> fullrect` 복원 흐름에서 전체 캔버스 기준으로 자동 복원)
- `tightmesh`는 알파 외곽선으로 생성한 폴리곤 메쉬를 `m_VertexData/m_IndexBuffer/m_SubMeshes`에 반영합니다.
  - `tightmesh` 품질 향상을 위해 `opencv-python-headless`, `mapbox-earcut`, `numpy`를 권장합니다.
- `--gamepath`에 게임 루트 또는 `_Data`를 줄 때 `_Data` 전체를 기본 재귀 스캔합니다.
  (`.assets`뿐 아니라 Unity 직렬화 파일 후보를 함께 대상으로 잡고, `UnityPy.load` 실패 파일은 자동 스킵합니다.)
- Texture2D 로드 중 `.resS`가 누락된 항목은 프로그램 전체 중단 대신 해당 항목만 스킵합니다.

## 라이선스

[MIT License](LICENSE)

## Unity와의 관계 및 사용 안내

이 프로젝트는 독립적으로 개발되었으며 Unity Technologies와 제휴 관계가 없고, 후원이나 공식 보증을 받지 않습니다. Unity 및 관련 표장은 Unity Technologies 또는 그 계열사의 상표입니다.

이 소프트웨어는 [프로젝트 라이선스](LICENSE)에 따라 관련 법률이 허용하는 범위에서 보증 없이 있는 그대로 제공됩니다. 사용에 따른 위험은 사용자에게 있으므로 백업본에서 작업하고, 접근하거나 수정할 권한이 있는 콘텐츠에만 사용하세요. 프로젝트 라이선스는 제3자 콘텐츠나 구성요소에 관한 권리를 부여하지 않습니다.
