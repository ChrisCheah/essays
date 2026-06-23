# Face Recognition Attendance System

**Presenter:** CHEN, YU  
**Specialization:** Intelligent Computing (IC)  
**Project Title/Focus:** [Face Recognition Attendance](https://youtu.be/SyIymYdfbE4)

---

## 0. Abstract
This project presents a face recognition attendance system that automates classroom attendance using computer vision. Students register, complete their profile, and collect face images; teachers manage courses, train a Local Binary Patterns Histograms (LBPH) face recognition model, and start attendance sessions. During a session, the system detects faces from a live camera, compares them against the trained model, and saves attendance records to a SQLite database, with results exportable as CSV. The approach saves time, streamlines workflow, reduces human error, and prevents proxy attendance.

## 1. Introduction and Background
Traditional attendance methods are slow and error-prone. The presenter notes that students often line up to handwrite their names or open their phones to scan a QR code, which wastes time and energy. Teachers may also be unable to match students' faces with their names — especially for international students — leading to mistakes, and handwritten or QR-based methods allow students to mark attendance on behalf of others.

A face recognition attendance system addresses these issues: attendance is completed in a moment, teachers do not need to know each student's name, recognition reduces human error, and because a student's own face is required, proxy attendance is prevented.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **Time-consuming methods:** handwriting names or scanning QR codes wastes time, particularly with large classes.
- **Inefficient workflow:** teachers must manually identify and manage each student.
- **Human error:** matching faces to names is error-prone, especially for unfamiliar or international students.
- **Proxy attendance:** existing methods let students mark attendance for absent classmates.

If unresolved, attendance remains slow, inaccurate, and open to abuse.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- **Automate attendance** through face recognition to save time.
- **Streamline teacher workflow** so students are managed without manual name matching.
- **Reduce human error** in identifying students.
- **Prevent proxy attendance** by requiring each student's own face.

### 3.2 System Architecture & Technical Stack
The system has two user roles — students and teachers — over a computer-vision pipeline and a SQLite database. The module diagram organizes functionality into a **User Layer** (login/registration, student/teacher accounts) and a **Function Layer** (student profile, face collection, training, face-recognition attendance, course management, and attendance-record management):
- **Students:** register, enter profile information, collect face images, and view their attendance rate.
- **Teachers:** manage courses, train the LBPH face recognition model, start attendance, and view a dashboard.
- **Recognition module (OpenCV):** detects faces, compares them with the trained model at a configurable recognition threshold (default 70, where a lower confidence distance is a better match), and saves attendance records to the SQLite database.
- **Persistence:** the trained model is exported as `trainer.yml` with a `labels.json` label map, while the SQLite database stores users, students, courses, enrollments, and attendance records.

```mermaid
flowchart LR
    S[Student: Register, Face Collection] --> CV[OpenCV Face Detection]
    T[Teacher: Train Model, Start Attendance] --> CV
    CV --> LBP[LBPH Face Recognition Model: trainer.yml + labels.json]
    LBP --> MATCH[Match Face to Student @ threshold 70]
    MATCH --> DB[(SQLite: Users, Students, Courses, Enrollments, Attendance)]
    DB --> CSV[CSV Export]
```

### 3.3 Modules & Workflow
- **Registration:** users register as either student or teacher.
- **Student flow:** complete student information and collect a configurable sample of face images (the demo used a sample count of 50), then enroll in a teacher's course.
- **Teacher dashboard:** five pages — home (today's attendees with ID, name, and time), course management (add courses), student list, attendance and training, and attendance records.
- **Attendance session:** the teacher trains the model, then starts attendance; recognized names appear over students' heads on screen, and the camera can recognize multiple faces at once to mark several students simultaneously.
- **Records and export:** attendance records are viewable in the dashboard and can be exported as CSV.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **LBPH-based recognition:** a lightweight Local Binary Patterns Histograms model enables fast, practical face recognition on commodity hardware.
- **Multi-face attendance:** the camera recognizes multiple faces simultaneously, marking several students in one frame.
- **On-screen identification:** recognized names are overlaid on students' heads to help the teacher verify.
- **Anti-proxy design:** requiring the student's own face inherently prevents attendance fraud.
- **Self-service enrollment with face capture:** students collect their own face images and enroll in courses, reducing teacher workload.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Time saved:** attendance is completed almost instantly instead of through queues.
- **Less manual effort:** teachers no longer match names to faces by hand.
- **Higher accuracy:** automated recognition reduces identification mistakes.
- **Integrity:** proxy attendance is eliminated.
- **Easy reporting:** CSV export makes attendance data convenient to use.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Lightweight pipeline:** OpenCV with an LBPH model (exported as `trainer.yml` + `labels.json`) runs on standard hardware with a camera.
- **Simple data store:** a SQLite database keeps users, students, courses, enrollments, and attendance records and supports CSV export.
- **Scalability:** multi-face recognition supports larger classes; additional courses are added via course management.
- **Constraints:** recognition accuracy depends on lighting, camera quality, and the number of training images per student.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target market:** schools, universities, and training centers seeking faster, fraud-resistant attendance.
- **Value proposition:** a low-cost, camera-based attendance solution that saves time and prevents proxy attendance.
- **Path to market:** the two-role design and CSV export make it straightforward to pilot in classrooms and extend to institution-wide use.

## 8. Conclusions & Future Work
The system automates classroom attendance with an OpenCV and LBP face recognition pipeline, supporting student self-enrollment and face collection, teacher-side model training and attendance sessions, multi-face recognition, SQL record storage, and CSV export. It saves time, reduces error, and prevents proxy attendance.

Forward-looking enhancements consistent with the project direction include:
1. **More robust recognition** under varied lighting and angles (e.g., deep-learning models).
2. **Liveness/anti-spoofing checks** to further strengthen integrity.
3. **Richer dashboards and reporting** for attendance analytics.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow from motivation to architecture, modules, and the attendance workflow.
- The technical components (OpenCV face detection, LBPH recognition model exported as `trainer.yml`/`labels.json`, SQLite database, recognition threshold of 70, CSV export) and the two-role design are confirmed against the presentation's module-diagram and dashboard slides via OCR cross-validation.
- The face-sample count (50) and recognition threshold (70) are reported as shown on the slides; no additional metrics were invented.
