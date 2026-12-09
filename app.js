// 1. Datos del carrusel del Hero Banner
const slides = [
  {
    tag: "LANZAMIENTOS · NUEVA GENERACIÓN",
    title: "Potencia sin límites<br />para tu trabajo.",
    desc: "Descubre las nuevas laptops ultradelgadas con procesadores de última generación y batería todo el día.",
    badge: "12 MSI sin interés"
  },
  {
    tag: "SONIDO INMERSIVO · AUDIO PRO",
    title: "Escucha cada nota<br />con claridad total.",
    desc: "Audífonos con cancelación activa de ruido y bocinas portátiles con hasta <strong class='text-white font-semibold'>30% de descuento</strong>.",
    badge: "hasta 30% OFF"
  },
  {
    tag: "TECH DAYS · EDICIÓN ESPECIAL",
    title: "Tecnología que<br />te lleva más lejos.",
    desc: "Estrena eso que quieres. Hoy es el mejor momento.<br />Hasta <strong class='text-white font-semibold'>40% de descuento</strong> en tecnología seleccionada.",
    badge: "hasta 40% OFF"
  }
];

let currentSlide = 2;
const dots = document.querySelectorAll('.slide-dot');
const heroTag = document.getElementById('heroTag');
const heroTitle = document.getElementById('heroTitle');
const heroDesc = document.getElementById('heroDesc');
const heroBadge = document.getElementById('heroBadge');

function updateSlide(index) {
  currentSlide = index;
  const slide = slides[index];
  heroTag.textContent = slide.tag;
  heroTitle.innerHTML = slide.title;
  heroDesc.innerHTML = slide.desc;
  heroBadge.textContent = slide.badge;

  dots.forEach((dot, i) => {
    if (i === index) {
      dot.classList.remove('w-2', 'h-2', 'bg-white/40');
      dot.classList.add('w-2.5', 'h-2.5', 'bg-white');
    } else {
      dot.classList.remove('w-2.5', 'h-2.5', 'bg-white');
      dot.classList.add('w-2', 'h-2', 'bg-white/40');
    }
  });
}

dots.forEach(dot => {
  dot.addEventListener('click', () => {
    updateSlide(Number(dot.dataset.slide));
  });
});

// 2. Buscador interactivo
document.getElementById('searchForm').addEventListener('submit', (e) => {
  e.preventDefault();
  const query = document.getElementById('searchInput').value.trim();
  if (query) {
    alert(`Buscando "${query}" en Techstore...`);
  }
});

// 3. Estado activo en la navegación
const navItems = document.querySelectorAll('.nav-item');
navItems.forEach(item => {
  item.addEventListener('click', () => {
    navItems.forEach(el => {
      el.classList.remove('font-semibold', 'text-[#4F46E5]', 'border-b-2', 'border-[#4F46E5]');
      el.classList.add('font-medium', 'text-slate-600');
    });
    item.classList.remove('font-medium', 'text-slate-600');
    item.classList.add('font-semibold', 'text-[#4F46E5]', 'border-b-2', 'border-[#4F46E5]');
  });
});

// 4. Botones de condiciones y carrito
document.getElementById('conditionsBtn').addEventListener('click', () => {
  alert('Promoción válida en productos seleccionados hasta agotar existencias.');
});

document.getElementById('cartBtn').addEventListener('click', () => {
  alert('Tienes 2 productos en tu carrito.');
});
