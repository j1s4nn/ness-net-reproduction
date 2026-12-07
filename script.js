const stage = document.querySelector(".hero-stage");
const front = document.querySelector(".card-front");

if (stage && front) {
  stage.addEventListener("mousemove", (event) => {
    const rect = stage.getBoundingClientRect();
    const x = (event.clientX - rect.left) / rect.width - 0.5;
    const y = (event.clientY - rect.top) / rect.height - 0.5;
    stage.style.setProperty("--ry", `${x * 10}deg`);
    stage.style.setProperty("--rx", `${-y * 10}deg`);
  });
  stage.addEventListener("mouseleave", () => {
    stage.style.setProperty("--ry", "0deg");
    stage.style.setProperty("--rx", "0deg");
  });
}
