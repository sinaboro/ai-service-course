// 문제1 : 버튼을 누르면 data/quotes.json 을 불러와 무작위 명언 하나 보여 주기
// TODO 1: document.querySelector 로 상태 글 자리(#status)와 명언 자리(#quote)를 찾아 변수 status, quote 에 담아요

// TODO 2: ① 버튼(#btn)에 click 이벤트를 달아요. 안에서 await 를 쓰려면 async () => { … } 로 적어요
//         ② 먼저 status 에 "불러오는 중..." 을 보여 주고, try { … } catch (error) { … } 를 만들어요
//         ③ try 안: await fetch("../data/quotes.json") 으로 요청하고, response.ok 가 아니면 throw new Error(…) 로 오류를 내요
//         ④ await response.json() 으로 명언 배열을 받아요
//         ⑤ Math.floor(Math.random() * 배열.length) 로 무작위 번호를 만들어 명언 하나를 골라요
//         ⑥ quote 에 pick.text 와 pick.who 를 넣고, classList.remove("hidden") 으로 보이게 한 뒤, status 글을 지워요
//         ⑦ catch 안: status 에 "불러오지 못했어요: " 와 error.message 를 보여 주고 className 을 "error" 로 정해요
