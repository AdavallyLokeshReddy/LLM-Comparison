const backendUrl = "http://localhost:8000/generate";

async function compare() {
    const prompt = document.getElementById('promptInput').value.trim();
    if (!prompt) return alert('Please enter a prompt');

    // Clear previous results
    document.getElementById('openai').textContent = 'Loading...';
    document.getElementById('claude').textContent = 'Loading...';
    document.getElementById('gemini').textContent = 'Loading...';

    try {
        const res = await fetch(backendUrl, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ prompt })
        });

        if (!res.ok) throw new Error(`Server returned ${res.status}`);

        const data = await res.json();
        document.getElementById('openai').textContent = data.openai_response ?? 'No response';
        document.getElementById('claude').textContent = data.claude_response ?? 'No response';
        document.getElementById('gemini').textContent = data.gemini_response ?? 'No response';
    } catch (err) {
        console.error(err);
        document.getElementById('openai').textContent = err.message;
        document.getElementById('claude').textContent = err.message;
        document.getElementById('gemini').textContent = err.message;
    }
}

document.getElementById('compareBtn').addEventListener('click', compare);

// Allow Ctrl+Enter to submit
document.getElementById('promptInput').addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') compare();
});
