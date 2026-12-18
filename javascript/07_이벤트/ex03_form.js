// ex03_form.js : 폼을 제출할 때(submit 이벤트) 페이지 이동을 막고, 입력값으로 목록 만들기

const form = document.querySelector("#add-form");
const input = document.querySelector("#item");
const list = document.querySelector("#list");
const message = document.querySelector("#message");   // 안내 글을 쓸 곳

form.addEventListener("submit", (event) => {    // submit = 폼을 제출할 때
  // ⭐ 폼은 제출하면 페이지가 새로고침돼요. 그걸 막아요
  event.preventDefault();

  const text = input.value.trim();
  if (text === "") {                        // 2장 빈 값 검사
    message.textContent = "살 것을 입력해 주세요";   // 안내 글
    message.className = "error";                // .error = 빨간 글씨
    return;                                 // 함수를 여기서 끝내요
  }

  const li = document.createElement("li"); // 6장 태그 만들기
  li.textContent = text;                        // 글은 textContent 로
  list.append(li);                              // 목록에 붙이기

  message.textContent = `"${text}" 를 추가했어요`;   // 추가 안내
  message.className = "ok";                     // .ok = 초록 글씨
  input.value = "";                         // 입력칸 비우기
  input.focus();                            // 다시 입력하기 편하게 커서 두기
});
