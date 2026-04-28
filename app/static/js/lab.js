let selectedSubstances = [];
let currentDepth = 'eli5';

function setDepth(depth) {
    currentDepth = depth;
    document.querySelectorAll('[id^="depth-"]').forEach(btn => {
        btn.classList.remove('bg-primary-container', 'text-stone-950');
        btn.classList.add('text-outline');
    });
    const active = document.getElementById('depth-' + depth);
    active.classList.add('bg-primary-container', 'text-stone-950');
    active.classList.remove('text-outline');
    if (selectedSubstances.length >= 2) analyzeInteractions();
}

document.getElementById('substance-search')?.addEventListener('input', async (e) => {
    const query = e.target.value.toLowerCase();
    if (query.length < 2) {
        document.getElementById('search-results').innerHTML = '';
        return;
    }

    const response = await SmartCache.fetch('/substances');
    const substances = await response.json();
    const filtered = substances.filter(s => s.name.toLowerCase().includes(query)).slice(0, 8);

    const resultsDiv = document.getElementById('search-results');
    resultsDiv.innerHTML = filtered.map(s => `
        <div class="px-4 py-3 hover:bg-surface-container-highest cursor-pointer text-sm border-b border-outline-variant/30" onclick="addSubstance(${s.id}, '${s.name}')">
            ${s.name} <span class="text-[10px] text-outline ml-2">${s.category.toUpperCase()}</span>
        </div>
    `).join('');
});

function addSubstance(id, name) {
    if (!selectedSubstances.find(s => s.id === id)) {
        selectedSubstances.push({id, name});
        renderSelected();
    }
    document.getElementById('substance-search').value = '';
    document.getElementById('search-results').innerHTML = '';
}

function renderSelected() {
    const div = document.getElementById('selected-substances');
    div.innerHTML = selectedSubstances.map(s => `
        <div class="px-3 py-1.5 bg-[#1a1a1a] border border-amber-200/30 rounded-full flex items-center gap-2 group">
            <span class="text-[10px] text-amber-200 uppercase tracking-widest">${s.name}</span>
            <span class="material-symbols-outlined text-[14px] text-stone-500 cursor-pointer hover:text-amber-200" onclick="removeSubstance(${s.id})">close</span>
        </div>
    `).join('');
    if (window.Animations) Animations.animateStagger('#selected-substances > div');
}

function removeSubstance(id) {
    selectedSubstances = selectedSubstances.filter(s => s.id !== id);
    renderSelected();
}

