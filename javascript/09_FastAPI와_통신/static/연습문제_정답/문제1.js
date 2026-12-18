// 문제1 정답: 1초마다 GET /api/hello 를 불러 서버 시각을 화면에 보여 주기
const API = "";
const timeEl = document.querySelector("#time");
const status = document.querySelector("#status");

async function tick() {                         // 시각을 한 번 가져오는 함수
  try {
    const response = await fetch(`${API}/api/hello`);   // GET /api/hello
    const data = await response.json();         // 응답 JSON → 객체
    timeEl.textContent = data.time;             // 서버 시각 표시
    status.textContent = "";                    // 오류 글 지우기
  } catch (error) {
    status.textContent = "서버에 연결할 수 없어요";   // 서버가 꺼져 있으면
    status.className = "error";                 // .error = 빨간 글씨
  }
}

tick();                         // 처음 한 번 바로
setInterval(tick, 1000);        // setInterval: 정해진 시간마다 계속 불러요 (8장 setTimeout 의 반복판)
