async function generateQuote() {

    const quoteElement = document.getElementById("quote");
    const authorElement = document.getElementById("author");
    const historyElement = document.getElementById("history");

    quoteElement.innerText = "Loading...";
    authorElement.innerText = "";

    try {

        const response = await fetch("/generate");
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error);
        }

        // Display new quote
        quoteElement.innerText = data.quote;
        authorElement.innerText = "- " + data.author;

        // Fetch quote history
        const historyResponse = await fetch("/history");
        const historyData = await historyResponse.json();

        // Clear old history
        historyElement.innerHTML = "";

        // Display last 10 quotes
        if (historyData.length === 0) {

            historyElement.innerText = "No quotes available.";

        } else {

            historyData.forEach(item => {

                const div = document.createElement("div");
                div.className = "history-item";

                const quote = document.createElement("h3");
                quote.textContent = item.text;

                const author = document.createElement("p");
                author.textContent = "- " + item.author;

                const date = document.createElement("small");
                date.textContent = item.fetched_at;

                div.appendChild(quote);
                div.appendChild(author);
                div.appendChild(date);

                historyElement.appendChild(div);

            });

        }

    } catch (error) {

        quoteElement.innerText = "Unable to fetch quote.";
        authorElement.innerText = "Please try again!";

    }
}