# **💻1차 프로젝트 READ ME !** 


### 🙌안녕하세요 team5 '테' 스트를 '토' 할때까지 하는 '녀' 석들 입니다.
---
>테스트를 토할 때 까지 한다고?🤔 너무 비효율적이지 않나? 라고 생각 하실 수 있습니다. 
###  *그러나‼️*
이 프로젝트를 끝마치고 더 이상 테스트를 토할 때 까지 하는 녀석들은 사라지게되었습니다. 물론 그 과정에서 토할 뻔 한 위기가 수차례 있었지만...😎이 프로젝트에는 테토녀들의 성장이 담겨있습니다. 잘 봐주세요!!

---
### 테토녀들의 피땀눈물 link
- [📌 TEST CASE 보러가기](https://www.notion.so/QA-1-AI-Helpy-Agent-2a1424f090a280629c77e468ab2f5441?source=copy_link) ⬅️click!!
- [🤩 TEAM PAGE 보러가기](https://www.notion.so/elice-track/5-2a12bb984257807888dbe6210c9c81ad?source=copy_link) ⬅️click!!


## **📖목차.**
1. 프로젝트 소개
2. 테스트 전략
3. 실행방법
4. Stacks


## **1. 프로젝트 소개**

대상 페이지 :  https://qaproject.elice.io/ai-helpy-chat  ( AI 헬피챗 🤖 )

QA 자동화는 사람이 직접 수행하는 QA 과정을 프로그램이나 스크립트를 이용하여 자동화하는 것입니다.
반복적인 테스트 시나리오를 자동으로 실행함으로써, 더 적은 노력으로 많은 테스트를 빠르고 일관되게 수행할 수 있습니다.

---
### 프로젝트 목표달성 
1. 반복 업무를 감소시켜 효율성을 향상시킵니다. ✅
>##### ➡️ 약 150개의 테스트케이스를 도출했고 selenium을 사용해서 반복적인 테스트는 자동화를 구축했습니다.
2. 추가 결함을 발견합니다.✅
>##### ➡️ 기능명세서에는 K12기능이 기재가 되어있지만 실제 대상 페이지에서는 기능이 존재하지 않는 결함을 발견했습니다.
3. 품질 및 신뢰성을 향상시킵니다.✅
>##### ➡️ 테스트실패를 최소화 하기 위한 코드를 적용하였습니다. 
4. CI/CD를 지원합니다.✅
>##### ➡️ Jenkins와 git을 연결하여 CI/CD를 지원합니다.



---
### 디렉토리 구조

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





## **2. 테스트 전략**
### TC 채번 룰
---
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
### 자동화 선정 기준
우선순위가 높고 자동화가 가능하면서 반복적인 테스트케이스를 먼저 구현하는것을 목표로 하였습니다.
- **우선순위 선정 기준**
    - 🔴상 - 챗봇 서비스의 MVP 기능들
    - 🔵중 - 챗봇 서비스의 부가 기능들
    - 🔘하 - 테스트가 실패해도 치명적 영향이 없는 기능들

---
### 코드 컨벤션
---
- **파일**
    - tests 폴더 내에 바로 생성
   - <s>혹은 도메인별로 폴더 추가 후 내부에 파일 생성</s>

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
...
        assert disabled is not None, \
            format_error("TC-ACCOUNT-003", "공백 입력 시 버튼 활성화 오류", "비활성화", "활성화")
```
- **time.sleep()**
    - 사용을 자제하고 명시적 대기를 사용
- 클래스명은 대문자로 시작하도록 작성
---
### pytest
---

### 🐍 Pytest 사용 이유 / 장점

**간결하고 직관적인 테스트 작성가능**

- 함수 이름만 test_로 시작하면 바로 테스트 인식

- 클래스/메서드 구조 없이도 테스트 가능

**강력한 Fixture 지원**
```
@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    # options.add_argument("--headless")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()
```

- 반복되는 setup/teardown 코드를 깔끔하게 재사용 가능

- 의존성 있는 테스트 환경도 쉽게 구성 가능
  - @pytest.mark.order()로 테스트 순서 지정
     - tc-account-21은 언어 변경을 시도하고 선택한 언어로 변경이 가능한 지를 검증하는 테스트입니다. 이 테스트를 마치고 나면 다른 테스트에 영향을 끼치지 않기 위해 다시 한국어로 초기화를 해야 하는데 @pytest.mark.order()로 언어변경 검증을 진행한다음 초기화 하는 순서를 지정했고 지정된 순서대로 테스트를 진행하면서 다음 테스트에 영향을 끼치지 않게 하였습니다. 또 tc-account-21은 테스트 실패를 하는 경우가 많았어서 테스트를 실패했을 경우 다시 한 번 더 테스트를 진행하게 하는 데코레이션 @pytest.mark.flaky(reruns=1, reruns_delay=2) 을 설정하여 테스트 성공률을 증가시켰습니다.


```
#TC-ACCOUNT-021 선호 언어 선택 기능 검증
@pytest.mark.order(1)
@pytest.mark.flaky(reruns=1, reruns_delay=2) 
def test_account_021_preferlanguage(driver):
    go_to_account_page(driver)
    
    # 선호언어설정 드롭다운 확인
    language = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "div#mui-component-select-locale"))
    )
    language.click() #선호언어설정 드롭다운 클릭
    # 드롭다운 목록에서 입력값(=English) 클릭
    english_option = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "li[data-value='en-US']"))
    )
    english_option.click()
    # 선호언어변경 성공 메세지 나올때까지 대기
    message_element = WebDriverWait(driver, 5).until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, "#notistack-snackbar"))
    )
    assert message_element.is_displayed(),format_error("TC-ACCOINT-21","선호 언어 선택 기능 검증실패","선호언어변경 후 설정이 적용되었다는 메세지가 출력되어야 함","메세지가 출력되지 않음" )
    
