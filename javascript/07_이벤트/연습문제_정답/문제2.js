// 문제2 정답: ex04_todo.js 에 "완료한 일 모두 지우기" 버튼 더하기
let todos = [
  { id: 1, title: "JS 7장 읽기", done: true },
  { id: 2, title: "연습문제 풀기", done: false },
];
let nextId = 3;                                 // 다음 할 일 번호

const list = document.querySelector("#todo-list");   // 목록 ul
const left = document.querySelector("#left");   // 남은 개수 자리
const input = document.querySelector("#todo-input");   // 입력 칸

function render() {                             // 데이터 → 화면 다시 그리기
  list.textContent = "";                        // 목록 비우기
  for (const todo of todos) {                   // 할 일 하나씩
    const li = document.createElement("li");    // 할 일 한 줄
    const check = document.createElement("input");   // 체크 상자
    check.type = "checkbox";                    // input 종류 = checkbox
    check.checked = todo.done;                  // 끝난 일이면 체크된 채로
    check.addEventListener("change", () => {    // 체크하면
      todo.done = !todo.done;                   // 완료 ↔ 미완료 뒤집기
      render();                                 // 다시 그리기
    });
    const span = document.createElement("span");   // 제목 글
    span.textContent = todo.title;              // 제목 넣기
    if (todo.done) span.className = "done";     // 끝난 일은 가운데 줄
    li.append(check, span);                     // 두 개를 한 줄에
    list.append(li);                            // 줄을 목록에 붙이기
  }
  left.textContent = `남은 할 일: ${todos.filter((t) => !t.done).length}개`;  // 안 끝난 것만 세기
}

document.querySelector("#todo-form").addEventListener("submit", (event) => {
  event.preventDefault();                       // 페이지 새로고침 막기
  const title = input.value.trim();             // 앞뒤 빈칸 없애기
  if (title === "") return;                     // 빈 글이면 그만
  todos.push({ id: nextId++, title: title, done: false });   // nextId++: 쓰고 나서 1 늘리기
  input.value = "";                             // 입력 칸 비우기
  render();                                     // 다시 그리기
});

// ⭐ 새로 더한 부분: 완료하지 않은 것만 남기기
document.querySelector("#clear").addEventListener("click", () => {
  todos = todos.filter((t) => !t.done);  // 안 끝난 것만 남기기 = 완료 항목 지우기
  render();
});

render();                                       // 처음 화면 그리기
