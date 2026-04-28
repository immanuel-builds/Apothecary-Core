const synth = window.speechSynthesis;

function speak(text) {
    if (synth.speaking) {
        console.error('speechSynthesis.speaking');
        return;
    }
    const utterThis = new SpeechSynthesisUtterance(text);
    utterThis.onend = function (event) {
        console.log('SpeechSynthesisUtterance.onend');
    }
    utterThis.onerror = function (event) {
        console.error('SpeechSynthesisUtterance.onerror');
    }

    // Scholarly tone: lower pitch and slower rate
    utterThis.pitch = 0.8;
    utterThis.rate = 0.9;

    // Try to find a wise sounding voice (e.g., UK English)
    const voices = synth.getVoices();
    const wiseVoice = voices.find(v => v.lang.includes('en-GB') || v.name.includes('Google UK English Male'));
    if (wiseVoice) utterThis.voice = wiseVoice;

    synth.speak(utterThis);
}

// Add UI for voice in Learn modules
function initLearn() {
    const modules = [
        {title: "The Liver's Burden", text: "The liver is the body's primary apothecary. It metabolizes toxins through complex pathways, but even the strongest organ has its limits."},
        {title: "Metabolic Synergy", text: "When two substances compete for the same enzyme, a metabolic traffic jam occurs. This increases the concentration of both, leading to potential toxicity."}
    ];

    // Assuming a container in dashboard.html or similar
    const container = document.getElementById('learn-module');
    if (!container) return;

    container.innerHTML = `
        <div class="card">
            <h2>Apothecary Learn</h2>
            ${modules.map((m, i) => `
                <div class="card" style="border-left: 4px solid var(--safe)">
                    <h3>${m.title}</h3>
                    <p>${m.text}</p>
                    <button class="btn" onclick="speak('${m.text.replace(/'/g, "\\'")}')">Listen to Scholar</button>
                </div>
            `).join('')}
        </div>
    `;
}
