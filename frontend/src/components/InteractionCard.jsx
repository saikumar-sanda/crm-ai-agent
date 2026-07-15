import {
  Card,
  CardContent,
  Typography,
  Button,
  Stack
} from "@mui/material";

function InteractionCard({ interaction, onEdit, onDelete }) {
  return (
    <Card
      sx={{
        mb: 2,
        borderRadius: 2,
      }}
    >
      <CardContent>

        <Typography variant="h6">
          {interaction.hcp_name}
        </Typography>

        <Typography color="text.secondary">
          <strong>Interaction Type:</strong> {interaction.interaction_type}
        </Typography>

        <Typography color="text.secondary">
          <strong>Discussion:</strong> {interaction.discussion}
        </Typography>

        <Typography color="text.secondary">
          <strong>Sentiment:</strong> {interaction.sentiment}
        </Typography>

        <Typography color="text.secondary">
          <strong>Follow-up:</strong> {interaction.follow_up}
        </Typography>

        <Stack
          direction="row"
          spacing={2}
          sx={{ mt: 2 }}
        >
          <Button
            variant="contained"
            color="primary"
            onClick={() => onEdit(interaction)}
          >
            Edit
          </Button>

          <Button
            variant="outlined"
            color="error"
            onClick={() => onDelete(interaction.id)}
          >
            Delete
          </Button>
        </Stack>

      </CardContent>
    </Card>
  );
}

export default InteractionCard;