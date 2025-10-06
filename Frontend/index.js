const apiUrl = 'http://127.0.0.1:5000/vote';

document.getElementById('votingForm').addEventListener('submit', async function(e) {    
    e.preventDefault();
    console.log('Form submitted');
    const form = e.target;
    const formData = new FormData(form);
    
    const jsonData = {};
    formData.forEach((value, key) => {
        jsonData[key] = value;
    });
    
    console.log('Form Data:', jsonData);

    const res = await fetch(apiUrl, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(jsonData)
    });

    const result = await res.json();
    alert(result.message);
    
});

