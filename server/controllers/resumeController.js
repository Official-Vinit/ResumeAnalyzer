const fs = require("fs");
const axios = require("axios");
const FormData = require("form-data");

const uploadResume = async (req, res) => {
    try {
        const { jobDescription } = req.body;

        if (!req.file) {
            return res.status(400).json({
                success: false,
                message: "Resume file is required"
            });
        }

        if (!jobDescription || !jobDescription.trim()) {
            return res.status(400).json({
                success: false,
                message: "Job description is required"
            });
        }

        const formData = new FormData();
        formData.append("resume", fs.createReadStream(req.file.path));
        formData.append("jobDescription", jobDescription);

        const mlResponse = await axios.post("http://127.0.0.1:8000/analyze", formData, {
            headers: formData.getHeaders(),
            maxBodyLength: Infinity,
        });

        return res.status(200).json({
            success: true,
            message: "Resume uploaded successfully",
            data: mlResponse.data.data,
        });
    } catch (error) {
        return res.status(500).json({
            success: false,
            message: "Server error while uploading resume",
            error: error.message,
        });
    }
}

module.exports = { uploadResume };