import "./App.css";
import { useState } from "react";
import {
  FaUserMd,
  FaPhoneAlt,
  FaCalendarAlt,
  FaClock,
  FaClipboardList,
  FaBullseye,
  FaTasks,
  FaRobot,
} from "react-icons/fa";

function App() {

  const [aiText, setAiText] = useState("");

  const [loading, setLoading] = useState(false);

const [formData, setFormData] = useState({
    hcp_name: "",
    interaction_type: "",
    interaction_date: "",
    interaction_time: "",
    discussion_notes: "",
    outcome: "",
    follow_up_action: ""
});
  const generateSummary = async () => {

    if (!aiText.trim()) return;

    setLoading(true);

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/generate-summary",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    text: aiText
                })
            }
        );

        const data = await response.json();

        console.log(data);

        
         setFormData({
    hcp_name: data.hcp_name || "",
    interaction_type: data.interaction_type || "",
    interaction_date: data.interaction_date || "",
    interaction_time: data.interaction_time || "",
    discussion_notes: data.discussion_notes || "",
    outcome: data.outcome || "",
    follow_up_action: data.follow_up_action || ""
});
    } catch (error) {

        console.error(error);

    }

    setLoading(false);

};
const saveInteraction = async () => {

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/interactions",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({

                    hcp_name: formData.hcp_name,
                    interaction_type: formData.interaction_type,

                    interaction_date: new Date().toISOString().split("T")[0],

                    interaction_time: new Date().toLocaleTimeString("en-GB"),

                    discussion_notes: formData.discussion_notes,

                    outcome: formData.outcome,

                    follow_up_action: formData.follow_up_action

                })
            }
        );

        const data = await response.json();

        alert("✅ Interaction Saved Successfully");

        console.log(data);

    } catch (error) {

        console.error(error);

        alert("❌ Failed to Save Interaction");

    }

};

  return (
    <div className="container">

      <header className="header">
  <div className="logo-section">
    <h2>AI-First CRM</h2>
    <span>HCP Module</span>
  </div>

  <div className="user-section">
    

    <div className="user-profile">
      <div className="avatar">N</div>

      <div>
        <h4>Nithin</h4>
        <p>Field Representative</p>
      </div>
    </div>
  </div>
</header>

<div className="page-title">

  <h1>Interaction Details</h1>

  <p>
    Record and manage healthcare professional interactions with AI assistance.
  </p>

</div>

      <main className="content">

       <section className="left-panel">

  <div className="card-header">
      <h3>Interaction Details</h3>
      <p>Fill in the details or use AI to generate a summary.</p>
  </div>

  <form>

  <div className="row">

    <div className="field">
      <label><FaUserMd className="icon" /> HCP Name</label>
      <input
    type="text"
    value={formData.hcp_name}
    onChange={(e) =>
        setFormData({
            ...formData,
            hcp_name: e.target.value
        })
    }
    placeholder="Search or select HCP..."/>
    </div>

    <div className="field">
      <label><FaPhoneAlt className="icon" /> Interaction Type</label>
       <select
    value={formData.interaction_type}
    onChange={(e) =>
        setFormData({
            ...formData,
            interaction_type: e.target.value
        })
    }
>
    <option value="">Select Interaction</option>
    <option value="Meeting">Meeting</option>
    <option value="Call">Call</option>
    <option value="Email">Email</option>
</select>
    </div>

  </div>

  <div className="field">
  <label><FaCalendarAlt className="icon" /> Date</label>

  <input
    type="date"
    value={formData.interaction_date}
    onChange={(e) =>
      setFormData({
        ...formData,
        interaction_date: e.target.value
      })
    }
  />
</div>

<div className="field">
  <label><FaClock className="icon" /> Time</label>

  <input
    type="time"
    value={formData.interaction_time}
    onChange={(e) =>
      setFormData({
        ...formData,
        interaction_time: e.target.value
      })
    }
  />
</div>

 

<label><FaClipboardList className="icon" /> Discussion Notes</label>
  <textarea
    rows="3"
    value={formData.discussion_notes}
    onChange={(e) =>
        setFormData({
            ...formData,
            discussion_notes: e.target.value
        })
    }
    placeholder="Enter key discussion points..."
></textarea>
 <label><FaBullseye className="icon" /> Outcome</label>
  <textarea
    rows="2"
    value={formData.outcome}
    onChange={(e) =>
        setFormData({
            ...formData,
            outcome: e.target.value
        })
    }
></textarea>

<label><FaTasks className="icon" /> Follow-up Action</label>

<textarea
    rows="2"
    value={formData.follow_up_action}
    onChange={(e) =>
        setFormData({
            ...formData,
            follow_up_action: e.target.value
        })
    }
></textarea>

<button
    type="button"
    className="save-btn"
    onClick={saveInteraction}
>
    💾 Save Interaction
</button>

 
</form>
</section>


   <section className="right-panel">

<div className="card-header">

<h3><FaRobot /> AI Assistant</h3>

<p>Your AI copilot for summarizing interactions.</p>

</div>

 <textarea
    className="assistant-input"
    rows="8"
    value={aiText}
    onChange={(e) => setAiText(e.target.value)}
    placeholder="Type your interaction here..."
></textarea>
    <button
    className="generate-btn"
    onClick={generateSummary}
>

    {loading ? "Generating..." : "✨ Generate AI Summary"}

</button>

<div className="summary-card">

    <h4>AI Summary</h4>

    <p><strong>HCP:</strong> {formData.hcp_name || "-"}</p>

    <p><strong>Interaction:</strong> {formData.interaction_type || "-"}</p>

    <p><strong>Outcome:</strong> {formData.outcome || "-"}</p>

    <p><strong>Follow-up:</strong> {formData.follow_up_action || "-"}</p>

</div>

</section>

      </main>

    </div>
  );
}

export default App;