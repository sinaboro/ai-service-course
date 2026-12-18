// 문제1 정답: 팀원 배열로 카드 그리기 (이름은 h2, 역할은 p)
const team = [
  { name: "김민지", role: "화면 담당" },
  { name: "이준호", role: "서버 담당" },
  { name: "박지수", role: "AI 모델 담당" },     // 팀원 하나 = 객체
];

const box = document.querySelector("#team");    // 카드를 넣을 section
for (const m of team) {                         // 팀원 하나씩
  const card = document.createElement("article");   // 카드 = article 태그
  card.className = "card";                      // .card 모양 입히기
  const h2 = document.createElement("h2");      // 이름 태그
  h2.textContent = m.name;                      // 이름 넣기
  const p = document.createElement("p");        // 역할 문단
  p.textContent = m.role;                       // 역할 넣기
  card.append(h2, p);                           // 제목 · 문단을 카드에
  box.append(card);                             // 카드를 화면에
}
