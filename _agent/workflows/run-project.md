---
description: How to run the Pustak Bhandar web project
---

Follow these steps to start the backend server and access the application.

1.  **Open a terminal** in the project root directory: `c:\Users\C W\Desktop\book`.
2.  **Activate the virtual environment**:
    ```powershell
    .\.venv\Scripts\activate
    ```
3.  **Run the FastAPI server**:
    ```powershell
    python backend/main.py
    ```
4.  **Access the application** in your browser:
    -   **Home Page**: [http://127.0.0.1:8080/home.html](http://127.0.0.1:8080/home.html)
    -   **Admin Dashboard**: [http://127.0.0.1:8080/dashboard.html](http://127.0.0.1:8080/dashboard.html)

> [!NOTE]
> Ensure your MySQL server is running before starting the script, as it needs to connect to the `pustak_bhandar` database.
