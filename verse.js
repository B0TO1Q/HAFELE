(function () {
  // Themed verses: seasons, the land, honest work, snow.
  // NLT wording: double-check each against a Bible app before launch.
  // Add more entries in the same format and the rotation picks them up.
  var VERSES = [
    { ref: "Genesis 8:22", text: "As long as the earth remains, there will be planting and harvest, cold and heat, summer and winter, day and night." },
    { ref: "Colossians 3:23", text: "Work willingly at whatever you do, as though you were working for the Lord rather than for people." },
    { ref: "Psalm 1:3", text: "They are like trees planted along the riverbank, bearing fruit each season. Their leaves never wither, and they prosper in all they do." },
    { ref: "Ecclesiastes 3:1", text: "For everything there is a season, a time for every activity under heaven." },
    { ref: "Galatians 6:9", text: "So let’s not get tired of doing what is good. At just the right time we will reap a harvest of blessing if we don’t give up." },
    { ref: "Proverbs 14:23", text: "Work brings profit, but mere talk leads to poverty!" },
    { ref: "Isaiah 1:18", text: "“Come now, let’s settle this,” says the LORD. “Though your sins are like scarlet, I will make them as white as snow.”" }
  ];

  var now = new Date();
  var day = Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 86400000);
  var v = VERSES[day % VERSES.length];
  var $ = function (id) { return document.getElementById(id); };

  $("hvotd-text").textContent = v.text;
  $("hvotd-ref").textContent = v.ref + " · NLT";

  var shareText = "“" + v.text + "” — " + v.ref + " (NLT)";
  var copyBtn = $("hvotd-copy");

  function done() {
    $("hvotd-status").textContent = "Verse copied";
    copyBtn.setAttribute("data-done", "");
    clearTimeout(done.t);
    done.t = setTimeout(function () {
      copyBtn.removeAttribute("data-done");
      $("hvotd-status").textContent = "";
    }, 1800);
  }
  function copy() {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(shareText).then(done);
    }
    var ta = document.createElement("textarea");
    ta.value = shareText;
    ta.style.position = "absolute"; ta.style.left = "-9999px";
    document.body.appendChild(ta); ta.select();
    try { document.execCommand("copy"); done(); } catch (e) {}
    document.body.removeChild(ta);
  }

  copyBtn.addEventListener("click", copy);
  $("hvotd-share").addEventListener("click", function () {
    if (navigator.share) {
      navigator.share({ title: "Verse of the Day", text: shareText, url: location.href }).catch(function () {});
    } else {
      copy();
    }
  });
})();
