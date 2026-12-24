// 광고 성과 측정. 버튼 자리는 주소로 구분하므로 페이지 문구가 바뀌어도 그대로 센다.
// AD = 구글애즈 태그 번호, LABEL = 전환 액션마다 구글애즈가 준 라벨. 이름은 구글애즈 목표 > 전환에 있다.
(() => {
  const AD = 'AW-17811001768', LABEL = {
    apply: 'Xjp3CJ74ytMdEKij-axC',   // 원서접수
    call: 'Syc_CKf4ytMdEKij-axC',    // 전화
    guide: 'lWSFCKH4ytMdEKij-axC',   // 모집요강
    dept: 'w84bCKT4ytMdEKij-axC',    // 학과 소개
    stay: 'WkvKCKr4ytMdEKij-axC',    // 30초 이상 봄
  };
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { dataLayer.push(arguments); };
  gtag('js', new Date()); gtag('config', AD);
  document.head.append(Object.assign(document.createElement('script'), { async: true, src: 'https://www.googletagmanager.com/gtag/js?id=' + AD }));

  const sent = new Set();   // 한 번 열어서 여러 번 눌러도 1회
  const send = k => { if (!LABEL[k] || sent.has(k)) return; sent.add(k); gtag('event', 'conversion', { send_to: AD + '/' + LABEL[k], transport_type: 'beacon' }); };
  const kind = h => h.startsWith('tel:') ? 'call' : h.includes('/sub11/sub01.php') ? 'apply' : h.includes('guideLine.php') ? 'guide' : h.includes('early.bist.ac.kr') ? 'dept' : '';
  document.addEventListener('click', e => { const a = e.target.closest('a[href]'); if (a) send(kind(a.getAttribute('href'))); }, true);

  let sec = 0; const id = setInterval(() => { if (document.visibilityState === 'visible' && ++sec >= 30) { clearInterval(id); send('stay'); } }, 1000);   // 화면에 떠 있던 시간만 30초
})();
