/**
 * auth.js
 * Lighthouse 측정 전 로그인을 수행하는 Puppeteer 스크립트
 */
module.exports = async (browser, context) => {
  const page = await browser.newPage();

  const loginUrl = process.env.LOGIN_URL || 'https://qaproject.elice.io/login';
  await page.goto(loginUrl);

  await page.waitForSelector('input[name="loginId"]');
  await page.type('input[name="loginId"]', process.env.LHCI_USER_ID);

  await page.type('input[name="password"]', process.env.LHCI_USER_PW);

  const loginButton = await page.waitForSelector('xpath///button[normalize-space()="Login"]');
  await loginButton.click();

  await page.waitForSelector('button.MuiAvatar-root', { timeout: 10000 });

  await page.close();
};