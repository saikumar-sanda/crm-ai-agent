import { useState } from "react";

import Header from "./components/Header";
import InteractionForm from "./components/InteractionForm";
import InteractionList from "./components/InteractionList";
import AIChat from "./components/AIChat";

import {
  Container,
  Grid,
  Paper,
} from "@mui/material";

function App() {
  const [refresh, setRefresh] = useState(0);

  const refreshInteractions = () => {
    setRefresh((prev) => prev + 1);
  };

  return (
    <>
      <Header />

      <Container maxWidth="xl" sx={{ mt: 4 }}>
        <Grid container spacing={3}>

          {/* Left Side */}
          <Grid item xs={12} md={8}>

            {/* Interaction Form */}
            <Paper
              elevation={3}
              sx={{
                p: 3,
                mb: 3,
              }}
            >
              <InteractionForm
                onSave={refreshInteractions}
              />
            </Paper>

            {/* Saved Interactions */}
            <Paper
              elevation={3}
              sx={{
                p: 3,
              }}
            >
              <InteractionList
                refresh={refresh}
              />
            </Paper>

          </Grid>

          {/* Right Side */}
          <Grid item xs={12} md={4}>

            <Paper
              elevation={3}
              sx={{
                p: 3,
                minHeight: "800px",
              }}
            >
              <AIChat
                onAIAction={refreshInteractions}
              />
            </Paper>

          </Grid>

        </Grid>
      </Container>
    </>
  );
}

export default App;