const generateBtn = document.getElementById("generate-btn")

const player1Name = document.getElementById("player1-name")
const player1Img = document.getElementById("player1-img")
const player1Power = document.getElementById("player1-power")
const player1Intelligence = document.getElementById("player1-intelligence")
const player1Chaos = document.getElementById("player1-chaos")
const player1Influence = document.getElementById("player1-influence")
const player1Coolness = document.getElementById("player1-coolness")
const player1Weirdness = document.getElementById("player1-weirdness")

const player2Name = document.getElementById("player2-name")
const player2Img = document.getElementById("player2-img")
const player2Power = document.getElementById("player2-power")
const player2Intelligence = document.getElementById("player2-intelligence")
const player2Chaos = document.getElementById("player2-chaos")
const player2Influence = document.getElementById("player2-influence")
const player2Coolness = document.getElementById("player2-coolness")
const player2Weirdness = document.getElementById("player2-weirdness")

// Power,Intelligence,Chaos,Influence,Coolness,Weirdness

async function generateRandom() {
    try {
        const response = await fetch("/random_character");
        if (!response.ok){
            throw new Error(`HTTP ${response.status}`);
        }
        const data = await response.json();
        return data[0]
    } catch (error) {
        console.error("Fetch failed:", error);
    }
}

generateBtn.addEventListener("click", async () => {
    let player1 = await generateRandom()
    let player2 = await generateRandom()

    player1Img.src = "/static/" + player1.image
    player1Img.alt = player1.name

    player2Img.src = "/static/" + player2.image
    player2Img.alt = player2.name

    player1Name.textContent = player1.name
    player1Power.textContent = player1.power
    player1Intelligence.textContent = player1.intelligence
    player1Chaos.textContent = player1.chaos
    player1Influence.textContent = player1.influence
    player1Coolness.textContent = player1.coolness
    player1Weirdness.textContent = player1.weirdness

    player2Name.textContent = player2.name
    player2Power.textContent = player2.power
    player2Intelligence.textContent = player2.intelligence
    player2Chaos.textContent = player2.chaos
    player2Influence.textContent = player2.influence
    player2Coolness.textContent = player2.coolness
    player2Weirdness.textContent = player2.weirdness
})