import { createSlice } from "@reduxjs/toolkit";

const initialState = {
  interactions: [],
};

const interactionSlice = createSlice({
  name: "interactions",

  initialState,

  reducers: {
    setInteractions: (state, action) => {
      state.interactions = action.payload;
    },

    addInteraction: (state, action) => {
      state.interactions.unshift(action.payload);
    },

    updateInteraction: (state, action) => {
      const index = state.interactions.findIndex(
        (item) => item.id === action.payload.id
      );

      if (index !== -1) {
        state.interactions[index] = action.payload;
      }
    },

    deleteInteraction: (state, action) => {
      state.interactions = state.interactions.filter(
        (item) => item.id !== action.payload
      );
    },
  },
});

export const {
  setInteractions,
  addInteraction,
  updateInteraction,
  deleteInteraction,
} = interactionSlice.actions;

export default interactionSlice.reducer;