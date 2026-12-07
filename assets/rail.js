// Screenshot rail: a native horizontal swipe strip. Vertical scrolling always stays with the page;
// swipes, trackpads, shift+wheel, arrow keys and the scroll indicator move the rail.
(function () {
  var hero = document.querySelector("[data-hero]");
  var rail = document.querySelector("[data-rail]");
  var scroller = document.querySelector("[data-scroller]");
  var thumb = document.querySelector("[data-thumb]");
  if (!hero || !rail || !scroller || !thumb) return;

  var cards = Array.prototype.slice.call(rail.children);
  var ticking = false;
  var drag = null;

  function maxX() {
    return Math.max(0, rail.scrollWidth - rail.clientWidth);
  }

  // Thumb width is the visible share of the rail; its position follows scrollLeft.
  function update() {
    ticking = false;
    var max = maxX();
    scroller.hidden = max <= 0;
    if (max <= 0) return;
    var track = scroller.clientWidth;
    var w = Math.max(40, track * rail.clientWidth / rail.scrollWidth);
    thumb.style.width = w + "px";
    thumb.style.transform = "translateX(" + (track - w) * (rail.scrollLeft / max) + "px)";
  }

  function onScroll() {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(update);
    }
  }

  // Maps a pointer x on the track to a rail scroll position.
  function scrollFor(clientX, grabOffset) {
    var box = scroller.getBoundingClientRect();
    var w = thumb.offsetWidth;
    var ratio = (clientX - box.left - grabOffset) / Math.max(1, box.width - w);
    return Math.min(1, Math.max(0, ratio)) * maxX();
  }

  scroller.addEventListener("pointerdown", function (ev) {
    if (ev.button !== 0) return;
    var t = thumb.getBoundingClientRect();
    var onThumb = ev.clientX >= t.left && ev.clientX <= t.right;
    // Grabbing the thumb keeps the grab point; clicking the track centres the thumb there.
    drag = { offset: onThumb ? ev.clientX - t.left : t.width / 2 };
    scroller.classList.add("dragging");
    scroller.setPointerCapture(ev.pointerId);
    rail.style.scrollSnapType = "none";
    rail.scrollTo({ left: scrollFor(ev.clientX, drag.offset), behavior: onThumb ? "auto" : "smooth" });
    ev.preventDefault();
  });
  scroller.addEventListener("pointermove", function (ev) {
    if (!drag) return;
    rail.scrollLeft = scrollFor(ev.clientX, drag.offset);
  });
  function endDrag() {
    if (!drag) return;
    drag = null;
    scroller.classList.remove("dragging");
    rail.style.scrollSnapType = "";
  }
  scroller.addEventListener("pointerup", endDrag);
  scroller.addEventListener("pointercancel", endDrag);

  function fromHash() {
    var id = decodeURIComponent(location.hash.slice(1));
    if (!id) return;
    for (var i = 0; i < cards.length; i++) {
      if (cards[i].id === id) {
        rail.scrollTo({ left: Math.min(maxX(), cards[i].offsetLeft - cards[0].offsetLeft) });
        hero.scrollIntoView();
        return;
      }
    }
  }

  rail.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  window.addEventListener("hashchange", fromHash);

  update();
  window.addEventListener("load", function () {
    update();
    fromHash();
  });
})();
