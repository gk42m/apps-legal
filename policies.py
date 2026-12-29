"""앱별 개인정보처리방침 원문. 고치면 `python3 build.py`.

쓰는 법: 영어와 한국어는 서로의 요약이 아니라 각각 온전한 문서다. 문장은 짧게, 한국어는 합니다체.
가운뎃점으로 낱말을 늘어놓지 않고, 긴 줄표를 쓰지 않는다(`python3 check.py` 가 본다). 앱 안 메뉴 이름만 앱에 적힌 그대로 옮긴다.
"""

UPDATED = ("December 25, 2026", "2026년 12월 25일")

SET = ("Settings > Privacy & ads", "설정의 ‘개인정보 · 광고’")
CHOICE = ("Settings > Ad privacy choices", "설정의 ‘광고 개인정보 설정’")

ACCOUNT = ("Accounts and servers", "계정과 서버")
STORED = ("Information stored on your device", "기기에 저장되는 정보")
PERM = ("Permissions", "권한")
MAIL = ("Feedback", "의견 보내기")

NO_SERVER = ("The app has no account, and we do not run a server. We do not collect, receive or share your personal information.",
             "이 앱에는 계정이 없으며, 개발자는 서버를 운영하지 않습니다. 개발자는 이용자의 개인정보를 수집하거나 전달받지 않고, 다른 곳에 제공하지도 않습니다.")
SEND_MAIL = ("If you choose Send feedback, your email app opens with a draft that contains the app version, the Android version and your language. Nothing is sent until you send it yourself.",
             "‘의견 보내기’를 누르면 앱 버전, 안드로이드 버전, 언어가 적힌 이메일 초안이 열립니다. 이용자가 직접 보내기 전에는 아무것도 전송되지 않습니다.")
BACKUP = ("If Android backup is turned on, this information may be included in the backup in your own Google account.",
          "안드로이드 백업을 켜 두었다면 이 정보가 이용자 본인의 Google 계정 백업에 포함될 수 있습니다.")


NO_NET = ("The app does not have the internet permission, so it cannot send anything from your phone. It shows no ads and has no in-app purchases.",
          "이 앱은 인터넷 권한이 없어 휴대전화의 정보를 어디에도 보낼 수 없습니다. 광고와 인앱 결제도 없습니다.")

NO_ACCOUNT = ("The game has no account, and we do not run a server. We do not ask for your name or email address.",
              "이 게임에는 계정이 없으며, 개발자는 서버를 운영하지 않습니다. 이름이나 이메일 주소를 묻지 않습니다.")
STATS = ("Usage statistics and crash reports", "사용 통계와 오류 보고")
GAME_STATS = [
    ("To find where the game is too hard or stops working, the game uses Google Analytics for Firebase and Firebase Crashlytics. They process how you play (such as how long a run lasted, what you chose and whether you watched an ad), a random ID for this installation, the device model, the Android version, the country estimated from the IP address and, if the game crashes, a crash report.",
     "어디가 너무 어려운지, 어디에서 멈추는지 찾기 위해 Google의 Firebase Analytics와 Firebase Crashlytics를 사용합니다. 한 판이 얼마나 이어졌는지, 무엇을 골랐는지, 광고를 보았는지 같은 게임 이용 기록과 이 설치에 붙는 임의의 번호, 기기 모델, 안드로이드 버전, IP 주소로 추정한 국가를 처리하며, 게임이 비정상 종료되면 오류 보고도 처리합니다."),
    ("These are turned off in the European Economic Area, the United Kingdom and other places where consent is required. For how Google handles this data, see https://firebase.google.com/support/privacy",
     "유럽경제지역과 영국 등 동의가 필요한 지역에서는 이 기능을 켜지 않습니다. Google의 정보 처리 방식은 https://firebase.google.com/support/privacy 에서 확인할 수 있습니다."),
]


RANK = ("Leaderboards and sharing", "순위표와 공유")
RANK_TXT = [
    ("The game can show a leaderboard through Google Play Games Services. It does nothing until you press the leaderboard button. If you then sign in, your score and your Play Games name and picture are stored by Google and can be seen by other players. After that, new best scores are sent automatically. You can hide your profile or delete your Play Games data in the settings of the Google Play Games app or your Google account. We do not receive your email address.",
     "게임은 Google Play 게임즈 서비스를 이용해 순위표를 보여 줄 수 있습니다. 이용자가 순위 단추를 누르기 전에는 아무것도 하지 않습니다. 단추를 눌러 로그인하면 점수와 Play 게임즈 이름, 사진이 Google에 저장되고 다른 이용자에게 보일 수 있습니다. 그 뒤로는 새 최고 기록이 자동으로 전송됩니다. 프로필을 숨기거나 Play 게임즈 데이터를 삭제하려면 Google Play 게임즈 앱의 설정이나 Google 계정에서 할 수 있습니다. 개발자는 이용자의 이메일 주소를 전달받지 않습니다."),
    ("If you press Share, the game makes a picture of the result screen and opens the share menu of your device. You choose where to send it, and we do not receive it.",
     "‘공유’를 누르면 게임이 결과 화면을 그림으로 만들고 기기의 공유 창을 엽니다. 어디로 보낼지는 이용자가 고르며, 개발자는 이 그림을 전달받지 않습니다."),
]


def S(title, *paras):
    return title, paras


ADS = ("Advertising", "광고")

