// Get the sales form
const salesForm = document.getElementById("salesForm");

const resultBox = document.getElementById("result");

// Set today's date automatically
const today = new Date();

document.getElementById("saleDate").value =
    today.getFullYear() + "-" +
    String(today.getMonth() + 1).padStart(2, "0") + "-" +
    String(today.getDate()).padStart(2, "0");


// Handle prediction form submission
salesForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    resultBox.innerHTML = "Please wait... Predicting sales.";

    // Collect user input
    const salesData = {

        Store_ID: document.getElementById("store").value,

        Region: document.getElementById("region").value,

        Product_Category: document.getElementById("category").value,

        Units_Sold: Number(document.getElementById("units").value),

        Unit_Price: Number(document.getElementById("price").value),

        Discount_Pct: Number(document.getElementById("discount").value),

        Promotion_Type: document.getElementById("promotion").value,

        Payment_Method: document.getElementById("payment").value,

        Sales_Channel: document.getElementById("channel").value,

        Holiday_Flag: document.getElementById("holiday").value,

        Store_Footfall: Number(document.getElementById("footfall").value),

        Online_Orders: Number(document.getElementById("orders").value),

        Inventory_Level: Number(document.getElementById("inventory").value),

        Sale_Date: document.getElementById("saleDate").value
    };


    try {

        // Send data to FastAPI
        const response = await fetch(
            "http://127.0.0.1:8000/predict",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(salesData)
            }
        );

        const data = await response.json();

        // Check for errors
        if (!response.ok) {
            throw new Error(
                data.detail || "Prediction failed"
            );
        }

        // Display prediction
        resultBox.innerHTML = `
            <h3>Prediction Successful!</h3>

            <p>Predicted Sales Amount</p>

            <h2>₹${Number(data.predicted_sales_amount).toLocaleString(
                "en-IN",
                {minimumFractionDigits: 2}
            )}</h2>
        `;

    }

    catch (error) {

        resultBox.innerHTML = `
            <p style="color:red;">
                Error: ${error.message}
            </p>
        `;

    }

});