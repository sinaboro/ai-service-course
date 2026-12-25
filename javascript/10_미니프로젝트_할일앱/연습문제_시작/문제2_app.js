// 문제2 — 아래 TODO 자리를 고친 뒤, static/js/app.js 의 내용을 이 파일로 바꿔서 실행해 보세요
// app.js : 할 일 앱의 화면 동작 — 서버(FastAPI)와 fetch 로 대화해요
// 구성: ① 서버 요청 함수  ② 화면 그리기  ③ 기능(목록 · 추가 · 완료 · 삭제)  ④ 이벤트 연결

const API = "/api/todos";

const form = document.querySelector("#todo-form");
const input = document.querySelector("#todo-input");
const list = document.querySelector("#todo-list");   // 목록 ul
const statusEl = document.querySelector("#status");   // 상태 글 자리
const summary = document.querySelector("#summary");   // 개수 요약 자리

// ---------- ① 서버 요청 함수 ----------
// fetch 를 부르고, 실패하면 오류를 던지고, 성공하면 JSON 을 돌려줘요
// 9장에서 매번 쓰던 코드를 함수 하나로 묶은 거예요
async function request(url, options = {}) {
  const response = await fetch(url, options);
  const data = await response.json();
  if (!response.ok) {                           // 200번대가 아니면 실패
    // FastAPI 가 보낸 오류 문구(detail)가 글자면 그걸 쓰고, 아니면 상태 코드를 보여 줘요
    const message = typeof data.detail === "string" ? data.detail : `요청 실패 (${response.status})`;
    throw new Error(message);
  }
  return data;                                  // 성공하면 JSON 돌려주기
}

// JSON 본문을 보내는 요청의 옵션을 만들어 주는 함수 (POST, PATCH 에서 써요)
function jsonOptions(method, body) {
  return {
    method: method,
    headers: { "Content-Type": "application/json" },   // 본문이 JSON 이라고 알리기
    body: JSON.stringify(body),                 // 객체 → JSON 글자
  };
}

function showStatus(text, kind = "") {          // 상태 글 바꾸기 (kind: "ok" · "error")
  statusEl.textContent = text;                  // 글 바꾸기
  statusEl.className = kind;                    // 색 class 바꾸기
}

// ---------- ② 화면 그리기 ----------
function render(todos) {
  list.textContent = "";
  for (const todo of todos) {
    const li = document.createElement("li");    // 한 줄 만들기
    if (todo.done) li.className = "done";       // 끝난 일은 .done (가운데 줄)

    const check = document.createElement("input");   // 체크 상자
    check.type = "checkbox";                    // input 종류 = checkbox
    check.checked = todo.done;                  // 끝난 일이면 체크된 채로
    check.setAttribute("aria-label", `${todo.title} 완료`);   // 화면 낭독기용 이름
    check.addEventListener("change", () => toggleTodo(todo.id, check.checked));

    const title = document.createElement("span");   // 제목 글
    title.textContent = todo.title;           // textContent: 글자로만 넣어서 안전해요

    // TODO 1 (여기에 더해요): ① 제목을 더블클릭하면 바꾸기 → title.addEventListener("dblclick", () => { … }) 를 써요
    //         ② prompt("새 제목을 입력하세요", todo.title) 로 새 제목을 받아요 (취소를 누르면 null)
    //         ③ null 이 아니고 빈 글도 아닐 때만 renameTodo(todo.id, 새 제목) 을 불러요 (.trim() 으로 앞뒤 빈칸 없애기)
    const del = document.createElement("button");   // 삭제 버튼
    del.className = "delete";                   // 빨간 삭제 버튼 모양
    del.textContent = "삭제";                   // 버튼 글자
    del.addEventListener("click", () => deleteTodo(todo.id));   // 누르면 DELETE

    li.append(check, title, del);               // 세 개를 한 줄에
    list.append(li);                            // 줄을 목록에 붙이기
  }
  const left = todos.filter((t) => !t.done).length;  // 안 끝난 할 일 개수
  summary.textContent = `남은 할 일 ${left}개 / 전체 ${todos.length}개`;   // 개수 요약
}

// ---------- ③ 기능 ----------
// 목록 불러오기 (GET)
async function loadTodos() {
  try {
    const todos = await request(API);
    render(todos);                              // 받은 목록 그리기
  } catch (error) {
    showStatus("서버에 연결할 수 없어요. uvicorn 으로 서버를 켰는지 확인하세요.", "error");
  }
}

// 추가 (POST)
async function addTodo(title) {
  try {
    await request(API, jsonOptions("POST", { title: title }));
    await loadTodos();                          // 서버 최신 목록으로 다시 그리기
    showStatus(`"${title}" 를 추가했어요`, "ok");   // 초록 안내
  } catch (error) {
    showStatus(`추가하지 못했어요: ${error.message}`, "error");   // 빨간 안내
  }
}

// 완료 표시 바꾸기 (PATCH)
async function toggleTodo(id, done) {
  try {
    await request(`${API}/${id}`, jsonOptions("PATCH", { done: done }));
    await loadTodos();                          // 서버 최신 목록으로 다시 그리기
    showStatus(done ? "완료로 표시했어요" : "완료를 취소했어요", "ok");  // 조건 ? 참일 때 : 거짓일 때
  } catch (error) {
    showStatus(`바꾸지 못했어요: ${error.message}`, "error");   // 빨간 안내
  }
}

// TODO 2 (여기에 더해요): ① async function renameTodo(id, title) { … } 함수를 만들어요
//         ② try 안: await request(`${API}/${id}`, jsonOptions("PATCH", { title: title })) 로 제목만 보내요
//         ③ await loadTodos() 로 목록을 다시 그리고, showStatus("제목을 바꿨어요", "ok") 로 알려요
//         ④ catch 안: showStatus 로 오류 문구를 "error" 로 보여 줘요 (바로 아래 deleteTodo 와 같은 모양이에요)

// 삭제 (DELETE)
async function deleteTodo(id) {
  try {
    await request(`${API}/${id}`, { method: "DELETE" });
    await loadTodos();                          // 서버 최신 목록으로 다시 그리기
    showStatus("삭제했어요", "ok");             // 초록 안내
  } catch (error) {
    showStatus(`삭제하지 못했어요: ${error.message}`, "error");   // 빨간 안내
  }
}

// ---------- ④ 이벤트 연결 ----------
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const title = input.value.trim();
  if (title === "") {                           // 빈 글이면
    showStatus("할 일을 입력해 주세요", "error");   // 서버에 보내지 않고 안내
    return;
  }
  input.value = "";                             // 입력 칸 비우기
  addTodo(title);                               // POST 로 추가
});

loadTodos();       // 페이지를 열면 바로 목록 불러오기
