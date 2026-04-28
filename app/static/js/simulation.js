// Integrated Simulation UI
let playbackInterval = null;

function updateTimeDisplay(val) {
    document.getElementById('time-display').innerText = `T+ ${String(val).padStart(2, '0')}h`;
}

function togglePlayback() {
    const slider = document.getElementById('time-slider');
    const btn = document.getElementById('play-btn');
    if (playbackInterval) {
        clearInterval(playbackInterval);
        playbackInterval = null;
        btn.innerText = 'play_arrow';
    } else {
        btn.innerText = 'pause';
        playbackInterval = setInterval(() => {
            let next = parseInt(slider.value) + 1;
            if (next > 48) next = 0;
            slider.value = next;
            updateTimeDisplay(next);
            runSimulation();
        }, 300);
    }
}

async function runSimulation() {
    if (selectedSubstances.length === 0) {
        alert("Please select substances in the Lab first to build a scenario.");
        return;
    }

    const timeSliderValue = document.getElementById('time-slider').value;
    const scenarios = selectedSubstances.map((s, i) => ({
        substance_id: s.id,
        dose: 100,
        time_offset: i * 4 // Example stagger
    }));

    const response = await fetch('/simulate', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({scenarios})
    });

    const results = await response.json();
    const outputDiv = document.getElementById('simulation-output');
    const gaugesDiv = document.getElementById('organ-gauges');
    document.getElementById('organ-load-ledger').classList.remove('hidden');

    outputDiv.innerHTML = `
        <div class="bg-surface-container border border-outline-variant p-10 rounded-lg h-full relative overflow-hidden">
            <div class="parchment-overlay opacity-5"></div>
            <h2 class="text-2xl font-serif text-on-surface-variant mb-2">Concentration Curves</h2>
            <span class="text-[10px] uppercase tracking-widest text-outline">Plasma Level vs. Absorption Rate (at T+ ${timeSliderValue}h)</span>

            <div class="mt-12 h-64 flex items-end gap-1">
                ${results[0].data.concentrations.filter((_,i) => i % 2 === 0).map(c => `
                    <div class="flex-1 bg-primary/20 hover:bg-primary/50 transition-colors relative group" style="height: ${c}%">
                    </div>
                `).join('')}
            </div>
        </div>
    `;

    const organLoads = {};
    results.forEach(r => {
        const organ = r.data.organ || 'General';
        // Get concentration at specific time based on slider
        const idx = Math.min(parseInt(timeSliderValue), r.data.organ_load.length - 1);
        organLoads[organ] = (organLoads[organ] || 0) + r.data.organ_load[idx];
    });

    gaugesDiv.innerHTML = Object.entries(organLoads).map(([organ, load]) => `
        <div class="space-y-2">
            <div class="flex justify-between text-xs font-serif uppercase tracking-widest">
                <span>${organ}</span>
                <span class="text-primary">${Math.min(load, 100).toFixed(0)}%</span>
            </div>
            <div class="h-1.5 w-full bg-stone-800 rounded-full overflow-hidden">
                <div class="h-full bg-primary-container" style="width: ${Math.min(load, 100)}%"></div>
            </div>
        </div>
    `).join('');

    // Update Organ Heatmap
    document.querySelectorAll('[id^="organ-"]').forEach(el => el.setAttribute('fill', 'transparent'));
    Object.entries(organLoads).forEach(([organ, load]) => {
        const target = document.getElementById('organ-' + organ.toLowerCase());
        if (target) {
            const intensity = Math.min(load / 100, 1.0);
            target.setAttribute('fill', `rgba(255, 180, 171, ${intensity})`);
        }
    });

    if (window.Animations) Animations.animateCards('#simulation-output .bg-surface-container');
}
