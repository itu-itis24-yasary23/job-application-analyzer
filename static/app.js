const dropZone = document.getElementById('drop-zone');
const fileInput = document.getElementById('file-input');
const browseBtn = document.getElementById('browse-btn');
const loadingSpinner = document.getElementById('loading-spinner');
const resultsSection = document.getElementById('results');
const tableBody = document.getElementById('table-body');
const resetBtn = document.getElementById('reset-btn');

browseBtn.addEventListener('click', (e) => {
    e.preventDefault();
    e.stopPropagation();
    fileInput.click();
});

dropZone.addEventListener('click', () => fileInput.click());

['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
    dropZone.addEventListener(eventName, preventDefaults, false);
});
function preventDefaults(e) { e.preventDefault(); e.stopPropagation(); }

['dragenter', 'dragover'].forEach(eventName => {
    dropZone.addEventListener(eventName, () => dropZone.classList.add('dragover'), false);
});
['dragleave', 'drop'].forEach(eventName => {
    dropZone.addEventListener(eventName, () => dropZone.classList.remove('dragover'), false);
});

dropZone.addEventListener('drop', (e) => {
    let dt = e.dataTransfer;
    let files = dt.files;
    handleFile(files[0]);
});

fileInput.addEventListener('change', (e) => handleFile(e.target.files[0]));

resetBtn.addEventListener('click', () => {
    resultsSection.classList.add('hidden');
    dropZone.classList.remove('hidden');
    fileInput.value = '';
});

function handleFile(file) {
    if (!file || !file.name.endsWith('.mbox')) {
        alert("Please upload a valid .mbox file!");
        return;
    }
    
    loadingSpinner.classList.remove('hidden');
    
    const formData = new FormData();
    formData.append('mbox_file', file);
    
    fetch('/api/analyze', { method: 'POST', body: formData })
        .then(response => {
            if(!response.ok) throw new Error("Server returned " + response.status);
            return response.json();
        })
        .then(data => {
            loadingSpinner.classList.add('hidden');
            dropZone.classList.add('hidden');
            renderTable(data);
            resultsSection.classList.remove('hidden');
        })
        .catch(error => {
            console.error(error);
            alert("An error occurred while analyzing the file.");
            loadingSpinner.classList.add('hidden');
        });
}

function renderTable(data) {
    tableBody.innerHTML = '';
    // Sort array: entries with found deadlines appear at the top
    data.sort((a,b) => {
        if(a.deadline === "No deadline found") return 1;
        if(b.deadline === "No deadline found") return -1;
        return 0;
    });

    data.forEach(item => {
        const row = document.createElement('tr');
        
        let deadlineClass = item.deadline !== "No deadline found" ? "badge danger" : "badge normal";
        let deadlineText = item.deadline !== "No deadline found" ? item.deadline : "No Deadline Found";

        row.innerHTML = `
            <td><strong>${item.company}</strong></td>
            <td>${item.subject}</td>
            <td><span class="${deadlineClass}">${deadlineText}</span></td>
        `;
        tableBody.appendChild(row);
    });
}
