const path = require('path');
require('dotenv').config({ path: path.join(process.cwd(), '.env') });

module.exports = async (browser, context) => {
  console.log('🔵 [Auth] 스크립트 시작');
  const page = await browser.newPage();

  // 1. PC 해상도 설정 (1920x1080)
  console.log('🔵 [Auth] 해상도 1920x1080 설정');
  await page.setViewport({ width: 1920, height: 1080 });

  try {
    const loginUrl = process.env.LOGIN_URL || 'https://qaproject.elice.io/login';
    console.log(`🔵 [Auth] 페이지 이동: ${loginUrl}`);
    await page.goto(loginUrl, { waitUntil: 'networkidle0' });

    console.log('🔵 [Auth] (로그인 전) 팝업 대기 및 닫기 시도');
    await new Promise(r => setTimeout(r, 5000));
    await page.keyboard.press('Escape');
    await new Promise(r => setTimeout(r, 1000));

    console.log('🔵 [Auth] 아이디 입력');
    try { await page.click('input[name="loginId"]'); } catch (e) {}
    await page.type('input[name="loginId"]', process.env.QATRACK_USERNAME || '');

    console.log('🔵 [Auth] 비밀번호 입력');
    await page.type('input[name="password"]', process.env.QATRACK_PASSWORD || '');

    console.log('🔵 [Auth] 로그인 버튼 클릭');
    const loginButton = await page.waitForSelector('xpath///button[normalize-space()="Login"]');
    await loginButton.click();

    console.log('🔵 [Auth] 메인 페이지 로딩 대기');
    await page.waitForSelector('button.MuiAvatar-root', { timeout: 15000 });
    
    console.log('🔵 [Auth] (로그인 후) 메인 팝업 닫기 시도');
    await new Promise(r => setTimeout(r, 5000)); // 팝업 뜰 시간 살짝 대기
    await page.keyboard.press('Escape');
    await new Promise(r => setTimeout(r, 500));

    console.log('🟢 [Auth] 로그인 및 팝업 처리 완료');

  } catch (e) {
    console.error('🔴 [Auth] 에러 발생:', e);
    throw e;
  } finally {
    await page.close();
  }
};