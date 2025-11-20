# **💻1차 프로젝트 READ ME !** 


### 🙌안녕하세요 team5, '테' 스트를 '토' 할때까지 하는 '녀' 석들 입니다.
---



처음 이 이름을 듣고 다들 이렇게 말합니다.

>“테스트를 토할 때까지 한다고요? 🤔 미친 거 아닌가요?”

네, 우리도 그렇게 생각합니다.  하지만 프로젝트가 끝나고 난 지금,  우리는 더 이상 토하지 않습니다.

왜냐하면,
이제 자동화가 대신 토해주기 때문입니다.  
😎

토할 뻔한 순간도 여러 번 있었지만  그만큼 우리의 성장과 시행착오가 가득 담긴 프로젝트입니다.  
즐겁게 봐주세요!

---
### Notion link
- [📌 TEST CASE 보러가기](https://www.notion.so/QA-1-AI-Helpy-Agent-2a1424f090a280629c77e468ab2f5441?source=copy_link) ⬅️click!!
- [🤩 TEAM PAGE 보러가기](https://www.notion.so/elice-track/5-2a12bb984257807888dbe6210c9c81ad?source=copy_link) ⬅️click!!


## **📖목차.**
1. 프로젝트 소개
2. 테스트 전략
3. 실행방법
4. Stacks


## **1. 프로젝트 소개**

**대상 페이지 :  https://qaproject.elice.io/ai-helpy-chat  ( AI 헬피챗 🤖 )**

AI 헬피챗(HelpyChat)은 사용자의 질문에 실시간으로 응답하는 AI 챗봇 서비스입니다.

이 프로젝트는 HelpyChat을 대상으로 반복되는 테스트 시나리오를
자동으로 실행·검증하는 테스트 자동화 시스템을 구축하는 것을 목표로 합니다.  
수동으로 진행하던 QA 업무를 자동화하여,
더 빠르고 일관된 품질 검사가 가능하도록 개선했습니다.

#### 🗓️프로젝트 기간  

``2025.11.04 ~ 2025.11.20 ``

---
### 🎯프로젝트 목표달성 
1. 반복 업무를 감소시켜 효율성을 향상시킵니다. ✅
>##### ➡️ 약 150개의 테스트 케이스를 도출했고, Selenium 기반 자동화를 구축하여 반복 테스트를 크게 줄였습니다.
2. 추가 결함을 발견합니다.✅
>##### ➡️ 기능명세서에는 존재하는 K12 기능이 실제 페이지에는 없는 오류를 발견했습니다.
3. 품질 및 신뢰성을 향상시킵니다.✅
>##### ➡️ 불안정한 테스트를 줄이기 위해 안정화 코드(flaky, wait 개선 등) 를 적용해 테스트 실패율을 최소화했습니다.
4. CI/CD를 지원합니다.✅
>##### ➡️ Jenkins + Git 연동 파이프라인을 구성해 테스트 실행, 리포트 생성 자동화를 지원합니다.



---
### 📚디렉토리 구조

```
5-HELPY-CHAT/
├─.pytest_cache
├─.vscode
├─reports    # 테스트 실행 후 생성된 보고서 및 로그 저장 디렉토리
│  ├─logs
│  └─screenshots
├─src        # 자동화 프레임워크의 소스 코드
│  ├─config
│  ├─pages  # ⬇️테스트코드에서 사용하는 함수 정의
│  │  ├  account_page.py
│  │  ├  agent_builder_page.py
│  │  ├  agent_chat_page.py
│  │  ├  agent_page.py
│  │  ├  base_page.py     #공통함수(예외처리, 요소찾기, 클릭...) 
│  │  ├  history_page.py
│  │  ├  login_page.py
│  │  ├  my_agent_page.py
│  │  ├  newchat_page.py
│  │  ├  init.py
│  │  └─__pycache__
│  ├─resources    # 테스트 데이터 및 기타 리소스 파일
│  │  ├─assets
│  │  ├─i18n              
│  │  └─testdata
│  ├─utils        # 공통 유틸리티 함수 및 헬퍼 모듈
│  │  └─__pycache__
│  └─__pycache__
├─tests           # 실제 테스트 케이스 구현 디렉토리 (pytest 테스트 코드)
│ ├ conftest.py                   # pytest.fixture설정
│ ├ test_account.py               # tc-account-016~021
│ ├ test_agent_page.py            # tc-agent
│ ├ test_history.py               # tc-history
│ ├ test_language.py              # tc-lang
│ ├ test_login.py                 # 로그인테스트용 code
│ ├ test_my_agent_page.py         # tc-myagent
│ ├ test_newchat.py               # tc-nuwchat
│ ├ test_account_management.py    # tc-account-002~013
│ └─__pycache__
├── requirements.txt     # Python 의존성 패키지 목록 (pip install -r requirements.txt)
├── pytest.ini           # pytest 설정 파일 (테스트 옵션 지정)
├──.gitignore
└── Jenkinsfile          # Jenkins CI/CD 파이프라인 정의 파일
```
### 🔀아키텍처
![화면_캡처_2025-11-18_190943](/uploads/e0a77a635730d6dab01c19d26942a754/화면_캡처_2025-11-18_190943.png)




## **2. 테스트 전략**
### 🔠 TC 채번 룰 

- **TC-대분류-번호-세부번호**
  - 예) TC-MYAGENT-001-1
>TC-대분류-번호-세부번호로 정하게 된 이유!


<details><summary>🅰️click!!
</summary>

  - 문제 1
    - 기존 테스트케이스에서 추가 테스트 작성이 필요할 때
        - 예) 수정버튼만 확인인데, 수정버튼 누른 후 내용까지 확인하는 경우로 나눠야 할 것 같음
  - 해결법
    - 1️⃣추가번호 작성 (TC-myagent-001-1 와 같이)
        - 장점) TC ID 별 흐름과, 비슷한 기능이 비슷한 곳에 위치
    - 2️⃣밑에 추가
        - 장점) 일관성 ( 추가 번호 안 붙고, 일관적으로 관리
- 결정
    - 1️⃣<u>추가번호 작성</u>
</details>

<details><summary>🅱️click!!
</summary>

  - 문제 2
    - 테스트 아이디 통일
   - 해결법
     - 1️⃣TC-대분류-번호
        - 장점) 기존의 방법
        - 단점) TC ID만으로 어떤 테스트인지 모름
      - 2️⃣TC-기능-번호
        - 장점) TC ID만 확인 하면 어떤 TC인지 감이오게 작성 가능
        - 단점)
            - 예를들어 TC-FILEUPLOAD-001 가 있는데,
            `에이전트-마이에이전트-이미지 업로드`
            `에이전트-마이에이전트-knowledge 업로드` 
            도 파일업로드랑 헷갈려서 TCID가 길어질 것 같음

   - 결정
       - 1️⃣<u>TC-대분류-번호</u>
