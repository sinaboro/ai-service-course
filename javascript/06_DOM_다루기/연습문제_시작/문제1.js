// 문제1 : 팀원 배열로 카드 그리기 (이름은 h2, 역할은 p)
const team = [
  { name: "김민지", role: "화면 담당" },
  { name: "이준호", role: "서버 담당" },
  { name: "박지수", role: "AI 모델 담당" },     // 팀원 하나 = 객체
];

// TODO 1: ① document.querySelector("#team") 으로 카드를 넣을 자리를 찾아 box 에 담아요
//         ② for...of 로 team 에서 팀원을 하나씩 꺼내요
//         ③ document.createElement("article") 로 카드를 만들고 className 을 "card" 로 정해요
//         ④ h2 를 만들어 textContent 에 이름을, p 를 만들어 textContent 에 역할을 넣어요
//         ⑤ card.append(h2, p) 로 카드에 넣고, box.append(card) 로 화면에 붙여요
//         ⑥ 브라우저에서 카드 3개가 보이면 성공이에요
