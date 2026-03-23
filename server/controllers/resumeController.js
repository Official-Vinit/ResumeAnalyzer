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

        return res.status(200).json({
            success: true,
            message: "Resume uploaded successfully",
            data: {
                fileName: req.file.filename,
                originalName: req.file.originalname,
                filePath: req.file.path,
                mimeType: req.file.mimetype,
                jobDescriptionLength: jobDescription.length,
            },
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