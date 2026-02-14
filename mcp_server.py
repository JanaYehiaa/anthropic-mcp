from pydantic import Field
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

@mcp.tool(
    name="read_doc_contents",
    description="Return content of a document as a string"
)
def read_doc(
        doc_id: str = Field(description="Id of the document to read")
):
    if doc_id not in docs:
            raise ValueError(f"Doc with id {doc_id} not found")
    return docs[doc_id]


@mcp.tool(
     name="edit_doc",
     description="Edit a document by replacing string with another string"
)
def edit_doc(
    doc_id: str = Field(description="Id of the document to read"),
    old_string : str = Field(description="Old text to be replaced. Must match exactly, including whitespace if found."),
    new_string : str = Field(description="New text to be iserted in place of the old text")
):
    if doc_id not in docs:
            raise ValueError(f"Doc with id {doc_id} not found")
    docs[doc_id] = docs[doc_id].replace(old_string, new_string)

@mcp.resource(
      "docs://documents",
      mime_type="application/json"
)
def list_docs() -> list[str]:
      return list(docs.keys())

@mcp.resource(
      "docs://documents/{doc_id}",
      mime_type="text/plain"
)
def get_doc(doc_id:str ) -> str:
      if doc_id not in docs:
            raise ValueError(f"Doc with id {doc_id} not found")
      return docs[doc_id]
# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
