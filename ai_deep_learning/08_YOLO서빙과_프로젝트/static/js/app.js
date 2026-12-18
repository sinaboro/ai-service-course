// FloatWatch 화면 동작: 폼을 서버로 보내고, 받은 결과로 화면 바꾸기
const form = document.querySelector('#detect-form');
const statusText = document.querySelector('#status');
const resultImg = document.querySelector('#result-img');
const caption = document.querySelector('#result-caption');   // 결과 그림 아래 설명 글
const rows = document.querySelector('#result-rows');   // 결과 표의 tbody

function setStatus(message, isError = false) {   // 상태 글 바꾸기 함수
  statusText.textContent = message;             // 글 바꾸기
  statusText.classList.toggle('error', isError);   // isError 가 true 면 빨간 글씨
}

function showResult(data) {                     // 서버 결과로 화면 채우기
  resultImg.src = data.image;                              // 서버가 그린 결과 이미지
  resultImg.alt = '탐지 결과: 객체 ' + data.count + '개';
  caption.textContent = '객체 ' + data.count + '개 탐지 · 처리 시간 ' + data.seconds + '초';
  rows.replaceChildren();                                  // 표 비우기
  for (const b of data.boxes) {                 // 찾은 상자 하나씩
    const tr = document.createElement('tr');    // 표의 한 줄
    for (const text of [b.class, b.conf.toFixed(2)]) {   // [종류, 신뢰도 소수 둘째 자리]
      const td = document.createElement('td');   // 표의 한 칸
      td.textContent = text;                               // textContent: 글자로만 넣기 (안전)
      tr.append(td);                            // 칸을 줄에 붙이기
    }
    rows.append(tr);                            // 줄을 표에 붙이기
  }
}

async function send(formData) {                 // 서버로 보내는 함수 (await 를 쓰니 async)
  setStatus('탐지 중...');                      // 기다리는 동안 안내
  try {
    const res = await fetch('/detect', { method: 'POST', body: formData });
    const data = await res.json();              // 응답 JSON → 객체
    if (!res.ok) {                              // 서버가 오류로 답하면
      setStatus('오류: ' + data.detail, true);   // 서버가 보낸 오류 이유
      return;
    }
    showResult(data);                           // 결과 그리기
    setStatus('완료!');                         // 끝 안내
  } catch (err) {
    setStatus('서버에 연결할 수 없어요. 서버가 켜져 있나요?', true);
  }
}

form.addEventListener('submit', (event) => {    // [탐지하기] 를 누르면
  event.preventDefault();                                  // 페이지 이동 막기
  send(new FormData(form));                                // file, conf 를 그대로 담기
});

document.querySelector('#sample-btn').addEventListener('click', async () => {
  const blob = await (await fetch('/static/images/sample.png')).blob();
  const formData = new FormData();              // 빈 폼 데이터
  formData.append('file', blob, 'sample.png');   // 파일 칸에 샘플 넣기
  formData.append('conf', document.querySelector('#conf').value);   // 신뢰도 기준값도 함께
  send(formData);                               // 위의 send 로 보내기
});

// 주소 끝에 ?sample 을 붙여 열면 샘플을 자동으로 탐지 (교안 캡처용)
if (new URLSearchParams(location.search).has('sample')) {
  document.querySelector('#sample-btn').click();
}