APPS = {
    "baby_sleep_shhh": dict(
        name=("Baby Sleep Sounds: White Noise", "쉬쉬"), ads=("shows a banner ad", "배너 광고를 표시합니다", SET),
        body=[S(ACCOUNT, NO_SERVER),
              S(STORED, ("The last sound you played, the volume, the timer and the theme you chose are stored on your device. They are deleted when you uninstall the app.",
                         "마지막으로 재생한 소리, 음량, 타이머, 화면 테마는 이용자의 기기에 저장됩니다. 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(PERM, ("The app uses the notification permission to show playback controls while a sound is playing. It does not ask for access to your location, camera, microphone, contacts or files.",
                       "앱은 소리를 재생하는 동안 재생 단추를 보여 주기 위해 알림 권한을 사용합니다. 위치, 카메라, 마이크, 연락처, 파일 접근 권한은 요청하지 않습니다.")),
              S(MAIL, SEND_MAIL)]),
    "dolimpan": dict(
        name=("Spin the Wheel: Decide & Pick", "돌림판"), ads=("shows a banner ad", "배너 광고를 표시합니다", SET),
        body=[S(ACCOUNT, NO_SERVER),
              S(STORED, ("The wheels you create, your results and your settings are stored on your device. They are deleted when you uninstall the app.",
                         "만든 돌림판, 결과 기록, 설정은 이용자의 기기에 저장됩니다. 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "seomyeong": dict(
        name=("Signature Maker: Sign & Save", "서명 만들기"), ads=("shows a banner ad", "배너 광고를 표시합니다", ("Menu > Privacy & ads", "메뉴의 ‘개인정보 · 광고’")),
        body=[S(ACCOUNT, NO_SERVER),
              S(STORED, ("Signatures you draw or type, photos you pick and images you create are processed and stored on your device. They are deleted when you delete them in the app or uninstall the app.",
                         "그리거나 입력한 서명, 고른 사진, 만든 이미지는 이용자의 기기 안에서 처리되고 저장됩니다. 앱에서 지우거나 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(("Photos", "사진"), ("When you sign a photo, you choose it in the system photo picker. The app can read only the photo you choose, and does not upload it.",
                                    "사진에 서명할 때는 시스템 사진 선택 화면에서 사진을 고릅니다. 앱은 이용자가 고른 사진만 읽을 수 있으며, 사진을 업로드하지 않습니다.")),
              S(("Sharing and saving", "공유와 저장"), ("Apart from that backup, your signature leaves the app only when you share it with an app you choose or save it to your gallery.",
                                                    "백업을 제외하면, 서명은 이용자가 고른 앱으로 공유하거나 갤러리에 저장할 때만 앱 밖으로 나갑니다.")),
              S(MAIL, SEND_MAIL)]),
    "gakdo": dict(
        name=("Bubble Level & Protractor", "수평계 각도기"), ads=("shows a banner ad", "배너 광고를 표시합니다", SET),
        body=[S(ACCOUNT, NO_SERVER),
              S(STORED, ("The app uses the motion sensors to measure angles. Calibration values and settings are stored on your device and are deleted when you uninstall the app.",
                         "앱은 각도를 재기 위해 움직임 센서를 사용합니다. 보정값과 설정은 이용자의 기기에 저장되며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(PERM, ("The app does not ask for access to your location, camera, microphone, contacts or files.",
                       "앱은 위치, 카메라, 마이크, 연락처, 파일 접근 권한을 요청하지 않습니다.")),
              S(MAIL, SEND_MAIL)]),
    "joyul": dict(
        name=("Guitar Tuner & Metronome", "기타 튜너"), ads=("shows a banner ad", "배너 광고를 표시합니다", SET, ("The advertising SDK does not receive microphone audio.", "광고 SDK에는 마이크 소리가 전달되지 않습니다.")),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Microphone", "마이크"), ("The app asks for microphone access so that the tuner can hear your instrument. It listens only while the Tuner tab is open.",
                                          "앱은 튜너가 악기 소리를 들을 수 있도록 마이크 권한을 요청합니다. 튜너 탭이 열려 있는 동안에만 소리를 듣습니다."),
                ("The sound is analyzed in memory on your device to find the pitch. It is not recorded, stored or sent anywhere.",
                 "소리는 음높이를 찾기 위해 기기의 메모리에서만 분석합니다. 녹음하거나 저장하지 않으며, 어디로도 전송하지 않습니다."),
                ("You can turn off microphone access in your device settings at any time. The metronome will keep working.",
                 "마이크 권한은 기기 설정에서 언제든지 끌 수 있습니다. 권한을 꺼도 메트로놈은 계속 사용할 수 있습니다.")),
              S(STORED, ("Your settings, such as vibration, tempo and time signature, are stored on your device. They are deleted when you uninstall the app.",
                         "진동, 빠르기, 박자표 등의 설정은 이용자의 기기에 저장됩니다. 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "haegil": dict(
        name=("Sun Compass: Sun & Shadow", "해길 나침반"), ads=("shows a banner ad", "배너 광고를 표시합니다", SET),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Location", "위치"), ("If you allow it, the app reads your location once while it is open. It uses the location to work out the positions of the sun and moon and the magnetic declination.",
                                      "이용자가 허용하면 앱이 열려 있는 동안 위치를 한 번 읽습니다. 위치는 해와 달의 방향, 자기 편각을 계산하는 데 사용합니다."),
                ("The app does not send your location anywhere and does not read it in the background. If you do not want to allow access, you can enter the latitude and longitude yourself.",
                 "앱은 위치를 어디로도 전송하지 않으며, 백그라운드에서 읽지 않습니다. 권한을 허용하지 않아도 위도와 경도를 직접 입력해 사용할 수 있습니다.")),
              S(STORED, ("The last location, locations you enter and your settings are stored on your device. They are deleted when you uninstall the app. Compass and motion sensor readings are not stored.",
                         "마지막 위치, 직접 입력한 위치, 설정은 이용자의 기기에 저장됩니다. 앱을 삭제하면 함께 삭제됩니다. 나침반과 움직임 센서의 값은 저장하지 않습니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "teolgi": dict(
        name=("Speaker Cleaner: Water Eject", "스피커 물 빼기"), ads=("shows a banner ad", "배너 광고를 표시합니다", SET),
        body=[S(ACCOUNT, NO_SERVER),
              S(STORED, ("Your settings are stored on your device and are deleted when you uninstall the app. The app plays sound and vibration. It does not record or listen.",
                         "설정은 이용자의 기기에 저장되며, 앱을 삭제하면 함께 삭제됩니다. 앱은 소리와 진동을 낼 뿐, 녹음하거나 소리를 듣지 않습니다."), BACKUP),
              S(PERM, ("The app uses the vibration permission, and the audio settings permission to play sound through the earpiece when you choose it.",
                       "앱은 진동 권한과, 이용자가 수화부 재생을 선택했을 때 필요한 오디오 설정 변경 권한을 사용합니다."),
                ("It checks which audio devices are connected so that it does not play while headphones are in use. This information does not leave your device.",
                 "이어폰이 연결된 상태에서 소리가 나지 않도록 연결된 오디오 기기를 확인합니다. 이 정보는 기기 밖으로 나가지 않습니다.")),
              S(MAIL, SEND_MAIL)]),
    "ullim": dict(
        name=("Sound Meter: Noise Log", "소음계 울림"), ads=("shows a banner ad", "배너 광고를 표시합니다", SET, ("The advertising SDK does not receive microphone audio or your noise log.", "광고 SDK에는 마이크 소리와 소음 기록이 전달되지 않습니다.")),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Microphone", "마이크"), ("The app uses the microphone only to measure how loud your surroundings are. The sound is turned into decibel values in memory on your device. It is not recorded, stored or sent anywhere.",
                                          "앱은 주변 소리의 크기를 재는 데에만 마이크를 사용합니다. 소리는 기기의 메모리에서 바로 데시벨 값으로 바뀝니다. 녹음하거나 저장하지 않으며, 어디로도 전송하지 않습니다."),
                ("The microphone is on only while the app is open on the screen.", "마이크는 앱이 화면에 열려 있는 동안에만 켜집니다.")),
              S(STORED, ("The times and levels of noise above your limit, the sound tags you add and your settings are stored on your device. They are deleted when you clear the app's data or uninstall the app.",
                         "기준을 넘은 소음의 시각과 크기, 이용자가 붙인 소리 종류, 설정은 이용자의 기기에 저장됩니다. 앱 데이터를 지우거나 앱을 삭제하면 함께 삭제됩니다."), BACKUP,
                ("If you copy the log, the text goes to your clipboard. It leaves your device only if you paste and send it.",
                 "기록을 복사하면 글이 클립보드에 들어갑니다. 이용자가 붙여 넣어 보낼 때만 기기 밖으로 나갑니다.")),
              S(MAIL, SEND_MAIL)]),
    "hosu": dict(
        name=("Ring Sizer: Measure Ring Size", "반지 호수 재기"), ads=("shows a banner ad", "배너 광고를 표시합니다", SET),
        body=[S(ACCOUNT, NO_SERVER),
              S(STORED, ("Your screen calibration, settings and saved ring sizes, including names and notes, are stored on your device. They are deleted when you uninstall the app.",
                         "화면 보정값, 설정, 저장한 반지 호수와 거기에 적은 이름과 메모는 이용자의 기기에 저장됩니다. 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(PERM, ("The app does not ask for access to your camera, location, microphone, contacts or files.",
                       "앱은 카메라, 위치, 마이크, 연락처, 파일 접근 권한을 요청하지 않습니다.")),
              S(("Sharing and feedback", "공유와 의견 보내기"), ("If you share a size, the text goes to the app you choose.", "호수를 공유하면 이용자가 고른 앱으로 글이 전달됩니다."), SEND_MAIL)]),
    "byeotjari": dict(
        name=("Light Spot: Lux Meter & Plants", "볕자리"), ads=("shows a banner ad", "배너 광고를 표시합니다", SET),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Light sensor", "조도 센서"), ("The app reads the light sensor only while it is open on the screen. The readings are not sent anywhere.",
                                              "앱은 화면에 열려 있는 동안에만 조도 센서를 읽습니다. 측정값은 어디로도 전송하지 않습니다.")),
              S(STORED, ("Your settings and saved spots, including their names and readings, are stored on your device. They are deleted when you uninstall the app.",
                         "설정과 저장한 자리의 이름, 측정값은 이용자의 기기에 저장됩니다. 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(PERM, ("The app does not ask for access to your camera, location, microphone, contacts or files.",
                       "앱은 카메라, 위치, 마이크, 연락처, 파일 접근 권한을 요청하지 않습니다.")),
              S(MAIL, SEND_MAIL)]),
    "oreum": dict(
        name=("Floors Up: Altimeter Barometer", "오름"), ads=("shows a banner ad", "배너 광고를 표시합니다", SET, ("Your pressure readings and climbs are not passed to the advertising SDK.", "광고 SDK에는 기압 측정값과 오르기 기록이 전달되지 않습니다.")),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Pressure sensor", "기압 센서"), ("The app reads the pressure sensor while it is open on the screen.", "앱은 화면에 열려 있는 동안 기압 센서를 읽습니다."),
                ("To show the weather trend, it also takes one reading in the background about every 15 minutes, including after the phone restarts. Readings older than 72 hours are deleted.",
                 "날씨 추세를 보여 주기 위해 백그라운드에서도 약 15분마다 한 번씩 측정합니다. 휴대전화를 다시 시작한 뒤에도 측정은 이어집니다. 72시간이 지난 값은 삭제합니다.")),
              S(STORED, ("Pressure readings, the climbs you finish and your settings are stored only on your device. They are not included in Android cloud backup and are deleted when you uninstall the app.",
                         "기압 측정값, 완료한 오르기 기록, 설정은 이용자의 기기에만 저장됩니다. 안드로이드 클라우드 백업에는 포함되지 않으며, 앱을 삭제하면 함께 삭제됩니다.")),
              S(PERM, ("The app does not ask for access to your location, camera, microphone, contacts or files.",
                       "앱은 위치, 카메라, 마이크, 연락처, 파일 접근 권한을 요청하지 않습니다.")),
              S(MAIL, SEND_MAIL)]),
    "pixlogic": dict(
        name=("Papercraft Nonogram: Daily", "매일 그림 로직"), game=True,
        ads=("shows rewarded ads only when you choose to watch one, for example to get a hint or keep a streak. There are no banner or interstitial ads. The game shows these ads",
             "보상형 광고만 표시합니다. 힌트를 받거나 연속 기록을 지키려고 이용자가 직접 선택했을 때만 나오며, 배너 광고와 전면 광고는 없습니다", ("Settings > Ad privacy choices", "설정의 ‘광고 개인정보 선택’")),
        body=[S(ACCOUNT, NO_SERVER),
              S(STORED, ("Your progress and settings are stored on your device and are deleted when you uninstall the game.", "진행 기록과 설정은 이용자의 기기에 저장되며, 게임을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(("Purchases", "결제"), ("There are no in-app purchases.", "인앱 결제는 없습니다.")),
              S(MAIL, SEND_MAIL)]),
    "nagado": dict(
        name=("산책 날씨 (Walk Weather)", "산책 날씨"), ko_first=True, updated=("December 27, 2026", "2026년 12월 27일"), ads=("shows a banner ad", "배너 광고를 표시합니다", SET, ("The location read by the app is not passed to the advertising SDK.", "앱이 읽은 위치는 광고 SDK에 전달되지 않습니다.")),
        body=[S(ACCOUNT, ("The app has no account. We do not collect your personal information or store it on a server.", "이 앱에는 계정이 없습니다. 개발자는 이용자의 개인정보를 수집하거나 서버에 저장하지 않습니다.")),
              S(("Location", "위치"), ("The app asks for location permission only when you turn on Current location. It requests precise location so that it can pick the right district near a boundary, and it also works if you allow only approximate location. The coordinates are used on your device to find your district, the nearest monitoring station and playgrounds, and are not sent anywhere.",
                                      "앱은 이용자가 ‘현재 위치’를 켤 때만 위치 권한을 요청합니다. 시군구 경계 가까이에서도 맞는 지역을 고르기 위해 정확한 위치를 요청하며, 대략적인 위치만 허용해도 사용할 수 있습니다. 좌표는 현재 있는 시군구와 가까운 측정소, 놀이터를 찾기 위해 기기 안에서만 사용하며, 기기 밖으로 전송하지 않습니다."),
                ("The app does not read your location when it is not in use. You can use every feature by choosing a district yourself.",
                 "앱을 사용하지 않을 때는 위치를 읽지 않습니다. 권한을 허용하지 않아도 지역을 직접 골라 모든 기능을 사용할 수 있습니다.")),
              S(("Weather data", "날씨 자료"), ("The app downloads the data file for your district from GitHub Pages, a service of GitHub, Inc. The request contains the district code and, as with any website, your IP address. GitHub handles this information under its own policy: https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement",
                                              "앱은 선택한 시군구의 자료 파일을 GitHub, Inc.의 GitHub Pages에서 내려받습니다. 이때 시군구 번호와 이용자의 IP 주소가 GitHub에 전달되며, GitHub는 자체 정책에 따라 이를 처리합니다: https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement"),
                ("We do not receive these records.", "개발자는 이 기록을 받지 않습니다.")),
              S(STORED, ("Saved places and their names, the last location, notification settings and downloaded weather data are stored on your device. They are deleted when you uninstall the app.",
                         "저장한 지역과 이름, 마지막 위치, 알림 설정, 내려받은 날씨 자료는 이용자의 기기에 저장됩니다. 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(("Notifications", "알림"), ("Morning notifications are scheduled on your device, and only if you turn them on.", "아침 알림은 이용자가 켰을 때만 기기 안에서 예약됩니다.")),
              S(MAIL, SEND_MAIL),
              S(("Data sources", "자료 출처"), ("The app uses public data from the Korea Meteorological Administration, AirKorea of the Korea Environment Corporation and the Ministry of the Interior and Safety. It does not represent any government agency.",
                                              "앱은 기상청, 한국환경공단 에어코리아, 행정안전부의 공공데이터를 사용합니다. 이 앱은 정부 기관을 대표하지 않습니다."))]),
    "jejari": dict(
        name=("Overlap: Before & After Camera", "겹쳐찍기"), ads=("shows a banner ad on its home screen", "첫 화면에 배너 광고를 표시합니다", CHOICE, ("Your photos are not passed to the advertising SDK.", "광고 SDK에는 사진이 전달되지 않습니다.")),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Camera", "카메라"), ("The app uses the camera only while the camera screen is open. It shows the preview, compares it with your last photo, and takes a photo when you tap the shutter or when the two line up.",
                                     "앱은 촬영 화면이 열려 있는 동안에만 카메라를 사용합니다. 화면을 보여 주고 지난 사진과 비교하며, 셔터를 누르거나 두 사진이 겹쳤을 때 사진을 찍습니다."),
                ("The comparison is done on your device. The app does not use face recognition.", "비교는 기기 안에서 이루어집니다. 얼굴 인식은 사용하지 않습니다.")),
              S(("Photos", "사진"), ("Photos you take are saved to your phone's gallery. The app keeps smaller copies for comparing. It does not upload your photos.",
                                    "찍은 사진은 휴대전화의 갤러리에 저장됩니다. 앱에는 비교에 쓰는 작은 사본이 저장됩니다. 앱은 사진을 업로드하지 않습니다."),
                ("When you add an existing photo, you choose it in the system photo picker, and the app can read only the photos you choose. When you share, the photo or video goes to the app you pick.",
                 "이미 있는 사진을 추가할 때는 시스템 사진 선택 화면을 사용하며, 앱은 이용자가 고른 사진만 읽을 수 있습니다. 공유할 때는 이용자가 고른 앱으로 사진이나 영상이 전달됩니다.")),
              S(STORED, ("The copies, names, dates and reminders are stored only on your device and are deleted when you uninstall the app. Photos in your gallery are not deleted.",
                         "비교용 사본과 이름, 날짜, 알림은 이용자의 기기에만 저장되며, 앱을 삭제하면 함께 삭제됩니다. 갤러리에 있는 사진은 삭제되지 않습니다.")),
              S(("Notifications", "알림"), ("Reminders are scheduled on your device, and only if you turn them on.", "다시 찍을 때를 알려 주는 알림은 이용자가 켰을 때만 기기 안에서 예약됩니다.")),
              S(MAIL, SEND_MAIL)]),
    "keuge": dict(
        name=("Fit to Read", "큰글씨 돋보기"), ads=("shows a banner ad below the end of the enlarged text", "크게 보여 준 글이 끝난 아래쪽에 배너 광고를 표시합니다", CHOICE, ("Your photos and the text in them are not passed to the advertising SDK.", "광고 SDK에는 사진과 사진 속 글이 전달되지 않습니다.")),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Camera and photos", "카메라와 사진"), ("The app uses the camera only while the camera screen is open. It takes a photo when you tap Enlarge or press a volume button.",
                                                       "앱은 카메라 화면이 열려 있는 동안에만 카메라를 사용합니다. 크게 보기를 누르거나 음량 단추를 누르면 사진을 찍습니다."),
                ("The photo is kept in temporary storage while you read it and is deleted when you close it. It is not saved to your gallery and is not uploaded.",
                 "찍은 사진은 글을 보는 동안에만 임시로 보관하고 화면을 닫으면 삭제합니다. 갤러리에 저장하거나 업로드하지 않습니다."),
                ("When you use an existing photo, you choose it in the system photo picker, and the app can read only that photo.",
                 "이미 있는 사진을 쓸 때는 시스템 사진 선택 화면을 사용하며, 앱은 이용자가 고른 사진만 읽을 수 있습니다.")),
              S(("Finding text", "글씨 찾기"), ("Text is found on your device with Google ML Kit. Your photos and the text in them are not sent to Google. ML Kit may send Google technical information such as the device model, app version and performance. See https://developers.google.com/ml-kit/terms",
                                           "사진 속 글씨는 Google ML Kit을 이용해 기기 안에서 찾습니다. 사진과 글은 Google로 전송되지 않습니다. ML Kit은 기기 모델, 앱 버전, 성능 같은 기술 정보를 Google에 보낼 수 있습니다. 자세한 내용은 https://developers.google.com/ml-kit/terms 에서 확인할 수 있습니다.")),
              S(("Reading aloud", "소리로 듣기"), ("Listen uses the speech engine installed on your phone. The app picks a voice that works offline when one is available. If only an online voice is installed, that engine may send the text to its provider.",
                                              "듣기는 휴대전화에 설치된 음성 엔진을 사용합니다. 인터넷 없이 쓸 수 있는 목소리가 있으면 그 목소리를 고릅니다. 온라인 목소리만 설치되어 있으면 음성 엔진이 글을 제공 업체로 보낼 수 있습니다.")),
              S(STORED, ("Only your letter size, background and reading speed are stored.", "글씨 크기와 바탕, 읽는 빠르기만 저장합니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "yeolssik": dict(
        name=("Rows of Ten", "사진 개수 세기"), ads=("shows a banner ad at the bottom of the results screen", "개수를 보여 주는 화면의 맨 아래에 배너 광고를 표시합니다", CHOICE, ("Your photos and counts are not passed to the advertising SDK.", "광고 SDK에는 사진과 센 개수가 전달되지 않습니다.")),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Camera and photos", "카메라와 사진"), ("The app uses the camera only while the camera screen is open. It takes a photo when you tap Take photo or press a volume button.",
                                                       "앱은 카메라 화면이 열려 있는 동안에만 카메라를 사용합니다. 찍기를 누르거나 음량 단추를 누르면 사진을 찍습니다."),
                ("The photo is kept in temporary storage while you count and is deleted when you close it. It is not saved to your gallery and is not uploaded.",
                 "찍은 사진은 개수를 세는 동안에만 임시로 보관하고 화면을 닫으면 삭제합니다. 갤러리에 저장하거나 업로드하지 않습니다."),
                ("When you use an existing photo, you choose it in the system photo picker, and the app can read only that photo.",
                 "이미 있는 사진을 쓸 때는 시스템 사진 선택 화면을 사용하며, 앱은 이용자가 고른 사진만 읽을 수 있습니다.")),
              S(("Counting", "개수 세기"), ("Counting happens entirely on your device. The app does not send your photos or counts anywhere.",
                                         "개수를 세는 일은 모두 이용자의 기기 안에서 이루어집니다. 사진과 센 개수를 어디에도 보내지 않습니다.")),
              S(STORED, ("The app does not store your counts.", "센 개수는 저장하지 않습니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "hwakseong": dict(
        name=("Holler", "확성기"), ads=("shows one banner ad at the bottom of the screen", "화면 맨 아래에 배너 광고 하나를 표시합니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("What you say is not passed to the advertising SDK.", "광고 SDK에는 말한 소리가 전달되지 않습니다.")), updated=("December 28, 2026", "2026년 12월 28일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Microphone", "마이크"), ("The app listens only while you hold the circle. What you say is kept in memory so it can be played back, is never saved to a file, and is gone when you say something new or close the app.",
                                         "앱은 동그라미를 누르고 있는 동안에만 마이크로 소리를 듣습니다. 말한 소리는 다시 울리기 위해 메모리에만 두고 파일로 저장하지 않으며, 새로 말하거나 앱을 닫으면 사라집니다."),
                ("Your voice is not sent anywhere.", "말한 소리를 어디에도 보내지 않습니다.")),
              S(STORED, ("While it plays, the app remembers your previous volume so it can be put back. Nothing else is stored.",
                         "울리는 동안 원래 소리 크기를 기억했다가 되돌립니다. 그 밖에 저장하는 것은 없습니다.")),
              S(MAIL, SEND_MAIL)]),
    "chotbul": dict(
        name=("Blow Out", "생일 촛불"), ads=("shows one banner ad at the bottom of the screen where you choose the age. No ad is shown while the candles are lit", "나이를 고르는 화면 맨 아래에 배너 광고 하나를 표시합니다. 초에 불이 켜진 동안에는 광고를 표시하지 않습니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("Sound from the microphone is not passed to the advertising SDK.", "광고 SDK에는 마이크로 들은 소리가 전달되지 않습니다.")), updated=("December 28, 2026", "2026년 12월 28일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Microphone", "마이크"), ("The app uses the microphone only while the candles are lit, to feel how hard you blow. The sound is checked moment by moment on your phone and is never saved or sent. The microphone closes when the candles are out or you leave the app.",
                                         "앱은 초에 불이 켜진 동안에만 얼마나 세게 부는지 알기 위해 마이크를 사용합니다. 소리는 휴대전화 안에서 그때그때 확인할 뿐 저장하거나 보내지 않습니다. 초가 모두 꺼지거나 앱을 벗어나면 마이크를 닫습니다."),
                ("If you do not allow the microphone, you can still put out the flames by swiping across them.", "마이크를 허용하지 않아도 불꽃을 손으로 쓸어 끌 수 있습니다.")),
              S(STORED, ("Only the age you chose last is stored on your device. It is deleted when you uninstall the app.", "마지막에 고른 나이만 이용자의 기기에 저장하며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "eumpiri": dict(
        name=("Puff", "음 피리"), ads=("shows one banner ad at the bottom of the screen", "화면 맨 아래에 배너 광고 하나를 표시합니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("Sound from the microphone is not passed to the advertising SDK.", "광고 SDK에는 마이크로 들은 소리가 전달되지 않습니다.")), updated=("December 28, 2026", "2026년 12월 28일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Microphone", "마이크"), ("The microphone is used only when you turn on Blow to play, and only while the app is on screen. The app checks moment by moment whether you are blowing and how hard. The sound is never saved or sent.",
                                         "불어서 내기를 켰을 때만, 앱이 화면에 떠 있는 동안에만 마이크를 사용합니다. 숨을 불고 있는지와 그 세기를 그때그때 확인할 뿐 소리를 저장하거나 보내지 않습니다."),
                ("If you leave it off, you can play every note with your finger.", "켜지 않아도 모든 음을 손가락으로 낼 수 있습니다.")),
              S(STORED, ("Your last note, octave, tuning reference and the Blow to play setting are stored on your device. They are deleted when you uninstall the app.", "마지막에 고른 음과 옥타브, 기준음, 불어서 내기 설정을 이용자의 기기에 저장하며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "chilpan": dict(
        name=("Chalky", "칠판"), ads=("shows one banner ad below the chalk tray", "분필통 아래에 배너 광고 하나를 표시합니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("Your drawings are not passed to the advertising SDK.", "광고 SDK에는 이용자가 그린 것이 전달되지 않습니다.")), updated=("December 29, 2026", "2026년 12월 29일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Your board", "칠판"), ("What you write and draw is kept only on your device. It is not uploaded.", "쓰고 그린 것은 이용자의 기기에만 두며 업로드하지 않습니다."), ("When you tap Save to gallery, the app adds one picture of the board to your gallery. It cannot see your other photos.", "사진첩에 저장을 누르면 판을 그림 한 장으로 사진첩에 넣습니다. 앱은 이용자의 다른 사진을 볼 수 없습니다.")),
              S(STORED, ("The board and your last chalk, lines and board color are stored on your device. They are deleted when you uninstall the app.", "칠판에 남은 그림과 마지막에 쓴 분필, 줄, 판 색을 이용자의 기기에 저장하며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "morae": dict(
        name=("Rake", "모래 정원"), ads=("shows one banner ad at the bottom, below the tools", "도구 아래 맨 밑에 배너 광고 하나를 표시합니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("Your garden is not passed to the advertising SDK.", "광고 SDK에는 이용자가 만든 정원이 전달되지 않습니다.")), updated=("December 29, 2026", "2026년 12월 29일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Your garden", "정원"), ("The garden is kept only on your device. It is not uploaded.", "정원은 이용자의 기기에만 두며 업로드하지 않습니다."), ("When you tap Save to gallery, the app adds one picture of the garden to your gallery. It cannot see your other photos.", "사진첩에 저장을 누르면 정원을 그림 한 장으로 사진첩에 넣습니다. 앱은 이용자의 다른 사진을 볼 수 없습니다.")),
              S(STORED, ("The garden, the stones, the position of the sun and your tool and sound settings are stored on your device. They are deleted when you uninstall the app.", "모래와 돌, 해의 위치, 도구와 소리 설정을 이용자의 기기에 저장하며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "topni": dict(
        name=("Cogdraw", "톱니 그림"), ads=("shows one banner ad at the bottom of the screen", "화면 맨 아래에 배너 광고 하나를 표시합니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("Your drawings are not passed to the advertising SDK.", "광고 SDK에는 이용자가 그린 것이 전달되지 않습니다.")), updated=("December 29, 2026", "2026년 12월 29일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Your drawings", "그림"), ("Your drawing is kept only on your device. It is not uploaded.", "그린 그림은 이용자의 기기에만 두며 업로드하지 않습니다."), ("When you tap Save to gallery, the app adds one picture to your gallery. It cannot see your other photos.", "사진첩에 저장을 누르면 그림 한 장을 사진첩에 넣습니다. 앱은 이용자의 다른 사진을 볼 수 없습니다.")),
              S(STORED, ("Your current sheet and your last wheel, pen and paper are stored on your device. They are deleted when you uninstall the app.", "그리던 종이와 마지막에 고른 바퀴, 펜, 종이를 이용자의 기기에 저장하며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "orgel": dict(
        name=("Punchbox", "오르골"), ads=("shows one banner ad at the bottom of the screen", "화면 맨 아래에 배너 광고 하나를 표시합니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("Your strips are not passed to the advertising SDK.", "광고 SDK에는 이용자가 만든 종이띠가 전달되지 않습니다.")), updated=("December 29, 2026", "2026년 12월 29일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Your strips", "종이띠"), ("The strips you punch and the names you give them are kept only on your device. They are not uploaded.", "구멍을 뚫은 종이띠와 붙인 이름은 이용자의 기기에만 두며 업로드하지 않습니다.")),
              S(STORED, ("Your strips and the one you opened last are stored on your device. They are deleted when you uninstall the app.", "종이띠와 마지막에 연 것을 이용자의 기기에 저장하며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "exactly": dict(
        name=("Exactly", "실제 크기 인쇄"), ads=("shows one banner ad at the bottom of the screen", "화면 맨 아래에 배너 광고 하나를 표시합니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("Your photos are not passed to the advertising SDK.", "광고 SDK에는 이용자의 사진이 전달되지 않습니다.")), updated=("December 29, 2026", "2026년 12월 29일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Photos", "사진"), ("You choose photos in the system photo picker, and the app can read only those photos. Copies are kept in temporary storage while you work and are cleared the next time the app starts.", "사진은 시스템 사진 선택 화면에서 고르며, 앱은 이용자가 고른 사진만 읽을 수 있습니다. 작업하는 동안 임시로 복사해 두고 앱을 다시 켤 때 비웁니다."), ("The app does not upload your photos. When you print, the pages go to the printer or print service you choose in Android's print window. When you save a PDF, you choose where it goes.", "앱은 사진을 업로드하지 않습니다. 인쇄하면 안드로이드 인쇄 창에서 고른 프린터나 인쇄 서비스로 전달되며, PDF로 저장할 때는 저장할 곳을 이용자가 정합니다.")),
              S(STORED, ("Your paper size, unit, cut mark setting and printer correction are stored on your device. They are deleted when you uninstall the app.", "종이 크기, 단위, 자르는 표시 설정, 프린터 보정값을 이용자의 기기에 저장하며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "ocarina": dict(
        name=("Ocarina & Pitch Pipe", "오카리나 피치파이프"), ads=("shows one banner ad at the bottom of the screen", "화면 맨 아래에 배너 광고 하나를 표시합니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("Sound from the microphone is not passed to the advertising SDK.", "광고 SDK에는 마이크로 들은 소리가 전달되지 않습니다.")), updated=("December 29, 2026", "2026년 12월 29일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Microphone", "마이크"), ("The microphone is used only while blowing is switched on and the app is on screen. The app checks moment by moment whether you are blowing and how hard. The sound is never saved or sent.", "불어서 내기를 켜고 앱이 화면에 떠 있는 동안에만 마이크를 사용합니다. 숨을 불고 있는지와 그 세기를 그때그때 확인할 뿐 소리를 저장하거나 보내지 않습니다."), ("You can play by touch without allowing the microphone.", "마이크를 허용하지 않아도 손으로 연주할 수 있습니다.")),
              S(("Motion sensor", "움직임 감지기"), ("The app reads how the phone is tilted to add vibrato. This is used only for the sound and is not stored.", "소리에 떨림을 넣기 위해 휴대전화가 기울어진 정도를 읽습니다. 소리를 내는 데에만 쓰며 저장하지 않습니다.")),
              S(STORED, ("Your last instrument, ocarina size, tune, pitch pipe note, octave, tuning reference and how you play are stored on your device. They are deleted when you uninstall the app.", "마지막에 쓴 악기와 오카리나의 크기, 곡, 피치파이프의 음과 옥타브, 기준음, 연주 방법을 이용자의 기기에 저장하며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "jimul": dict(
        name=("Finger Paint & Chalk", "손가락 그림판"), ads=("shows one banner ad at the bottom of the screen", "화면 맨 아래에 배너 광고 하나를 표시합니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("Your paintings are not passed to the advertising SDK.", "광고 SDK에는 이용자가 그린 것이 전달되지 않습니다.")), updated=("December 29, 2026", "2026년 12월 29일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Your paintings", "그림"), ("What you paint or write is kept only on your device. It is not uploaded.", "그리거나 쓴 것은 이용자의 기기에만 두며 업로드하지 않습니다."), ("When you tap Save to gallery, the app adds one picture to your gallery. It cannot see your other photos.", "사진첩에 저장을 누르면 그림 한 장을 사진첩에 넣습니다. 앱은 이용자의 다른 사진을 볼 수 없습니다.")),
              S(STORED, ("Your current painting and chalkboard, and the paint, chalk, lines and board color you used last, are stored on your device. They are deleted when you uninstall the app.", "그리던 그림과 칠판, 마지막에 고른 물감과 분필, 줄, 판 색을 이용자의 기기에 저장하며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "orim": dict(
        name=("Stencil Cut", "스텐실"), ads=("shows one banner ad below the buttons", "단추 아래에 배너 광고 하나를 표시합니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("Your words and photos are not passed to the advertising SDK.", "광고 SDK에는 이용자가 적은 글씨와 고른 사진이 전달되지 않습니다.")), updated=("December 29, 2026", "2026년 12월 29일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Your words and photos", "글씨와 사진"), ("A photo you choose is opened only on your device to make the stencil. It is not uploaded, and the app cannot see your other photos.", "이용자가 고른 사진은 스텐실을 만들기 위해 기기 안에서만 열며 업로드하지 않습니다. 앱은 이용자의 다른 사진을 볼 수 없습니다."), ("When you save, the app adds one picture to your gallery or writes one file where you choose. When you print, the page goes to the printing service you select on your device.", "저장하면 그림 한 장을 사진첩에 넣거나, 이용자가 고른 자리에 파일 하나를 만듭니다. 인쇄하면 이용자가 기기에서 고른 인쇄 서비스로 내용이 전달됩니다.")),
              S(STORED, ("The words you typed and your last settings are stored on your device. They are deleted when you uninstall the app.", "적은 글씨와 마지막 설정을 이용자의 기기에 저장하며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "miro": dict(
        name=("Maze Note", "비밀 미로"), ads=("shows one banner ad at the bottom", "화면 아래에 배너 광고 하나를 표시합니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("What you write or draw is not passed to the advertising SDK.", "광고 SDK에는 이용자가 적거나 그린 것이 전달되지 않습니다.")), updated=("December 29, 2026", "2026년 12월 29일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Your words and drawings", "글씨와 그림"), ("The words you type and the pictures you draw are kept only on your device. They are not uploaded.", "이용자가 적은 글씨와 그린 그림은 기기에만 두며 업로드하지 않습니다."), ("When you save, the app adds one picture to your gallery. It cannot see your other photos. When you print, the page goes to the printing service you select on your device.", "저장하면 그림 한 장을 사진첩에 넣습니다. 앱은 이용자의 다른 사진을 볼 수 없습니다. 인쇄하면 이용자가 기기에서 고른 인쇄 서비스로 내용이 전달됩니다.")),
              S(STORED, ("Your last words, drawing and settings are stored on your device. They are deleted when you uninstall the app.", "마지막에 적은 글씨와 그림, 설정을 이용자의 기기에 저장하며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "silgrim": dict(
        name=("Thread Portrait", "실 그림"), ads=("shows one banner ad at the bottom", "화면 아래에 배너 광고 하나를 표시합니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("Your photo is not passed to the advertising SDK.", "광고 SDK에는 이용자가 고른 사진이 전달되지 않습니다.")), updated=("December 29, 2026", "2026년 12월 29일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Your photo", "사진"), ("A photo you choose is opened only on your device to work out the thread. It is not uploaded and the app does not keep a copy. The app cannot see your other photos.", "이용자가 고른 사진은 실의 차례를 계산하기 위해 기기 안에서만 열며, 업로드하지 않고 따로 보관하지도 않습니다. 앱은 이용자의 다른 사진을 볼 수 없습니다."), ("Nail numbers are read by the speech feature of your device. When you print, the page goes to the printing service you select on your device.", "못 번호는 기기에 있는 음성 기능이 읽습니다. 인쇄하면 이용자가 기기에서 고른 인쇄 서비스로 내용이 전달됩니다.")),
              S(STORED, ("The order of nails, your settings and how far you have wound are stored on your device. They are deleted when you uninstall the app.", "못의 차례와 설정, 어디까지 감았는지를 이용자의 기기에 저장하며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "sangja": dict(
        name=("Box Folder", "선물 상자"), ads=("shows one banner ad at the bottom", "화면 아래에 배너 광고 하나를 표시합니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("The sizes and words you enter are not passed to the advertising SDK.", "광고 SDK에는 이용자가 넣은 크기와 글씨가 전달되지 않습니다.")), updated=("December 29, 2026", "2026년 12월 29일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Sizes and words", "크기와 글씨"), ("The sizes you enter and the words you write on the box are kept only on your device. They are not uploaded.", "이용자가 넣은 크기와 상자에 적은 글씨는 기기에만 두며 업로드하지 않습니다."), ("When you print, the pages go to the printing service you select on your device.", "인쇄하면 이용자가 기기에서 고른 인쇄 서비스로 내용이 전달됩니다.")),
              S(STORED, ("Your last size, pattern and words are stored on your device. They are deleted when you uninstall the app.", "마지막에 고른 크기와 무늬, 글씨를 이용자의 기기에 저장하며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "bingopan": dict(
        name=("Bingo Sheets", "빙고판"), ads=("shows one banner ad at the bottom", "화면 아래에 배너 광고 하나를 표시합니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("Your word lists are not passed to the advertising SDK.", "광고 SDK에는 이용자가 적은 낱말이 전달되지 않습니다.")), updated=("December 29, 2026", "2026년 12월 29일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Your words", "낱말"), ("The words and the title you type are kept only on your device. They are not uploaded.", "이용자가 적은 낱말과 제목은 기기에만 두며 업로드하지 않습니다."), ("Words are read by the speech feature of your device. When you print, the pages go to the printing service you select on your device.", "낱말은 기기에 있는 음성 기능이 읽습니다. 인쇄하면 이용자가 기기에서 고른 인쇄 서비스로 내용이 전달됩니다.")),
              S(STORED, ("Your word list, card settings and the words called so far are stored on your device. They are deleted when you uninstall the app.", "낱말과 판 설정, 지금까지 부른 낱말을 이용자의 기기에 저장하며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "yuribyeong": dict(
        name=("Terrarium Planner", "테라리움 미리보기"), ads=("shows one banner ad at the bottom of the screen", "화면 맨 아래에 배너 광고 하나를 표시합니다", ("About > Ad choices", "앱 정보의 ‘광고 선택’"), ("Your jars are not passed to the advertising SDK.", "광고 SDK에는 이용자가 만든 병이 전달되지 않습니다.")), updated=("December 29, 2026", "2026년 12월 29일"),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Your jars", "병"), ("The jars you fill, the plants in them and the sizes you enter are kept only on your device. They are not uploaded.", "채운 병과 심은 식물, 입력한 병 크기는 이용자의 기기에만 두며 업로드하지 않습니다."), ("When you tap Share as text, the app hands your shopping list to Android's share window, and it goes only to the app you choose there.", "글로 보내기를 누르면 준비물 목록을 안드로이드 공유 창에 넘기며, 이용자가 그 창에서 고른 앱으로만 전달됩니다.")),
              S(STORED, ("Your three jars and the one you opened last are stored on your device. They are deleted when you uninstall the app.", "병 셋과 마지막에 연 병을 이용자의 기기에 저장하며, 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(MAIL, SEND_MAIL)]),
    "byeolbam": dict(
        name=("Nightfall", "별밤 잠금"), ads=None, children=False, updated=("December 28, 2026", "2026년 12월 28일"),
        body=[S(ACCOUNT, NO_SERVER, ("The app does not have the internet permission, so it cannot send anything from your phone. It shows no ads and has no in-app purchases.",
                                     "이 앱은 인터넷 권한이 없어 휴대전화의 정보를 어디에도 보낼 수 없습니다. 광고와 인앱 결제도 없습니다.")),
              S(("Display over other apps", "다른 앱 위에 표시"), ("The app uses this permission to place a transparent layer over the video you chose and to receive touches in its place. It receives where the screen was touched only to draw a star there, and does not store it.",
                                                            "이용자가 고른 영상 위에 투명한 막을 덮고 화면을 누르는 동작을 대신 받기 위해 이 권한을 사용합니다. 누른 위치는 그 자리에 별을 그리는 데에만 쓰고 저장하지 않습니다."),
                ("The app cannot read or record what is shown on the screen, and it does not use the accessibility permission.",
                 "앱은 화면에 나오는 내용을 읽거나 녹화하지 못하며, 접근성 권한을 사용하지 않습니다.")),
              S(("Apps on your phone", "휴대전화에 있는 앱"), ("To let you choose what to show, the app reads the names and icons of apps that can be opened on your phone. The list is used only on that screen and is not stored or sent.",
                                                      "무엇을 보여 줄지 고를 수 있도록 휴대전화에서 열 수 있는 앱의 이름과 아이콘을 읽습니다. 목록은 고르는 화면에만 쓰며 저장하거나 보내지 않습니다.")),
              S(("Phone calls", "전화"), ("The app checks whether the phone is ringing so the lock can step aside. It does not see who is calling and does not access your calls or contacts.",
                                     "벨이 울리면 잠금이 비켜 주기 위해 휴대전화가 울리는 중인지만 확인합니다. 누가 걸었는지 알 수 없으며, 통화 기록과 연락처에 접근하지 않습니다.")),
              S(STORED, ("The time you set, the apps you chose recently and the volume to restore are stored on your device. They are deleted when you uninstall the app.",
                         "정한 시간, 최근에 고른 앱, 되돌려 놓을 소리 크기를 이용자의 기기에 저장합니다. 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(("Children", "아동"), ("The app is made for parents and caregivers, who set it up and unlock it. A child may touch the screen while it is locked. The app does not collect any information from or about children.",
                                    "이 앱은 보호자가 설정하고 푸는 앱입니다. 잠긴 동안 아이가 화면을 누를 수 있으나, 앱은 아동에 관한 어떤 정보도 수집하지 않습니다.")),
              S(MAIL, SEND_MAIL)]),
    "mulgam": dict(
        name=("Mix First", "물감 섞기"), updated=("December 28, 2026", "2026년 12월 28일"),
        ads=("shows one banner ad at the bottom of the first screen", "첫 화면 맨 아래에 배너 광고 하나를 표시합니다",
             ("About > Ad choices", "앱 정보의 ‘광고 선택’"),
             ("There are no ads on the screens where you mix or paint.", "색을 섞거나 그림을 칠하는 화면에는 광고가 없습니다."),
             ("Your photos, paints and colors are not passed to the advertising SDK.", "광고 SDK에는 사진과 물감, 색이 전달되지 않습니다.")),
        body=[S(ACCOUNT, NO_SERVER),
              S(("Camera and photos", "카메라와 사진"), ("The app uses the camera only while the camera screen is open, to photograph your paint dabs, a color you mixed, or something you want to match or paint. It takes a photo when you tap the shutter or press a volume button.",
                                                       "앱은 물감을 칠한 자국, 직접 섞은 색, 색을 찾거나 그림으로 그릴 대상을 찍기 위해 카메라 화면이 열려 있는 동안에만 카메라를 사용합니다. 찍기 단추나 음량 단추를 누르면 사진을 찍습니다."),
                ("A photo of your paints is read for its colors and then deleted. The colors and two small cut-out pictures of your paint dabs stay on your device so the app can show that paint. They are deleted when you remove the paint.",
                 "물감을 찍은 사진은 색을 읽은 뒤 삭제합니다. 색 값과 사진에서 오려 낸 작은 붓자국 그림 두 장은 물감을 보여 주기 위해 기기에 남으며, 그 물감을 빼면 함께 삭제됩니다."),
                ("When you paint from a photo, the photo you choose is copied into the app's own storage so you can come back to the painting. It is deleted when you delete that painting or uninstall the app. Photos are never saved to your gallery or uploaded.",
                 "사진 따라 그리기에서 고른 사진은 나중에 이어 그릴 수 있도록 앱 안의 저장 공간에 복사해 둡니다. 그 그림을 지우거나 앱을 삭제하면 함께 삭제됩니다. 사진을 갤러리에 저장하거나 업로드하지 않습니다."),
                ("The last photo you used to find a color is also kept in the app's own storage so you can pick another color from it. It is deleted when you tap the delete button on that screen, choose another photo or uninstall the app.",
                 "사진에서 색 찾기에 쓴 마지막 사진은 다른 색도 이어서 찾을 수 있도록 앱 안에 한 장만 둡니다. 그 화면의 지우기 단추를 누르거나 다른 사진으로 바꾸거나 앱을 삭제하면 함께 삭제됩니다."),
                ("When you use an existing photo, you choose it in the system photo picker, and the app can read only that photo.",
                 "이미 있는 사진을 쓸 때는 시스템 사진 선택 화면을 사용하며, 앱은 이용자가 고른 사진만 읽을 수 있습니다.")),
              S(("Mixing", "색 섞기"), ("All color calculations happen on your device. The app does not send your photos, paints or colors anywhere.",
                                       "색을 섞는 계산은 모두 이용자의 기기 안에서 이루어집니다. 사진과 물감, 색을 어디에도 보내지 않습니다.")),
              S(STORED, ("Your paints, the colors you save and your paintings in progress are stored on your device. They are deleted when you uninstall the app. They are not included in Android backup.",
                         "내 물감, 저장한 색, 그리던 그림은 이용자의 기기에 저장되며, 앱을 삭제하면 함께 삭제됩니다. 안드로이드 백업에는 포함되지 않습니다.")),
              S(MAIL, SEND_MAIL)]),
    "semkkeut": dict(
        name=("TabDone", "셈끝"), ads=("shows a banner ad", "배너 광고를 표시합니다", SET, ("The names and amounts you type are not passed to the advertising SDK.", "광고 SDK에는 이용자가 입력한 이름과 금액이 전달되지 않습니다.")),
        body=[S(ACCOUNT, NO_SERVER),
              S(STORED, ("The names, expenses and amounts you type and your settings are stored on your device. They are deleted when you uninstall the app.",
                         "이용자가 입력한 이름, 지출 내역, 금액과 설정은 이용자의 기기에 저장됩니다. 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(("Payments", "결제"), ("The app only calculates. It does not process payments and does not ask for bank or card details.", "앱은 계산만 합니다. 결제를 처리하지 않으며, 은행이나 카드 정보를 묻지 않습니다.")),
              S(("Copying and feedback", "복사와 의견 보내기"), ("If you copy a summary, the text goes to your clipboard and you decide where to paste it.", "정산 내용을 복사하면 글이 클립보드에 들어가며, 어디에 붙여 넣을지는 이용자가 정합니다."), SEND_MAIL)]),
    "jatdae": dict(
        name=("Price Yardstick", "잣대"), ads=("shows a banner ad", "배너 광고를 표시합니다", SET),
        body=[S(ACCOUNT, NO_SERVER),
              S(STORED, ("The prices, sizes and exchange rates you type and your settings are stored on your device. They are deleted when you uninstall the app.",
                         "이용자가 입력한 가격, 양, 환율과 설정은 이용자의 기기에 저장됩니다. 앱을 삭제하면 함께 삭제됩니다."), BACKUP,
                ("The app reads the language and region settings of your phone to choose the language, currency symbol and decimal mark.",
                 "앱은 언어와 통화 기호, 소수점 표시를 고르기 위해 휴대전화의 언어와 지역 설정을 읽습니다.")),
              S(("Feedback and reviews", "의견과 리뷰"), SEND_MAIL, ("Reviews are handled by Google Play.", "리뷰는 Google Play에서 처리합니다."))]),
    "ildangman": dict(
        name=("Paper Swordsman", "성벽 검객"), game=True,
        ads=("shows rewarded ads only when you choose to watch one to continue from the floor where you fell. There are no banner or interstitial ads. The game shows these ads",
             "보상형 광고만 표시합니다. 쓰러진 층에서 이어 하려고 이용자가 직접 선택했을 때만 나오며, 배너 광고와 전면 광고는 없습니다", ("About > Ad privacy choices", "정보의 ‘광고 개인정보 선택’")),
        body=[S(ACCOUNT, NO_SERVER),
              S(STORED, ("Your highest floor, current run and settings are stored on your device and are deleted when you uninstall the game.", "가장 높이 오른 층, 진행 중인 판, 설정은 이용자의 기기에 저장되며, 게임을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(("Purchases", "결제"), ("There are no in-app purchases.", "인앱 결제는 없습니다."))]),
    "regress_hunter_arcade": dict(
        name=("Infinite Regress Survival", "무한 회귀로 살아남기"), game=True, updated=("December 28, 2026", "2026년 12월 28일"),
        ads=("shows rewarded ads only when you choose to watch one to try the next boss early for one day. There are no banner or interstitial ads. The game shows these ads", "보상형 광고만 표시합니다. 아직 열리지 않은 다음 보스를 하루 동안 미리 만나려고 이용자가 직접 선택했을 때만 나오며, 배너 광고와 전면 광고는 없습니다", ("About > Ad privacy choices", "정보의 ‘광고 개인정보 선택’")),
        body=[S(ACCOUNT, NO_ACCOUNT),
              S(STORED, ("The bosses you have unlocked, your records and your settings are stored on your device and are deleted when you uninstall the game.", "열린 보스와 기록, 설정은 이용자의 기기에 저장되며, 게임을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(STATS, *GAME_STATS), S(RANK, *RANK_TXT), S(MAIL, SEND_MAIL),
              S(("Purchases", "결제"), ("There are no in-app purchases.", "인앱 결제는 없습니다."))]),
    "muhan_passive_arcade": dict(
        name=("Infinite Passive Survival", "무한 패시브로 살아남기"), game=True, updated=("December 28, 2026", "2026년 12월 28일"),
        ads=("shows rewarded ads only when you choose to watch one to continue from where you fell. There are no banner or interstitial ads. The game shows these ads", "보상형 광고만 표시합니다. 쓰러진 자리에서 이어 하려고 이용자가 직접 선택했을 때만 나오며, 배너 광고와 전면 광고는 없습니다", ("About > Ad privacy choices", "정보의 ‘광고 개인정보 선택’")),
        body=[S(ACCOUNT, NO_ACCOUNT),
              S(STORED, ("Your best time and your settings are stored on your device and are deleted when you uninstall the game.", "최고 기록과 설정은 이용자의 기기에 저장되며, 게임을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(STATS, *GAME_STATS), S(RANK, *RANK_TXT), S(MAIL, SEND_MAIL),
              S(("Purchases", "결제"), ("There are no in-app purchases.", "인앱 결제는 없습니다."))]),
    "muhan_weapon_arcade": dict(
        name=("Infinite Weapon Survival", "무한 무기로 살아남기"), game=True, updated=("December 28, 2026", "2026년 12월 28일"),
        ads=("shows rewarded ads only when you choose to watch one to continue from where you fell. There are no banner or interstitial ads. The game shows these ads", "보상형 광고만 표시합니다. 쓰러진 자리에서 이어 하려고 이용자가 직접 선택했을 때만 나오며, 배너 광고와 전면 광고는 없습니다", ("About > Ad privacy choices", "정보의 ‘광고 개인정보 선택’")),
        body=[S(ACCOUNT, NO_ACCOUNT),
              S(STORED, ("Your best record and your settings are stored on your device and are deleted when you uninstall the game.", "최고 기록과 설정은 이용자의 기기에 저장되며, 게임을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(STATS, *GAME_STATS), S(RANK, *RANK_TXT), S(MAIL, SEND_MAIL),
              S(("Purchases", "결제"), ("There are no in-app purchases.", "인앱 결제는 없습니다."))]),
    "muhan_split_arcade": dict(
        name=("Infinite Split Survival", "무한 분열로 살아남기"), game=True, updated=("December 28, 2026", "2026년 12월 28일"), 
        ads=("shows rewarded ads only when you choose to watch one to continue from where you fell. There are no banner or interstitial ads. The game shows these ads", "보상형 광고만 표시합니다. 쓰러진 자리에서 이어 하려고 이용자가 직접 선택했을 때만 나오며, 배너 광고와 전면 광고는 없습니다", ("About > Ad privacy choices", "정보의 ‘광고 개인정보 선택’")),
        body=[S(ACCOUNT, NO_ACCOUNT),
              S(STORED, ("Your best time and your settings are stored on your device and are deleted when you uninstall the game.", "최고 기록과 설정은 이용자의 기기에 저장되며, 게임을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(STATS, *GAME_STATS), S(RANK, *RANK_TXT), S(MAIL, SEND_MAIL),
              S(("Purchases", "결제"), ("There are no in-app purchases.", "인앱 결제는 없습니다."))]),
    "shh_baby": dict(
        name=("Shh, Baby Is Asleep", "쉿, 아기 잔다"), game=True, updated=("December 28, 2026", "2026년 12월 28일"), 
        ads=("shows rewarded ads only when you choose to watch one to continue the night after the baby wakes. There are no banner or interstitial ads. The game shows these ads", "보상형 광고만 표시합니다. 아기가 깬 자리에서 이어 하려고 이용자가 직접 선택했을 때만 나오며, 배너 광고와 전면 광고는 없습니다", ("About > Ad privacy choices", "정보의 ‘광고 개인정보 선택’")),
        body=[S(ACCOUNT, NO_ACCOUNT),
              S(STORED, ("The nights you have passed and your settings are stored on your device and are deleted when you uninstall the game.", "넘긴 밤의 수와 설정은 이용자의 기기에 저장되며, 게임을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(STATS, *GAME_STATS), S(RANK, *RANK_TXT), S(MAIL, SEND_MAIL),
              S(("Purchases", "결제"), ("There are no in-app purchases.", "인앱 결제는 없습니다."))]),
    "jangnal": dict(
        name=("Granny's Market", "할머니네 시장"), game=True, updated=("December 29, 2026", "2026년 12월 29일"),
        ads=("shows rewarded ads only when you choose to watch one for a bonus, such as opening the night market or doubling the money of a finished day. There are no banner or interstitial ads. The game shows these ads", "보상형 광고만 표시합니다. 야시장을 열거나 번 돈을 두 배로 받는 등 덤을 받으려고 이용자가 직접 선택했을 때만 나오며, 배너 광고와 전면 광고는 없습니다", ("About > Ad privacy choices", "정보의 ‘광고 개인정보 선택’")),
        body=[S(ACCOUNT, NO_ACCOUNT),
              S(STORED, ("Your best day, the days you opened the stall and your settings are stored on your device and are deleted when you uninstall the game.", "가장 많이 번 날과 장사한 날, 설정은 이용자의 기기에 저장되며, 게임을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(STATS, *GAME_STATS), S(RANK, *RANK_TXT), S(MAIL, SEND_MAIL),
              S(("Purchases", "결제"), ("There are no in-app purchases.", "인앱 결제는 없습니다."))]),
    "jjakpae": dict(
        name=("Jjakpae", "짝패"), game=True, ads=None, children=False,
        body=[S(STORED, ("Game records, settings and saved games are stored on your device and are deleted when you uninstall the game. The game has no account, no ads and no analytics.",
                         "게임 기록, 설정, 저장한 판은 이용자의 기기에 저장되며, 게임을 삭제하면 함께 삭제됩니다. 이 게임에는 계정과 광고, 분석 도구가 없습니다."), BACKUP),
              S(("Online rooms", "온라인 방"), ("When you create or join a room, the game stores your nickname and avatar, a random device ID made by the game and the moves you play in Google Firebase (Cloud Firestore). This keeps the game the same on every device in the room. People who know the room code can see this information.",
                                              "이용자가 방을 만들거나 방에 들어가면 별명과 얼굴 그림, 게임이 만든 임의의 기기 번호, 둔 수를 Google Firebase(Cloud Firestore)에 저장합니다. 방에 있는 모든 기기에서 같은 판을 진행하기 위한 것입니다. 방 코드를 아는 사람은 이 정보를 볼 수 있습니다."),
                ("To have a room deleted, email us with its code. For how Firebase handles data, see https://firebase.google.com/support/privacy",
                 "방 정보를 삭제하려면 방 코드를 적어 이메일로 요청해 주십시오. Firebase의 정보 처리 방식은 https://firebase.google.com/support/privacy 에서 확인할 수 있습니다."))]),
    "cheongyak": dict(
        name=("청약 맞춤 (Housing Subscription)", "청약 맞춤"), ko_first=True, ads=("shows ads", "광고를 표시합니다", SET),
        body=[S(STORED, ("The details you enter, such as date of birth, family, housing, subscription account, income and property, are stored on your device. They are not sent to us or to anyone else. They are deleted when you clear them in the app or uninstall the app.",
                         "생년월일, 가족, 주택, 청약통장, 소득, 부동산 등 이용자가 입력한 정보는 이용자의 기기에 저장됩니다. 개발자나 제3자에게 전송되지 않습니다. 앱에서 ‘내 조건 지우기’를 누르거나 앱을 삭제하면 함께 삭제됩니다."), BACKUP),
              S(("Internet access", "인터넷 연결"), ("The app connects to the Korean public data portal (api.odcloud.kr) to receive housing notices. The details you enter are not sent.",
                                                  "앱은 청약 공고를 받기 위해 공공데이터포털(api.odcloud.kr)에 연결합니다. 이때 이용자가 입력한 정보는 보내지 않습니다.")),
              S(("Notifications", "알림"), ("Notifications are scheduled on your device and do not go through a server.", "접수 알림은 기기 안에서 예약되며 서버를 거치지 않습니다."))]),
}

# 목록에 보일 앱(공개됐거나 심사 중). 나머지도 주소는 살아 있다.
LISTED = ["baby_sleep_shhh", "dolimpan", "seomyeong", "joyul", "teolgi", "gakdo", "haegil", "ullim", "hosu", "byeotjari", "oreum", "pixlogic", "nagado", "jejari"]
