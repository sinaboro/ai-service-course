// 문제2 : 방명록을 최신 글(번호가 큰 것)부터 보여 주고, 글 수 표시하기
const API = "";

// TODO 1: ① 글 목록을 불러와 그리는 함수를 만들어요: async function load() { … } (TODO 2, 3 도 이 함수 안에 써요)
//         ② await fetch(`${API}/api/messages`) 로 요청하고 await response.json() 으로 글 배열 messages 를 받아요

// TODO 2: ① messages.reverse() 로 순서를 거꾸로 바꿔요 (나중에 쓴 글이 배열 뒤에 있어요)
//         ② #count 자리의 textContent 에 "글 …개 · 최신 글부터" 를 넣어요 (개수는 messages.length)

// TODO 3: ① #list 를 찾아 두고, for...of 로 글을 하나씩 꺼내요
//         ② document.createElement("li") 로 한 줄을 만들고, textContent 에 "번호. 이름: 남길 말" 을 넣어요 (m.id, m.name, m.text)
//         ③ list.append(li) 로 목록에 붙여요

// TODO 4: 함수 밖에서 load() 를 불러 페이지를 열면 바로 보이게 해요
