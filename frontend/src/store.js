import { create } from 'zustand'

export const useStore = create((set) => ({
  documents: [],
  diagrams: [],
  currentDiagram: null,
  loading: false,
  error: null,

  setDocuments: (docs) => set({ documents: docs }),
  addDocument: (doc) => set((state) => ({ documents: [...state.documents, doc] })),
  
  setDiagrams: (diags) => set({ diagrams: diags }),
  addDiagram: (diagram) => set((state) => ({ diagrams: [...state.diagrams, diagram] })),
  setCurrentDiagram: (diagram) => set({ currentDiagram: diagram }),
  
  setLoading: (loading) => set({ loading }),
  setError: (error) => set({ error }),
  
  updateDiagram: (id, updates) => set((state) => ({
    diagrams: state.diagrams.map((d) =>
      d.id === id ? { ...d, ...updates } : d
    ),
  })),
}))
