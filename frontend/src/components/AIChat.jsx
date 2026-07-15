import { useState } from "react";
import {
  Box,
  Typography,
  TextField,
  Button,
  Paper
} from "@mui/material";

import api from "../services/api";

function AIChat({ onAIAction }) {

  const [messages, setMessages] = useState([
    {
      sender: "AI",
      text: "Hello! I can help you log HCP interactions."
    }
  ]);

  const [input, setInput] = useState("");

  const handleSend = async () => {

    if (!input.trim()) return;

    const userMessage = input;

    setMessages((prev) => [
      ...prev,
      {
        sender: "You",
        text: userMessage,
      },
    ]);

    setInput("");

    try {

      const response = await api.post("/ai/chat", {
        message: userMessage,
      });

      const aiResponse = response.data.response;

      setMessages((prev) => [
        ...prev,
        {
          sender: "AI",
          text: aiResponse,
        },
      ]);

      // Refresh interaction list if AI created or edited a record
      if (
        aiResponse.toLowerCase().includes("saved successfully") ||
        aiResponse.toLowerCase().includes("updated successfully")
      ) {
        if (onAIAction) {
          onAIAction();
        }
      }

    } catch (error) {

      console.error(error);

      setMessages((prev) => [
        ...prev,
        {
          sender: "AI",
          text: "Error communicating with AI.",
        },
      ]);
    }
  };

  return (
    <Box>

      <Typography
        variant="h5"
        gutterBottom
      >
        AI Assistant
      </Typography>

      <Paper
        elevation={2}
        sx={{
          height: 450,
          overflowY: "auto",
          p: 2,
          mb: 2,
          backgroundColor: "#fafafa"
        }}
      >

        {messages.map((msg, index) => (

          <Box
            key={index}
            sx={{
              mb: 2
            }}
          >

            <Typography
              variant="subtitle2"
              fontWeight="bold"
            >
              {msg.sender}
            </Typography>

            <Typography variant="body1">
              {msg.text}
            </Typography>

          </Box>

        ))}

      </Paper>

      <TextField
        fullWidth
        label="Ask AI..."
        value={input}
        onChange={(e) => setInput(e.target.value)}
      />

      <Button
        variant="contained"
        fullWidth
        sx={{ mt: 2 }}
        onClick={handleSend}
      >
        Send
      </Button>

    </Box>
  );
}

export default AIChat;