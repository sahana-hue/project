const axios = require("axios");

app.get("/test-ml", async (req, res) => {
    try {
        const response = await axios.get("http://127.0.0.1:5001/");
        res.send(response.data);
    } catch (error) {
        res.send("Error connecting to ML service");
    }
});