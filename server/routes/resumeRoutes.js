const express = require("express");
const multer = require("multer")
const path = require("path");
const { uploadResume } = require("../controllers/resumeController")

const router = express.Router();

const storage = multer.diskStorage({
    destination: function (req, file, cb) {
        cb(null, "uploads/")
    },
    filename: function (req, file, cb) {
        const uniqueName = `${Date.now()}-${file.originalname}`;
        cb(null, uniqueName);
    }
});

const fileFilter = (req, file, cb) => {
    const allowedTypes = [".pdf", ".doc", ".docx"];
    const ext = path.extname(file.originalname).toLowerCase();

    if (allowedTypes.includes(ext)) {
        cb(null, true);
    } else {
        cb(new Error("Only PDF, DOC, and DOCX files are allowed"))
    }
}

const upload = multer({ storage: storage, fileFilter, limits: { fileSize: 5 * 1024 * 1024 } });

router.post("/upload", upload.single("resume"), uploadResume);

module.exports = router;