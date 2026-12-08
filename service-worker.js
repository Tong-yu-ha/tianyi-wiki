// Service Worker：天翼知识库离线缓存（断网可用）
const CACHE = "tianyi-v3";
const ASSETS = ["./", "./index.html", "./quiz.html", "./interview.html", "./stories.html", "./动手.html",
  "./style.css", "./courses/01-工程力学.html", "./courses/02-电路分析.html", "./courses/03-模拟电子技术.html",
  "./courses/04-数字电子技术.html", "./courses/05-机械制图与CAD.html", "./courses/06-机械设计基础.html",
  "./courses/07-机械制造技术.html", "./courses/08-机械精度设计.html", "./courses/09-电机与拖动.html",
  "./courses/10-传感器与检测.html", "./courses/11-液压气压传动.html", "./courses/12-PLC应用技术.html",
  "./courses/13-电气控制技术.html", "./courses/14-机电一体化系统.html", "./courses/15-数控技术.html",
  "./courses/16-机器人技术.html", "./courses/17-C语言与单片机.html", "./courses/18-机器视觉.html",
  "./courses/19-组态与HMI.html", "./digital-twin/index.html"];
self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  e.respondWith(
    caches.match(e.request).then(hit =>
      hit || fetch(e.request).then(res => {
        const copy = res.clone();
        caches.open(CACHE).then(c => c.put(e.request, copy));
        return res;
      }).catch(() => caches.match("./index.html"))
    )
  );
});
