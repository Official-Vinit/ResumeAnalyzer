import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [resume, setResume] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleFileChange = (e) => {
    setResume(e.target.files[0]);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setResponse(null);

    if (!resume) {
      setError("Please upload a resume.");
      return;
    }

    if (!jobDescription.trim()) {
      setError("Please enter a job description.");
      return;
    }

    const formData = new FormData();
    formData.append("resume", resume);
    formData.append("jobDescription", jobDescription);

    try {
      setLoading(true);
      const res = await axios.post("http://localhost:5000/api/resume/upload", formData, {
        headers: {
          "Content-Type": "multipart/form-data",
        },
      });
      setResponse(res.data);
    } catch (err) {
      setError(err.response?.data?.message || "Something went wrong");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <h1>Resume Analyzer</h1>

      <form onSubmit={handleSubmit} className="form">
        <div className="form-group">
          <label>Upload Resume</label>
          <input type="file" accept=".pdf,.doc,.docx" onChange={handleFileChange} />
        </div>

        <div className="form-group">
          <label>Paste Job Description</label>
          <textarea
            rows="10"
            value={jobDescription}
            onChange={(e) => setJobDescription(e.target.value)}
            placeholder="Paste the job description here..."
          />
        </div>

        <button type="submit" disabled={loading}>
          {loading ? "Uploading..." : "Analyze Resume"}
        </button>
      </form>

      {error && <p className="error">{error}</p>}

      {response && (
        <div className="result">
          <h2>Upload Result</h2>
          <p><strong>Message:</strong> {response.message}</p>
          <p><strong>Original File:</strong> {response.data.originalName}</p>
          <p><strong>Stored File:</strong> {response.data.fileName}</p>
          <p><strong>MIME Type:</strong> {response.data.mimeType}</p>
          <p><strong>Job Description Length:</strong> {response.data.jobDescriptionLength}</p>
        </div>
      )}
    </div>
  );
}

export default App;