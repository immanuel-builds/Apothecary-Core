const quotes = [
    "The dose makes the poison. — Paracelsus",
    "Medicine is a science of uncertainty and an art of probability. — William Osler",
    "First, do no harm.",
    "Nature alone cures. — Florence Nightingale",
    "Where the art of medicine is loved, there is also a love of humanity. — Hippocrates"
];

function displayPhilosophy() {
    const footer = document.querySelector('footer span');
    if (footer) {
        const quote = quotes[Math.floor(Math.random() * quotes.length)];
        const el = document.createElement('p');
        el.className = 'text-[9px] text-outline-variant italic mt-2 text-center w-full';
        el.innerText = quote;
        footer.parentElement.appendChild(el);
    }
}

document.addEventListener('DOMContentLoaded', displayPhilosophy);
