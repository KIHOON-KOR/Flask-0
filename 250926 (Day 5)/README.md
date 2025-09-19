# 📘 Flask 미니 프로젝트 – 책/영화 리뷰 노트

```
정답코드: https://github.com/mentorships/Flask-Book-Movie-Review-Note
- main branch: Vercel + Turso 배포 기준
- local branch: local 실행 기준
```

## 🎯 목표
```
- Flask로 CRUD 기능 전체 구현
- SQLite + SQLAlchemy DB 연동 복습
- 템플릿(Jinja2)으로 UI 구성
- ⭐ 평균 별점 계산 기능 추가
```

## 📌 제출 방법

- 완성한 코드를 개인 GitHub Repo에 업로드
- 구글폼에 Repo 링크 제출 & 발표 희망자는 강사에게 미리 알려주기 🍀: https://forms.gle/JZQZ8aQyFLiVkaYr8

<br/>

---

<br/>

## 필수 구현

### 📝 기능 요구사항
1. 리뷰 작성 (Create)
   - 제목(책/영화 이름), 리뷰 내용, 별점(1~5) 입력
2. 리뷰 목록 보기 (Read)
   - 전체 리뷰 리스트 출력
   - ⭐ 평균 별점 표시
3. 리뷰 수정 (Update)
   - 기존 리뷰 내용/별점 수정
4. 리뷰 삭제 (Delete)
   - 리뷰 삭제 버튼

### 🏗️ 프로젝트 구조 (예시)
```
review_app/
 ├── app/
 │   ├── __init__.py       # Flask 초기화 + DB 연결
 │   ├── models.py         # Review 모델 정의
 │   ├── routes.py         # 라우트 (목록, 작성, 수정, 삭제)
 │   ├── templates/
 │   │    ├── index.html   # 리뷰 목록 & 평균 별점
 │   │    ├── new.html     # 리뷰 작성 폼
 │   │    ├── edit.html    # 리뷰 수정 폼
 │   └── static/           # CSS, JS # 여기서는 사용 x
 ├── run.py                # 실행 스크립트
 └── requirements.txt
```

<br/>

## 그 외 시간이 남는다면? [설명 보기](./Vercel-Turso.md)
- [ ] Vercel에서 Turso로 SQLite 만들고 프로젝트에 연결하기
- [ ] vercel에 프로젝트 배포하기
- [ ] 그리고... 발표하기 🥰
