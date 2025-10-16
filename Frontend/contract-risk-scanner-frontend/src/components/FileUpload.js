import React, { useState } from "react";
import { Button, Form, Spinner, Alert, Card } from "react-bootstrap";
import { analyzeDocument } from "../api";

const FileUpload = ({ onResult }) => {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleFileChange = (e) => setFile(e.target.files[0]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!file) {
      setError("Please select a PDF or DOCX file.");
      return;
    }
    setError(null);
    setLoading(true);
    try {
      const result = await analyzeDocument(file);
      onResult(result);
    } catch (err) {
      console.error(err);
      setError("Failed to analyze the document. Please check the server.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <Card className="custom-card mt-3">
      <Form onSubmit={handleSubmit}>
        <Form.Group controlId="fileUpload" className="mb-3">
          <Form.Label className="fw-bold">Select a Legal Document</Form.Label>
          <Form.Control
            type="file"
            accept=".pdf,.docx"
            onChange={handleFileChange}
          />
        </Form.Group>
        <Button type="submit" className="btn-gradient" disabled={loading}>
          {loading ? <Spinner animation="border" size="sm" /> : "Analyze Document"}
        </Button>
      </Form>
      {error && <Alert variant="danger" className="mt-3">{error}</Alert>}
    </Card>
  );
};

export default FileUpload;
