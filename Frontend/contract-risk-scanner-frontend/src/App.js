import React, { useState } from "react";
import { Container, Row, Col } from "react-bootstrap";
import FileUpload from "./components/FileUpload";
import ResultView from "./components/ResultView";
import "./App.css";

function App() {
  const [result, setResult] = useState(null);

  return (
    <Container className="main-container">
      <Row className="justify-content-md-center">
        <Col md={8}>
          <h2 className="title mb-4">⚖️ Legal Document Analyzer</h2>
          <FileUpload onResult={setResult} />
          <ResultView result={result} />
        </Col>
      </Row>
    </Container>
  );
}

export default App;
