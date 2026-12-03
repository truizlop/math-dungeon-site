(() => {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const seen = new IntersectionObserver((entries) => {
    for (const e of entries) if (e.isIntersecting) { e.target.classList.add("in"); seen.unobserve(e.target); }
  }, { threshold: 0.15 });
  document.querySelectorAll(".reveal").forEach((el) => seen.observe(el));

  const video = document.querySelector(".device video");
  if (video) {
    if (reduce) { video.removeAttribute("autoplay"); video.pause(); video.controls = true; }
    else new IntersectionObserver(([e]) => { e.isIntersecting ? video.play().catch(() => {}) : video.pause(); }).observe(video);
  }

  const demo = document.querySelector(".demo");
  if (!demo || reduce) return;
  const q = demo.querySelector(".demo-q"), chests = [...demo.querySelectorAll(".chests span")], plus = demo.querySelector(".demo-plus");
  const rounds = [["7 × 8", 56, [54, 48, 63]], ["9 + 6", 15, [14, 16, 13]], ["12 − 5", 7, [6, 8, 9]], ["6 × 4", 24, [28, 20, 18]], ["8 + 9", 17, [16, 18, 15]]];
  let i = 0;
  const show = () => {
    const [text, answer, wrong] = rounds[i++ % rounds.length];
    const values = [...wrong];
    values.splice(i % 4, 0, answer);
    q.textContent = text + " = ?";
    chests.forEach((c, k) => { c.textContent = values[k]; c.classList.remove("hit"); });
    setTimeout(() => {
      chests[values.indexOf(answer)].classList.add("hit");
      q.textContent = text + " = " + answer;
      plus.classList.remove("show"); void plus.offsetWidth; plus.classList.add("show");
    }, 1400);
  };
  show();
  setInterval(show, 2800);
})();
