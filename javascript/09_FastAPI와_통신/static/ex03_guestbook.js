// ex03_guestbook.js : 목록(GET) · 쓰기(POST) · 삭제(DELETE) + 로딩 · 오류 처리 한 번에

const API = "";
const form = document.querySelector("#msg-form");
const status = document.querySelector("#status");
const list = document.querySelector("#list");   // 목록 ul

// 상태 문구를 보여 주는 작은 함수 (kind: "ok" 초록, "error" 빨강, "" 기본)
function showStatus(text, kind = "") {
  status.textContent = text;
  status.className = kind;
}

// ① 목록 그리기: 글마다 [삭제] 버튼을 달아요
function render(messages) {
  list.textContent = "";
  for (const m of messages) {
    const li = document.createElement("li");    // 글 한 줄
    const name = document.createElement("strong");   // 이름 (굵게)
    name.className = "msg-name";                // 이름 모양 class
    name.textContent = m.name;                  // 이름 넣기
    const text = document.createElement("span");   // 남길 말
    text.textContent = m.text;                  // 글은 textContent 로
    const del = document.createElement("button");   // 삭제 버튼
    del.className = "ghost";                    // 흰 바탕 버튼 모양
    del.textContent = "삭제";                   // 버튼 글자
    del.addEventListener("click", () => removeMessage(m.id));   // 누르면 DELETE
    li.append(name, text, del);                 // 세 개를 한 줄에
    list.append(li);                            // 줄을 목록에 붙이기
  }
}

// ② GET: 목록 불러오기
async function loadMessages() {
  showStatus("불러오는 중...");
  try {
    const response = await fetch(`${API}/api/messages`);   // GET /api/messages
    if (!response.ok) throw new Error(`응답 오류 ${response.status}`);
    const messages = await response.json();     // 응답 JSON → 배열
    render(messages);                           // 목록 그리기
    showStatus(`글 ${messages.length}개`);      // 글 개수 안내
  } catch (error) {
    // 서버가 꺼져 있으면 fetch 자체가 실패해요 (TypeError: Failed to fetch)
    showStatus("서버에 연결할 수 없어요. 서버(uvicorn)가 켜져 있나요?", "error");
  }
}

// ③ POST: 글 쓰기
async function addMessage(name, text) {
  try {
    const response = await fetch(`${API}/api/messages`, {
      method: "POST",                           // 쓰기 = POST
      headers: { "Content-Type": "application/json" },   // 본문이 JSON 이라고 알리기
      body: JSON.stringify({ name: name, text: text }),  // 객체 → JSON 글자로 바꿔 보내기
    });
    if (response.status === 422) {              // 422 = 서버 규칙에 안 맞음
      showStatus("이름은 1 ~ 10자, 남길 말은 1 ~ 100자로 써 주세요", "error");   // 빨간 안내
      return;
    }
    if (!response.ok) throw new Error(`응답 오류 ${response.status}`);   // 그 밖의 실패
    form.reset();                               // 입력 칸 모두 비우기
    await loadMessages();                       // 서버의 최신 목록으로 다시 그리기
    showStatus("등록했어요", "ok");             // 초록 안내
  } catch (error) {
    showStatus(`등록하지 못했어요: ${error.message}`, "error");   // 빨간 안내
  }
}

// ④ DELETE: 글 지우기 (주소에 글 번호를 넣어요)
async function removeMessage(id) {
  try {
    const response = await fetch(`${API}/api/messages/${id}`, { method: "DELETE" });
    if (!response.ok) {                         // 실패하면 (404 등)
      const data = await response.json();      // {"detail": "그 글을 찾을 수 없어요"}
      throw new Error(data.detail);             // 서버가 보낸 이유로 오류
    }
    await loadMessages();                       // 목록 다시 그리기
    showStatus(`${id}번 글을 지웠어요`, "ok");   // 초록 안내
  } catch (error) {
    showStatus(`지우지 못했어요: ${error.message}`, "error");   // 빨간 안내
  }
}

// ⑤ 이벤트 연결과 시작
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const name = document.querySelector("#name").value.trim();
  const text = document.querySelector("#text").value.trim();   // 남길 말 (앞뒤 빈칸 빼기)
  if (name === "" || text === "") {             // 서버에 보내기 전에 먼저 검사 (2장)
    showStatus("이름과 남길 말을 모두 써 주세요", "error");   // 빨간 안내
    return;
  }
  addMessage(name, text);                       // POST 로 보내기
});

loadMessages();                                 // 페이지를 열자마자 목록 불러오기
