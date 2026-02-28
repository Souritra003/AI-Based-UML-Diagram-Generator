import React from 'react'
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import { Toaster } from 'react-hot-toast'
import HomePage from './pages/HomePage'
import GalleryPage from './pages/GalleryPage'
import Navigation from './components/Navigation'

function App() {
  return (
    <BrowserRouter>
      <Toaster position="top-right" />
      <Navigation />
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/gallery" element={<GalleryPage />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App
