// 문제2 : ex04_todo.js 에 "완료한 일 모두 지우기" 버튼 더하기
// 아래는 ex04_todo.js 를 그대로 옮긴 거예요. 맨 아래 TODO 자리에 코드를 더해 보세요.
// (버튼 <button id="clear"> 은 문제2.html 에 이미 있어요)

// ex04_todo.js : 데이터(배열) → 화면 그리기 → 이벤트로 데이터 바꾸고 다시 그리기
// 이 흐름이 10장 미니 프로젝트의 뼈대예요

let todos = [
  { id: 1, title: "JS 7장 읽기", done: false },
  { id: 2, title: "연습문제 풀기", done: false },
];
let nextId = 3;                                 // 다음 할 일 번호

const form = document.querySelector("#todo-form");   // 폼
const input = document.querySelector("#todo-input");   // 입력 칸
const list = document.querySelector("#todo-list");   // 목록 ul
const left = document.querySelector("#left");   // 남은 개수 자리

// ① 데이터를 보고 화면 전체를 다시 그리는 함수
function render() {
  list.textContent = "";                     // 목록 비우기
  for (const todo of todos) {
    const li = document.createElement("li");    // 할 일 한 줄

    const check = document.createElement("input");   // 체크 상자 만들기
    check.type = "checkbox";                    // input 종류 = checkbox
    check.checked = todo.done;                  // 끝난 일이면 체크된 채로
    check.addEventListener("change", () => toggle(todo.id));   // 완료 표시

    const span = document.createElement("span");   // 제목 글
    span.textContent = todo.title;              // 제목 넣기
    if (todo.done) span.className = "done";     // 끝난 일은 가운데 줄

    const del = document.createElement("button");   // 삭제 버튼
    del.textContent = "삭제";                   // 버튼 글자
    del.className = "ghost";                    // 흰 바탕 버튼 모양
    del.addEventListener("click", () => remove(todo.id));     // 삭제

    li.append(check, span, del);                // 세 개를 한 줄에
    list.append(li);                            // 줄을 목록에 붙이기
  }
  const count = todos.filter((t) => !t.done).length;  // 아직 안 끝난(!t.done) 것만 세기
  left.textContent = `남은 할 일: ${count}개`;   // 남은 개수 표시
}

// ② 데이터를 바꾸는 함수들 — 바꾼 뒤에는 항상 render()
function add(title) {
  todos.push({ id: nextId, title: title, done: false });
  nextId++;
  render();                                     // 다시 그리기
}

function toggle(id) {                           // 완료 바꾸기
  const todo = todos.find((t) => t.id === id);  // id 가 같은 할 일 하나 찾기
  todo.done = !todo.done;                    // 참 ↔ 거짓 뒤집기
  render();                                     // 다시 그리기
}

function remove(id) {                           // 지우기
  todos = todos.filter((t) => t.id !== id);  // 그 id 만 빼고 남기기
  render();                                     // 다시 그리기
}

// ③ 이벤트 연결
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const title = input.value.trim();
  if (title === "") return;                     // 빈 글이면 아무것도 안 해요
  add(title);                                   // 데이터에 추가 (+ 다시 그리기)
  input.value = "";                             // 입력 칸 비우기
});

// TODO 1: #clear 버튼을 찾아 click 이벤트를 달아요
// TODO 2: 눌리면 todos 를 '완료하지 않은 것만' 남긴 배열로 바꿔요 (filter)
// TODO 3: 데이터를 바꿨으니 화면을 다시 그려요

render();                                    // 처음 화면 그리기