</details>

---
### ⚙️자동화 선정 기준

우선순위가 높고 자동화가 가능하면서 반복적인 테스트케이스를 먼저 구현하는것을 목표로 하였습니다.
- **우선순위 선정 기준**
    - 🔴상 - 챗봇 서비스의 MVP 기능들
    - 🔵중 - 챗봇 서비스의 부가 기능들
    - 🔘하 - 테스트가 실패해도 치명적 영향이 없는 기능들

---
### 🪢코드 컨벤션
- **파일**
    - tests 폴더 내에 바로 생성
```
├─tests           # 실제 테스트 케이스 구현 디렉토리 (pytest 테스트 코드)
│ ├ conftest.py                   # pytest.fixture설정
│ ├ test_account.py               # tc-account-016~021
│ ├ test_agent_page.py            # tc-agent
│ ├      ...
│ ├      ...
```

- **테스트 함수명**
    - 테스트 아이디 추가하기

```
#TC-ACCOUNT-016 계정보안기능(2단계인증)
def test_account_016_security(driver):
```

- **assert 작성법**
    - fail 시 에러메시지 통일
    - 예) ~~예정인데, ~~이다.
    - TC번호, 오류, 예상, 결과
- format_error함수 사용
```
def format_error(tcid: str, message: str, expected, actual):
    return f"{tcid} | {message} | 예상: {expected}, 결과: {actual}"
```
- 실제 사용 예시
```
...       assert disabled is not None, \
          ✨format_error("TC-ACCOUNT-003", "공백 입력 시 버튼 활성화 오류", "비활성화", "활성화")
```
- **time.sleep()**
    - 사용을 자제하고 명시적 대기 WebDriverWait 을 사용
- **클래스명은 대문자로 시작하도록 작성**
---
### 🐍 Pytest 사용 이유 / 장점

**간결하고 직관적인 테스트 작성가능**

- 함수 이름만 test_로 시작하면 바로 테스트 인식

- 클래스/메서드 구조 없이도 테스트 가능

**강력한 Fixture 지원**
```
@pytest.fixture
def driver():
    options = Options()
           ...
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()
```

- 반복되는 setup/teardown 코드를 깔끔하게 재사용 가능

- 의존성 있는 테스트 환경도 쉽게 구성 가능
  - @pytest.mark.order()로 테스트 순서 지정
     - tc-account-21은 언어 변경을 시도하고 선택한 언어로 변경이 가능한 지를 검증하는 테스트입니다. 언어변경 검증을 진행한다음 언어 초기화 하는 순서를 지정하여 다음 테스트에 영향을 끼치지 않게 하였습니다.

