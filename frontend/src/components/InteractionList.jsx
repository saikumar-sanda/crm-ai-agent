import { useEffect, useState } from "react";
import { Typography, Box } from "@mui/material";
import api from "../services/api";
import InteractionCard from "./InteractionCard";

function InteractionList({ refresh }) {
  const [interactions, setInteractions] = useState([]);

  // Fetch interactions
  const fetchInteractions = async () => {
    try {
      const response = await api.get("/interactions");
      setInteractions(response.data);
    } catch (error) {
      console.error("Error fetching interactions:", error);
    }
  };

  // Delete interaction
  const handleDelete = async (id) => {
    try {
      await api.delete(`/interactions/${id}`);

      // Instantly update UI
      setInteractions((prev) =>
        prev.filter((interaction) => interaction.id !== id)
      );

    } catch (error) {
      console.error("Delete failed:", error);
    }
  };

  // Edit (next file)
  const handleEdit = (interaction) => {
    alert(
      `Editing ${interaction.hcp_name}\n\nEdit functionality will be completed in the next file.`
    );
  };

  useEffect(() => {
    fetchInteractions();
  }, [refresh]);

  return (
    <Box sx={{ mt: 2 }}>
      <Typography
        variant="h5"
        gutterBottom
      >
        Saved Interactions
      </Typography>

      {interactions.length === 0 ? (
        <Typography color="text.secondary">
          No interactions available.
        </Typography>
      ) : (
        interactions.map((interaction) => (
          <InteractionCard
            key={interaction.id}
            interaction={interaction}
            onEdit={handleEdit}
            onDelete={handleDelete}
          />
        ))
      )}
    </Box>
  );
}

export default InteractionList;