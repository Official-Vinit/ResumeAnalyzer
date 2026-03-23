import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [resume, setResume] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [response, setResponse] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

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

      const res = await axios.post(
        "http://localhost:5000/api/resume/upload",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
        }
      );

      setResponse(res.data.data);
    } catch (err) {
      setError(
        err.response?.data?.message || "Something went wrong while analyzing."
      );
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
          <input type="file" accept=".pdf,.docx" onChange={handleFileChange} />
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
          {loading ? "Analyzing..." : "Analyze Resume"}
        </button>
      </form>

      {error && <p className="error">{error}</p>}

      {response && (
        <div className="result">
          <h2>Analysis Result</h2>

          <p><strong>File:</strong> {response.filename}</p>
          <p><strong>Final Score:</strong> {response.final_score}%</p>
          <p><strong>Skill Match Score:</strong> {response.skill_match_score}%</p>
          <p><strong>Project Score:</strong> {response.project_score}%</p>
          <p><strong>Experience Score:</strong> {response.experience_score}%</p>
          <p><strong>Education/Certification Score:</strong> {response.education_cert_score}%</p>

          <div>
            <strong>Resume Skills:</strong>
            <p>{response.resume_skills.join(", ") || "None found"}</p>
          </div>

          <div>
            <strong>JD Skills:</strong>
            <p>{response.jd_skills.join(", ") || "None found"}</p>
          </div>

          <div>
            <strong>Matched Skills:</strong>
            <p>{response.matched_skills.join(", ") || "None found"}</p>
          </div>

          <div>
            <strong>Missing Skills:</strong>
            <p>{response.missing_skills.join(", ") || "None found"}</p>
          </div>

          <div>
            <strong>Suggestions:</strong>
            <ul>
              {response.suggestions.map((item, index) => (
                <li key={index}>{item}</li>
              ))}
            </ul>
          </div>

          <div>
            <strong>Extracted Resume Text:</strong>
            <pre className="resume-text">{response.resume_text}</pre>
          </div>
        </div>
      )}
    </div>
  );
}

export default App;