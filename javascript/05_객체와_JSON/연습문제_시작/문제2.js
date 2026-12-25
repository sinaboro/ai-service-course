// 문제2 : 서버에서 받은 JSON 글자를 객체로 바꿔 평균 점수 구하기
const text = '[{"name": "민지", "score": 90}, {"name": "준호", "score": 75}, {"name": "지수", "score": 83}]';

// TODO 1: JSON.parse(text) 로 JSON 글자를 객체 배열로 바꿔 students 에 담아요
let sum = 0;
// TODO 2: ① for...of 로 학생을 하나씩 꺼내 score 를 sum 에 더해요
//         ② 반복이 끝난 뒤 sum 을 학생 수 students.length 로 나눠 평균을 구해요
//         ③ .toFixed(1) 로 소수 첫째 자리까지 "평균: …점" 모양으로 출력해요

// ▶ 이렇게 나오면 성공
//   평균: 82.7점
