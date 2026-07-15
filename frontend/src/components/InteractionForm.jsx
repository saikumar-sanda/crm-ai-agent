import { useState } from "react";
import {
  Grid,
  TextField,
  Button,
  Typography,
  MenuItem,
} from "@mui/material";
import api from "../services/api";

function InteractionForm({ onSave }) {
  const [formData, setFormData] = useState({
    hcpName: "",
    date: "",
    time: "",
    interactionType: "",
    attendees: "",
    discussion: "",
    materialsShared: "",
    samplesDistributed: "",
    sentiment: "",
    outcomes: "",
    followUp: "",
  });

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      await api.post("/interactions", {
        hcp_name: formData.hcpName,
        interaction_type: formData.interactionType,
        discussion: formData.discussion,
        sentiment: formData.sentiment,
        follow_up: formData.followUp,
      });

      // Tell App.jsx to refresh the interaction list
      if (onSave) {
        onSave();
      }

      alert("Interaction Saved!");

      setFormData({
        hcpName: "",
        date: "",
        time: "",
        interactionType: "",
        attendees: "",
        discussion: "",
        materialsShared: "",
        samplesDistributed: "",
        sentiment: "",
        outcomes: "",
        followUp: "",
      });

    } catch (error) {
      console.error(error);
      alert("Error saving interaction");
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <Typography variant="h5" gutterBottom>
        Log HCP Interaction
      </Typography>

      <Grid container spacing={2}>
        <Grid item xs={12}>
          <TextField
            fullWidth
            label="HCP Name"
            name="hcpName"
            value={formData.hcpName}
            onChange={handleChange}
          />
        </Grid>

        <Grid item xs={12} md={6}>
          <TextField
            fullWidth
            type="date"
            label="Date"
            name="date"
            value={formData.date}
            onChange={handleChange}
            InputLabelProps={{ shrink: true }}
          />
        </Grid>

        <Grid item xs={12} md={6}>
          <TextField
            fullWidth
            type="time"
            label="Time"
            name="time"
            value={formData.time}
            onChange={handleChange}
            InputLabelProps={{ shrink: true }}
          />
        </Grid>

        <Grid item xs={12}>
          <TextField
            fullWidth
            label="Interaction Type"
            name="interactionType"
            value={formData.interactionType}
            onChange={handleChange}
          />
        </Grid>

        <Grid item xs={12}>
          <TextField
            fullWidth
            label="Attendees"
            name="attendees"
            value={formData.attendees}
            onChange={handleChange}
          />
        </Grid>

        <Grid item xs={12}>
          <TextField
            fullWidth
            multiline
            rows={4}
            label="Discussion"
            name="discussion"
            value={formData.discussion}
            onChange={handleChange}
          />
        </Grid>

        <Grid item xs={12}>
          <TextField
            fullWidth
            label="Materials Shared"
            name="materialsShared"
            value={formData.materialsShared}
            onChange={handleChange}
          />
        </Grid>

        <Grid item xs={12}>
          <TextField
            fullWidth
            label="Samples Distributed"
            name="samplesDistributed"
            value={formData.samplesDistributed}
            onChange={handleChange}
          />
        </Grid>

        <Grid item xs={12}>
          <TextField
            select
            fullWidth
            label="Sentiment"
            name="sentiment"
            value={formData.sentiment}
            onChange={handleChange}
          >
            <MenuItem value="">Select</MenuItem>
            <MenuItem value="Positive">Positive</MenuItem>
            <MenuItem value="Neutral">Neutral</MenuItem>
            <MenuItem value="Negative">Negative</MenuItem>
          </TextField>
        </Grid>

        <Grid item xs={12}>
          <TextField
            fullWidth
            multiline
            rows={3}
            label="Outcomes"
            name="outcomes"
            value={formData.outcomes}
            onChange={handleChange}
          />
        </Grid>

        <Grid item xs={12}>
          <TextField
            fullWidth
            multiline
            rows={3}
            label="Follow-up Actions"
            name="followUp"
            value={formData.followUp}
            onChange={handleChange}
          />
        </Grid>

        <Grid item xs={12}>
          <Button
            type="submit"
            variant="contained"
            fullWidth
            size="large"
          >
            Save Interaction
          </Button>
        </Grid>
      </Grid>
    </form>
  );
}

export default InteractionForm;