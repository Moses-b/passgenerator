function copyToClipboard() {
    const password = document.getElementById('result').innerText;
    if (password && password !== "Cliquez sur Générer") {
        navigator.clipboard.writeText(password);
        alert("Mot de passe copié ! 🚀");
    }
}