>⚠️모든 테스트에 순서를 지정하면 테스트의 독립성을 해치기 때문에 주의해야 합니다.


```
#TC-ACCOUNT-021 선호 언어 선택 기능 검증
✨@pytest.mark.order(1)
@pytest.mark.flaky(reruns=1, reruns_delay=2) 
def test_account_021_preferlanguage(driver):
             ...
#언어 초기화용 코드
✨@pytest.mark.order(2)    
def test_account_021_languagereset(driver):
             ...
```


**풍부한 플러그인 생태계**

- pytest-cov, pytest-xdist, pytest-rerunfailures 등

- <u>Allure Report</u> 연동이 쉽게 가능

**표현력 있는 assertion**

- assert x == y 만 써도 실패 시 자세한 비교 결과 제공
```
# TC-ACCOUNT-011
def test_account_011_invalid_input_phone(driver):
    page = go_to_account_page(driver)
                   ...
  ✨assert current_val == "", format_error(
```

- 별도의 테스트 헬퍼 없이 디버깅 가능

**테스트 선택/파라미터화 용이**

- @pytest.mark.parametrize로 다양한 입력 값 테스트 가능
```
✨@pytest.mark.parametrize(
      "tcid_num, lang_code",
      [
          (4, "en"),
          (5, "ja"),
          (6, "th"),
      ])
```

- 특정 테스트만 선택 실행 가능

**대규모 테스트 환경 지원**

- 병렬 실행(xdist) 가능 → CI/CD 환경에서 시간 절약

- flaky test 자동 재실행(pytest-rerunfailures) 가능

 ```
#TC-ACCOUNT-021 선호 언어 선택 기능 검증
@pytest.mark.order(1)
✨@pytest.mark.flaky(reruns=1, reruns_delay=2)
def test_account_021_preferlanguage(driver):
 ```




## **3. 실행방법**
#### 1. 🪄프로젝트 Clone
```
git clone https://kdt-gitlab.elice.io/qa_track/class_02/qa-project1/team_5/5-helpy-chat.git

cd project
```
#### 2. 🖼️가상환경 생성 및 활성화
- Windows (PowerShell)
```
python -m venv .venv
.\.venv\Scripts\Activate
```
- macOS / Linux
```
python3 -m venv .venv
source .venv/bin/activate
```
#### 3. 🛍️패키지 설치
```
pip install --upgrade pip
pip install -r requirements.txt
```
#### 4. 🔜테스트 실행

- 전체 테스트 실행
```
pytest
```

- 특정 테스트 파일 실행
```
pytest tests/test_테스트파일명.py
```

- 특정 테스트 함수만 실행 1
```
pytest tests/test_newchat.py::test_함수이름
```
- 특정 테스트 함수만 실행 2
```
1.  vscode에서 ctrl + shift + P 입력
2.  Python:테스트 구성(Python:Configure Tests) 클릭
3.  Pytest 클릭
4.  tests 클릭
5.  줄번호 왼쪽 ▶️클릭 -> 단체테스트 실행
```

## **4. stacks**
#### 🔄 CI/CD & 자동화 파이프라인
<img src="https://img.shields.io/badge/jenkins-D24939?style=for-the-badge&logo=jenkins&logoColor=white"> 

#### 🧪 테스트 자동화(Test Automation)
<img src="https://img.shields.io/badge/selenium-43B02A?style=for-the-badge&logo=selenium&logoColor=white">
<img src="https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white"> 

#### 🧩 언어(Language)
<img src="https://img.shields.io/badge/javascript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black">
<img src="https://img.shields.io/badge/python-3776AB?style=for-the-badge&logo=python&logoColor=white"> 

#### 💻 개발 환경(IDE & Tools)
<img src="https://img.shields.io/badge/gitlab-FC6D26?style=for-the-badge&logo=gitlab&logoColor=white">  
<img src="https://img.shields.io/badge/vscode-007ACC?style=for-the-badge&logo=visualstudio&logoColor=white"> 

#### 📃보고서 (Reporting)
<img src="https://img.shields.io/badge/lighthouse-F44B21?style=for-the-badge&logo=lighthouse&logoColor=white"> 
<img src="https://img.shields.io/badge/allurereport-FF1E56?style=for-the-badge&logo=allurereport&logoColor=white">


#### 🗂️ 문서화 & 협업(Collaboration / Documentation)
<img src="https://img.shields.io/badge/discord-5865F2?style=for-the-badge&logo=discord&logoColor=white"> 
<img src="https://img.shields.io/badge/elice track-541BAE?style=for-the-badge&logo=&logoColor=white"> 
<img src="https://img.shields.io/badge/notion-000000?style=for-the-badge&logo=notion&logoColor=white"> 
