document.documentElement.classList.add("js");

const revealElements = document.querySelectorAll(".reveal");

if (!("IntersectionObserver" in window)) {
  revealElements.forEach((el) => el.classList.add("is-visible"));
} else {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0, rootMargin: "0px 0px -8% 0px" }
  );

  revealElements.forEach((el, idx) => {
    el.style.transitionDelay = `${idx * 60}ms`;

    if (el.getBoundingClientRect().top <= window.innerHeight) {
      el.classList.add("is-visible");
      return;
    }

    observer.observe(el);
  });
}
