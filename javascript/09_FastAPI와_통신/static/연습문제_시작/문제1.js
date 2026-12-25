// 문제1 : 1초마다 GET /api/hello 를 불러 서버 시각을 화면에 보여 주기
const API = "";
// TODO 1: document.querySelector 로 시각 자리(#time)와 상태 글 자리(#status)를 찾아 변수 timeEl, status 에 담아요

// TODO 2: ① 서버 시각을 한 번 가져오는 함수를 만들어요: async function tick() { … }
//         ② try 안: await fetch(`${API}/api/hello`) 로 요청하고 await response.json() 으로 응답을 받아요
//         ③ 응답의 time 을 timeEl.textContent 에 넣고, status 글은 지워요
//         ④ catch 안: 서버가 꺼져 있을 때예요 → status 에 "서버에 연결할 수 없어요" 를 보여 주고 className 을 "error" 로 정해요

// TODO 3: ① tick() 을 한 번 불러 바로 보여 줘요
//         ② setInterval(tick, 1000) 으로 1000밀리초(1초)마다 다시 불러요 (tick 뒤에 괄호를 붙이지 않아요)
