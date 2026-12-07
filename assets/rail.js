// Screenshot rail: a native horizontal swipe strip. Vertical scrolling always stays with the page;
// swipes, trackpads, shift+wheel and the prev/next buttons move the rail.
(function () {
  var hero = document.querySelector("[data-hero]");
  var rail = document.querySelector("[data-rail]");
  if (!hero || !rail) return;

  var cards = Array.prototype.slice.call(rail.children);
  var count = document.querySelector("[data-count]");
  var indexEl = document.querySelector("[data-index]");
  var togoEl = document.querySelector("[data-togo-text]");
  var prev = document.querySelector("[data-prev]");
  var next = document.querySelector("[data-next]");
  var current = 0;
  var ticking = false;

  function leftEdge() {
    return cards[0].offsetLeft;
  }

  function maxX() {
    return Math.max(0, rail.scrollWidth - rail.clientWidth);
  }

  function cardOffset(i) {
    return Math.min(maxX(), Math.max(0, cards[i].offsetLeft - leftEdge()));
  }

  function update() {
    ticking = false;
    var x = rail.scrollLeft;
    // Current card: the last one whose left edge has reached the rail's start.
    var i = 0;
    for (var k = 0; k < cards.length; k++) {
      if (cardOffset(k) <= x + 40) i = k;
    }
    if (maxX() > 0 && x >= maxX() - 2) i = cards.length - 1;
    setCurrent(i);
  }

  function setCurrent(i) {
    if (i === current && indexEl.textContent === String(i + 1)) return;
    current = i;
    var left = cards.length - 1 - i;
    indexEl.textContent = String(i + 1);
    togoEl.textContent = left > 0 ? count.getAttribute("data-togo").replace("{n}", left) : count.getAttribute("data-done");
    prev.disabled = i === 0;
    next.disabled = i === cards.length - 1;
  }

  function goTo(i, smooth) {
    i = Math.max(0, Math.min(cards.length - 1, i));
    rail.scrollTo({ left: cardOffset(i), behavior: smooth ? "smooth" : "auto" });
    if (!smooth) hero.scrollIntoView();
  }

  function onScroll() {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(update);
    }
  }

  function fromHash(smooth) {
    var id = decodeURIComponent(location.hash.slice(1));
    if (!id) return;
    for (var i = 0; i < cards.length; i++) {
      if (cards[i].id === id) {
        goTo(i, smooth);
        return;
      }
    }
  }

  prev.addEventListener("click", function () { goTo(current - 1, true); });
  next.addEventListener("click", function () { goTo(current + 1, true); });
  rail.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", update);
  window.addEventListener("hashchange", function () { fromHash(true); });

  update();
  window.addEventListener("load", function () {
    update();
    fromHash(false);
  });
})();
