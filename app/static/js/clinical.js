async function loadSymptoms() {
    const response = await SmartCache.fetch('/symptoms');
    const symptoms = await response.json();
    const div = document.getElementById('symptom-selection');
    div.innerHTML = symptoms.map(s => `
        <label style="display: block; margin-bottom: 5px;">
            <input type="checkbox" value="${s.id}" class="symptom-check"> ${s.name}
        </label>
    `).join('');
}

async function runDiagnosis() {
    const symptomIds = Array.from(document.querySelectorAll('.symptom-check:checked')).map(c => parseInt(c.value));
    if (symptomIds.length === 0) {
        alert("Please select at least one symptom.");
        return;
    }

    const response = await fetch('/diagnose', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({symptom_ids: symptomIds})
    });

    const suggestions = await response.json();
    if (suggestions.length === 0) return;

    const topResult = suggestions[0];
    
    const reasoningArea = document.getElementById('main-reasoning-area');
    if (!reasoningArea) return;

    reasoningArea.innerHTML = `
        <div class="card p-10 animate-fade">
            <div class="parchment-overlay"></div>
            <div class="flex justify-between">
                <div>
                    <span class="uppercase text-xs tracking-widest text-[#888]">LIKELY CONDITION</span>
                    <h2 class="serif text-3xl text-[#ffb4ab] mt-3">${topResult.condition}</h2>
                    <p class="text-[#ccc] mt-4">${topResult.description}</p>
                </div>
                <div class="text-right">
                    <span class="uppercase text-xs tracking-widest text-[#888]">CONFIDENCE SCORE</span>
                    <div class="text-5xl font-medium text-[#d4af37] mt-2">${(topResult.confidence * 100).toFixed(1)}<span class="text-2xl text-[#777]">/100</span></div>
                </div>
            </div>
        </div>

        <div class="card p-10 animate-slide-up" style="animation-delay: 200ms;">
            <div class="parchment-overlay"></div>
            <h3 class="serif text-2xl mb-8 flex items-center gap-3">
                Reasoning Tree 
                <span class="text-xs uppercase tracking-widest bg-[#2a2a2a] px-4 py-1 rounded">STEP-BY-STEP DERIVATION</span>
            </h3>

            <div class="space-y-10 pl-8 border-l-2 border-[#d4af37]/30 ledger-line">
                ${topResult.reasoning_tree.map((node, index) => `
                    <div class="relative ${index > 0 ? 'opacity-' + (100 - index * 15) : ''}">
                        <div class="absolute -left-10 w-5 h-5 rounded-full border-4 ${index === 0 ? 'border-[#d4af37]' : 'border-[#888]'} bg-[#1a1a1a]"></div>
                        <span class="uppercase text-xs tracking-widest text-[#888]">${node.step}</span>
                        <p class="mt-3 text-[#ccc]">${node.text}</p>
                        ${node.ref ? `<span class="text-[10px] text-[#777] mt-2 block">${node.ref}</span>` : ''}
                    </div>
                `).join('')}

                <div class="relative bg-[#2a2a2a] p-6 rounded border border-[#d4af37]/30 mt-6">
                    <div class="absolute -left-10 w-5 h-5 rounded-full border-4 border-[#d4af37] bg-[#1a1a1a]"></div>
                    <span class="uppercase text-xs tracking-widest text-[#d4af37]">SYNTHESIS COMPLETE</span>
                    <h3 class="serif text-2xl mt-2">Diagnosis: ${topResult.substance} Involvement</h3>
                </div>
            </div>
        </div>
    `;
}
