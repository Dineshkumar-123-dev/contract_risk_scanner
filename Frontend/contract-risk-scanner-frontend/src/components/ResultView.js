import React from "react";
import { Card, Accordion, ListGroup, Badge } from "react-bootstrap";

const ResultView = ({ result }) => {
  if (!result) return null;

  const { file_name, document_type, clauses } = result;

  return (
    <Card className="custom-card mt-4">
      <h4 className="mb-3 text-primary">📄 Analysis Results</h4>
      <p><strong>File:</strong> {file_name}</p>
      <p>
        <strong>Detected Type:</strong>{" "}
        <Badge bg="info" text="dark">{document_type.toUpperCase()}</Badge>
      </p>

      <Accordion>
        {Object.keys(clauses).map((key, index) => {
          const clause = clauses[key];
          return (
            <Accordion.Item eventKey={index.toString()} key={key}>
              <Accordion.Header>
                {key.toUpperCase()} CLAUSES
              </Accordion.Header>
              <Accordion.Body>
                <ListGroup variant="flush">
                  {clause.summaries.map((summary, i) => (
                    <ListGroup.Item key={i}>
                      <strong>{i + 1}.</strong> {summary}
                    </ListGroup.Item>
                  ))}
                </ListGroup>
              </Accordion.Body>
            </Accordion.Item>
          );
        })}
      </Accordion>
    </Card>
  );
};

export default ResultView;
