function initBioScope() {
    const width = document.getElementById('bioscope-canvas').clientWidth || 800;
    const height = 600;

    d3.select("#bioscope-canvas").selectAll("*").remove();
    const svg = d3.select("#bioscope-canvas").append("svg")
        .attr("width", "100%")
        .attr("height", "100%")
        .attr("viewBox", `0 0 ${width} ${height}`);

    const g = svg.append("g");

    // Add zoom capabilities
    const zoom = d3.zoom()
        .scaleExtent([0.1, 4])
        .on("zoom", (event) => {
            g.attr("transform", event.transform);
        });
    svg.call(zoom);

    // Fetch mechanism graph
    SmartCache.fetch('/api/bioscope').then(r => r.json()).then(data => {
        const nodes = data.nodes;
        const links = data.links;

        const simulation = d3.forceSimulation(nodes)
            .force("link", d3.forceLink(links).id(d => d.id).distance(100))
            .force("charge", d3.forceManyBody().strength(-300))
            .force("center", d3.forceCenter(width / 2, height / 2))
            .force("collide", d3.forceCollide().radius(30));

        // Draw Links
        const link = g.append("g")
            .selectAll("line")
            .data(links)
            .join("line")
            .attr("stroke", "#444")
            .attr("stroke-opacity", 0.6)
            .attr("stroke-width", 2);

        // Link labels
        const linkLabels = g.append("g")
            .selectAll("text")
            .data(links)
            .join("text")
            .attr("font-size", "10px")
            .attr("fill", "#888")
            .attr("text-anchor", "middle")
            .text(d => d.type);

        // Draw Nodes
        const node = g.append("g")
            .selectAll("g")
            .data(nodes)
            .join("g")
            .call(drag(simulation))
            .on("click", handleNodeClick);

        node.append("circle")
            .attr("r", d => d.group === 'drug' ? 15 : (d.group === 'organ' ? 20 : 10))
            .attr("fill", d => {
                if (d.group === 'drug') return '#d4af37';
                if (d.group === 'organ') return '#ffb4ab';
                return '#4b5563'; // Mechanism nodes (enzyme/receptor)
            })
            .attr("stroke", "#2d2d2d")
            .attr("stroke-width", 2);

        node.append("text")
            .attr("dy", -20)
            .attr("text-anchor", "middle")
            .attr("fill", "#ccc")
            .attr("font-size", "12px")
            .attr("font-family", "serif")
            .text(d => d.name);

        simulation.on("tick", () => {
            link
                .attr("x1", d => d.source.x)
                .attr("y1", d => d.source.y)
                .attr("x2", d => d.target.x)
                .attr("y2", d => d.target.y);

            linkLabels
                .attr("x", d => (d.source.x + d.target.x) / 2)
                .attr("y", d => (d.source.y + d.target.y) / 2);

            node
                .attr("transform", d => `translate(${d.x},${d.y})`);
        });

        // Intro Animation
        node.attr("opacity", 0)
            .transition()
            .duration(1000)
            .delay((d, i) => i * 50)
            .attr("opacity", 1);
            
        function handleNodeClick(event, d) {
            // Highlight connected path
            const connectedNodeIds = new Set();
            const connectedLinks = new Set();
            
            connectedNodeIds.add(d.id);
            
            // simple traversal for 1 degree
            links.forEach(l => {
                if (l.source.id === d.id) {
                    connectedNodeIds.add(l.target.id);
                    connectedLinks.add(l);
                } else if (l.target.id === d.id) {
                    connectedNodeIds.add(l.source.id);
                    connectedLinks.add(l);
                }
            });

            node.selectAll("circle")
                .transition().duration(300)
                .attr("opacity", n => connectedNodeIds.has(n.id) ? 1 : 0.2);
                
            link.transition().duration(300)
                .attr("stroke-opacity", l => connectedLinks.has(l) ? 1 : 0.1)
                .attr("stroke", l => connectedLinks.has(l) ? '#d4af37' : '#444');
        }
    });

    function drag(simulation) {
        return d3.drag()
            .on("start", (event, d) => {
                if (!event.active) simulation.alphaTarget(0.3).restart();
                d.fx = d.x;
                d.fy = d.y;
            })
            .on("drag", (event, d) => {
                d.fx = event.x;
                d.fy = event.y;
            })
            .on("end", (event, d) => {
                if (!event.active) simulation.alphaTarget(0);
                d.fx = null;
                d.fy = null;
            });
    }
}
