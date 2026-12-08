
import requests
import time
import sys

BASE_URL = "http://127.0.0.1:5000"

def run_tests():
    print("\n===== QUICK NOTES TESTING =====\n")

    # Check server connection
    try:
        response = requests.get(BASE_URL + "/notes", timeout=5)
        print("Server connection: PASSED")
    except requests.exceptions.RequestException:
        print("ERROR: Flask server is not running.")
        print("Run: python app.py")
        sys.exit(1)

    # Test GET API
    assert response.status_code == 200, "GET API failed"
    notes = response.json()
    assert isinstance(notes, list), "GET response must be a JSON list"
    print("GET /notes: PASSED")

    # Test empty note
    response = requests.post(
        BASE_URL + "/notes",
        json={"text": ""}
    )
    assert response.status_code == 400, (
        f"Empty note should return 400, got {response.status_code}"
    )
    print("Empty note validation: PASSED")

    # Test saving a note
    test_text = "check-" + str(time.time())

    response = requests.post(
        BASE_URL + "/notes",
        json={"text": test_text}
    )

    assert response.status_code in (200, 201), (
        f"POST failed: {response.status_code}"
    )
    print("POST /notes: PASSED")

    # Test retrieving saved note
    response = requests.get(BASE_URL + "/notes")
    assert response.status_code == 200

    notes = response.json()
    assert any(note.get("text") == test_text for note in notes), (
        "Saved note not found"
    )
    print("Saved note retrieval: PASSED")

    # Test newest first
    if len(notes) >= 2:
        assert notes[0]["id"] >= notes[-1]["id"], (
            "Notes are not sorted newest first"
        )

    print("Newest first: PASSED")

    print("\n===== ALL TESTS PASSED =====")


if __name__ == "__main__":
    run_tests()
