// Screenshot rail. On wide screens the hero stays pinned and vertical scrolling moves the
// rail sideways; elsewhere (and with reduced motion) the rail is a native swipe strip.
(function () {
  var root = document.documentElement;
  var track = document.querySelector("[data-track]");
  var hero = document.querySelector("[data-hero]");
  var rail = document.querySelector("[data-rail]");
  if (!track || !hero || !rail) return;

  var cards = Array.prototype.slice.call(rail.children);
  var count = document.querySelector("[data-count]");
  var indexEl = document.querySelector("[data-index]");
  var togoEl = document.querySelector("[data-togo-text]");
  var prev = document.querySelector("[data-prev]");
  var next = document.querySelector("[data-next]");
  var mq = window.matchMedia("(min-width: 900px) and (min-height: 760px) and (prefers-reduced-motion: no-preference)");
  var pinned = false;
  var overflow = 0;
  var current = 0;
  var ticking = false;

  function leftEdge() {
    return cards[0].offsetLeft;
  }

  function maxX() {
    return pinned ? overflow : Math.max(0, rail.scrollWidth - rail.clientWidth);
  }

  function cardOffset(i) {
    return Math.min(maxX(), Math.max(0, cards[i].offsetLeft - leftEdge()));
  }

  function setup() {
    pinned = mq.matches;
    root.classList.toggle("pinned", pinned);
    rail.style.transform = "";
    if (pinned) {
      overflow = Math.max(0, rail.scrollWidth - window.innerWidth);
      track.style.height = hero.offsetHeight + overflow + "px";
    } else {
      overflow = 0;
      track.style.height = "";
    }
    update();
  }

  function progressX() {
    if (pinned) {
      var y = window.scrollY - track.offsetTop;
      return Math.min(overflow, Math.max(0, y));
    }
    return rail.scrollLeft;
  }

  function update() {
    ticking = false;
    var x = progressX();
    if (pinned) rail.style.transform = "translate3d(" + -x + "px,0,0)";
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
    var behavior = smooth ? "smooth" : "auto";
    if (pinned) {
      window.scrollTo({ top: track.offsetTop + cardOffset(i), behavior: behavior });
    } else {
      rail.scrollTo({ left: cards[i].offsetLeft - leftEdge(), behavior: behavior });
      if (!smooth) hero.scrollIntoView();
    }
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
  window.addEventListener("scroll", onScroll, { passive: true });
  rail.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", setup);
  if (mq.addEventListener) mq.addEventListener("change", setup);
  window.addEventListener("hashchange", function () { fromHash(true); });

  setup();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(setup);
  window.addEventListener("load", function () {
    setup();
    fromHash(false);
  });
})();
