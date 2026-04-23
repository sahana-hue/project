import React, { useState, useCallback } from 'react';
import axios from 'axios';
import { Upload, TreePine, ShieldCheck, Activity, AlertCircle } from 'lucide-react';

const DiseaseDetector = () => {
  const [selectedFile, setSelectedFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [dragging, setDragging] = useState(false);

  const onFileChange = (e) => {
    const file = e.target.files[0];
    handleFile(file);
  };

  const handleFile = (file) => {
    if (file && file.type.startsWith('image/')) {
      setSelectedFile(file);
      setPreview(URL.createObjectURL(file));
      setResult(null);
      setError(null);
    } else {
      setError("Please upload a valid image file.");
    }
  };

  const onDragOver = (e) => {
    e.preventDefault();
    setDragging(true);
  };

  const onDragLeave = () => {
    setDragging(false);
  };

  const onDrop = (e) => {
    e.preventDefault();
    setDragging(false);
    const file = e.dataTransfer.files[0];
    handleFile(file);
  };

  const onUpload = async () => {
    if (!selectedFile) return;

    setLoading(true);
    setError(null);
    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
      // Replace with your local IP or backend URL
      const response = await axios.post('http://localhost:5000/predict', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });
      setResult(response.data);
    } catch (err) {
      setError(err.response?.data?.error || "Failed to connect to the server. Make sure the backend is running.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="glass-card">
      <h1 className="title">Leaf Guard AI</h1>
      <p className="subtitle">Instant plant disease detection powered by Deep Learning</p>

      <div 
        className={`upload-zone ${dragging ? 'dragging' : ''}`}
        onDragOver={onDragOver}
        onDragLeave={onDragLeave}
        onDrop={onDrop}
        onClick={() => document.getElementById('file-input').click()}
      >
        <input 
          id="file-input"
          type="file" 
          onChange={onFileChange} 
          style={{ display: 'none' }}
          accept="image/*"
        />
        <Upload size={48} color={dragging ? "#10b981" : "#94a3b8"} style={{ marginBottom: '1rem' }} />
        <p style={{ fontWeight: 600 }}>{selectedFile ? selectedFile.name : "Click or drag & drop leaf image"}</p>
        <p style={{ fontSize: '0.9rem', color: '#64748b', marginTop: '0.5rem' }}>Supports JPG, PNG (Max 5MB)</p>
      </div>

      {preview && (
        <div className="preview-container">
          <img src={preview} alt="Preview" className="preview-image" />
          <button className="btn" onClick={onUpload} disabled={loading}>
            {loading ? <div className="spinner"></div> : <Activity size={20} />}
            {loading ? "Analyzing..." : "Detect Disease"}
          </button>
        </div>
      )}

      {error && (
        <div className="error-message">
          <AlertCircle size={20} style={{ verticalAlign: 'middle', marginRight: '8px' }} />
          {error}
        </div>
      )}

      {result && (
        <div className="result-card">
          <div className="result-header">
            <div className="disease-name">
              <TreePine size={24} color="#10b981" style={{ verticalAlign: 'middle', marginRight: '10px' }} />
              {result.disease}
            </div>
            <div className="confidence-badge">
              <ShieldCheck size={16} style={{ verticalAlign: 'middle', marginRight: '5px' }} />
              {result.confidence} Confidence
            </div>
          </div>
          
          <div className="treatment-section">
            <span className="treatment-label">Recommended Treatment</span>
            <p style={{ lineHeight: 1.6, color: '#334155' }}>{result.treatment}</p>
          </div>
        </div>
      )}
    </div>
  );
};

export default DiseaseDetector;