#언어 초기화용 코드
@pytest.mark.order(2)    
def test_account_021_languagereset(driver):
    login(driver)
    """프로필 이미지를 클릭해 메뉴 열기"""
    WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "button.MuiAvatar-root.MuiAvatar-circular"))
    ).click()
    # 메뉴가 열릴 때까지 기다림
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "div[data-menu-id='locale_setting']"))
    ).click()                               
    WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable((By.XPATH, "//p[text()='한국어(대한민국)']"))
    ).click()
    driver.refresh()
```


**풍부한 플러그인 생태계**

- pytest-cov, pytest-xdist, pytest-rerunfailures 등

- Allure Report 연동도 쉽게 가능

**표현력 있는 assertion**

- 그냥 assert x == y만 써도 실패 시 자세한 비교 결과 제공

- 별도의 테스트 헬퍼 없이 디버깅 가능

**테스트 선택/파라미터화 용이**

- @pytest.mark.parametrize로 다양한 입력 값 테스트 가능

- 특정 테스트만 선택 실행 가능

**대규모 테스트 환경 지원**

- 병렬 실행(xdist) 가능 → CI/CD 환경에서 시간 절약

- flaky test 자동 재실행(pytest-rerunfailures) 가능





## **3. 실행방법**
pytest
1. `pip install python-dotenv` 설치 !!


## **4. stacks**
#### CI/CD

<img src="https://img.shields.io/badge/jenkins-D24939?style=for-the-badge&logo=jenkins&logoColor=white">

#### Git

<img src="https://img.shields.io/badge/git-F05032?style=for-the-badge&logo=git&logoColor=white">  

#### Language 
<img src="https://img.shields.io/badge/javascript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black">
<img src="https://img.shields.io/badge/selenium-43B02A?style=for-the-badge&logo=selenium&logoColor=white">
<img src="https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white">
<img src="https://img.shields.io/badge/python-3776AB?style=for-the-badge&logo=python&logoColor=white">

#### idle
<img src="https://img.shields.io/badge/vscode-007ACC?style=for-the-badge&logo=visualstudio&logoColor=white">

#### Comunication

<img src="https://img.shields.io/badge/discord-5865F2?style=for-the-badge&logo=discord&logoColor=white">
<img src="https://img.shields.io/badge/notion-000000?style=for-the-badge&logo=notion&logoColor=white">