async function analyzeInteractions() {
    if (selectedSubstances.length < 2) {
        alert("Consulting the archives requires at least two compounds.");
        return;
    }

    const resultsDiv = document.getElementById('analysis-results');
    resultsDiv.innerHTML = `
        <div class="flex flex-col items-center justify-center p-20 text-center">
            <div class="w-12 h-12 border-2 border-primary-container border-t-transparent rounded-full animate-spin mb-6"></div>
            <p class="font-serif italic text-primary-container">Consulting 19th-century archives...</p>
        </div>
    `;

    const response = await fetch('/analyze', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({substance_ids: selectedSubstances.map(s => s.id)})
    });

    const data = await response.json();

    const riskColor = data.overall_risk > 0.6 ? 'error' : (data.overall_risk > 0.3 ? 'primary' : 'primary-container');
    const riskLabel = data.overall_risk > 0.6 ? 'HIGH RISK' : (data.overall_risk > 0.3 ? 'MONITOR' : 'SAFE');

    // Reasoning Visualizer
    const reasonDiv = document.getElementById('reasoning-visualizer');
    if (reasonDiv) {
        reasonDiv.classList.remove('hidden');
        reasonDiv.innerHTML = `
            <div class="bg-surface-container border border-outline-variant p-8 rounded-lg">
                <h3 class="font-serif text-xl mb-6">Reasoning Path</h3>
                <div class="space-y-4">
                    ${data.reasoning.map((r, i) => `
                        <div class="flex gap-4 items-center animate-stagger">
                            <span class="text-[10px] text-outline">0${i+1}</span>
                            <p class="text-xs font-mono text-primary-container">${r}</p>
                        </div>
                    `).join('')}
                </div>
            </div>
        `;
    }

    resultsDiv.innerHTML = `
        <section class="bg-[#1a1a1a] border border-[#2d2d2d] p-10 relative rounded-lg shadow-2xl animate-fade">
            <div class="parchment-overlay opacity-5"></div>
            <div class="flex justify-between items-start mb-12">
                <div class="space-y-1">
                    <span class="text-[10px] uppercase tracking-widest text-stone-500">Status Ledger</span>
                    <h2 class="text-5xl font-serif text-${riskColor === 'error' ? '#ffb4ab' : (riskColor === 'primary' ? '#f2ca50' : '#d4af37')} leading-none tracking-tight">${riskLabel}</h2>
                </div>
                <div class="p-3 border border-outline-variant rounded-lg">
                    <span class="material-symbols-outlined text-outline text-3xl">warning</span>
                </div>
            </div>

            <div class="mb-12">
                <div class="flex justify-between mb-2">
                    <span class="text-xs uppercase tracking-widest text-stone-400">Interaction Probability</span>
                    <span class="text-xs text-amber-200">${(data.overall_risk * 100).toFixed(0)}%</span>
                </div>
                <div class="h-1 w-full bg-stone-800 rounded-full overflow-hidden">
                    <div id="risk-bar-fill" class="h-full bg-primary-container"></div>
                </div>
            </div>

            <div class="space-y-10">
                ${data.interactions.map(i => `
                    <div class="border-l-2 border-amber-200/50 pl-6">
                        <h4 class="font-serif text-xl text-on-surface mb-2">${i.pair.join(' + ')}</h4>
                        <p class="text-on-surface-variant leading-relaxed mb-4">${currentDepth === 'eli5' ? i.description.replace(/metabolic|synergistic|inhibition/gi, 'processing') : i.description}</p>
                        <div class="grid grid-cols-2 gap-4">
                            <div>
                                <span class="text-[10px] uppercase text-stone-500 block mb-1">Mechanism</span>
                                <p class="text-xs text-on-surface/80">${currentDepth === 'eli5' ? 'The compounds are bumping into each other in the body.' : i.mechanism}</p>
                            </div>
                            <div class="space-y-4">
                                <div>
                                    <span class="text-[10px] uppercase text-stone-500 block mb-1">Severity</span>
                                    <p class="text-xs text-primary uppercase">${i.severity}</p>
                                </div>
                                ${i.mechanism_tags && i.mechanism_tags.length > 0 ? `
                                    <div class="pt-2 border-t border-stone-800">
                                        <span class="text-[8px] uppercase text-outline mb-1 block">Mechanism Tags</span>
                                        <div class="flex flex-wrap gap-1">
                                            ${i.mechanism_tags.map(tag => `<span class="px-2 py-0.5 bg-stone-800 text-[#d4af37] text-[9px] rounded-sm border border-[#d4af37]/30">${tag}</span>`).join('')}
                                        </div>
                                    </div>
                                ` : ''}
                                ${i.confidence_breakdown ? `
                                    <div class="pt-2 border-t border-stone-800">
                                        <span class="text-[8px] uppercase text-outline">Confidence Breakdown</span>
                                        <div class="flex gap-1 mt-1">
                                            ${Object.entries(i.confidence_breakdown).map(([k, v]) => `
                                                <div class="h-1 flex-1 bg-primary-container" style="opacity: ${v}" title="${k}: ${v*100}%"></div>
                                            `).join('')}
                                        </div>
                                    </div>
                                ` : ''}
                            </div>
                        </div>
                    </div>
                `).join('')}
            </div>

            <div class="mt-12 pt-8 border-t border-stone-800">
                <h4 class="text-xs uppercase tracking-widest text-primary-container mb-4">Scholar's Insights</h4>
                <ul class="space-y-2">
                    ${data.insights.map(ins => `<li class="text-sm italic text-stone-400 font-serif flex gap-2"><span class="text-primary">•</span> ${ins}</li>`).join('')}
                </ul>
            </div>
        </section>
    `;

    if (window.Animations) Animations.animateProbBar('#risk-bar-fill', data.overall_risk * 100);
}
