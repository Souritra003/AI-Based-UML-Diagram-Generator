import React, { useState, useEffect } from 'react'
import DocumentUpload from '../components/DocumentUpload'
import { useStore } from '../store'
import toast from 'react-hot-toast'
import { apiClient } from '../services/api'
import { FileText, Zap, Loader } from 'lucide-react'

export default function HomePage() {
  const documents = useStore((state) => state.documents)
  const diagrams = useStore((state) => state.diagrams)
  const setCurrentDiagram = useStore((state) => state.setCurrentDiagram)
  const setLoading = useStore((state) => state.setLoading)
  const setDiagrams = useStore((state) => state.setDiagrams)
  const loading = useStore((state) => state.loading)
  const [selectedDocId, setSelectedDocId] = useState('')

  const handleGenerateDiagrams = async () => {
    if (!selectedDocId) {
      toast.error('Please select a document first')
      return
    }

    setLoading(true)
    try {
      const response = await apiClient.generateDiagrams(selectedDocId)
      
      if (response.status === 200) {
        const newDiagrams = response.data.diagrams
        setDiagrams([...diagrams, ...newDiagrams])
        
        if (newDiagrams.length > 0) {
          setCurrentDiagram(newDiagrams[0])
        }
        
        toast.success(`Generated ${newDiagrams.length} diagram(s)!`)
      }
    } catch (error) {
      toast.error(`Generation failed: ${error.response?.data?.detail || error.message}`)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="max-w-7xl mx-auto px-4 py-12">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">
            UML Diagram Generator
          </h1>
          <p className="text-lg text-gray-600">
            AI-Powered SRS Document Analysis & UML Generation
          </p>
        </div>

        {/* Main Content */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Left Column - Upload & Generation */}
          <div className="lg:col-span-2 space-y-6">
            {/* Upload Section */}
            <div className="bg-white rounded-lg shadow-md p-6">
              <h2 className="text-2xl font-bold text-gray-800 mb-4">
                Step 1: Upload SRS Document
              </h2>
              <DocumentUpload />
            </div>

            {/* Document List */}
            {documents.length > 0 && (
              <div className="bg-white rounded-lg shadow-md p-6">
                <h3 className="text-xl font-bold text-gray-800 mb-4">
                  Uploaded Documents
                </h3>
                <div className="space-y-3">
                  {documents.map((doc) => (
                    <div
                      key={doc.id}
                      onClick={() => setSelectedDocId(doc.id)}
                      className={`p-4 border-2 rounded-lg cursor-pointer transition ${
                        selectedDocId === doc.id
                          ? 'border-blue-500 bg-blue-50'
                          : 'border-gray-200 hover:border-gray-300'
                      }`}
                    >
                      <div className="flex items-center gap-3">
                        <FileText className="w-5 h-5 text-blue-600" />
                        <div className="flex-1">
                          <p className="font-semibold text-gray-800">{doc.filename}</p>
                          <p className="text-sm text-gray-500">{doc.uploadTime}</p>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Generate Section */}
            {documents.length > 0 && (
              <div className="bg-white rounded-lg shadow-md p-6">
                <h2 className="text-2xl font-bold text-gray-800 mb-4">
                  Step 2: Generate UML Diagrams
                </h2>
                <button
                  onClick={handleGenerateDiagrams}
                  disabled={loading || !selectedDocId}
                  className="w-full flex items-center justify-center gap-2 bg-blue-600 hover:bg-blue-700 text-white font-bold py-3 px-6 rounded-lg transition disabled:bg-gray-400 disabled:cursor-not-allowed"
                >
                  {loading ? (
                    <>
                      <Loader className="w-5 h-5 animate-spin" />
                      Generating...
                    </>
                  ) : (
                    <>
                      <Zap className="w-5 h-5" />
                      Generate Diagrams
                    </>
                  )}
                </button>
              </div>
            )}
          </div>

          {/* Right Column - Stats */}
          <div className="space-y-6">
            <div className="bg-white rounded-lg shadow-md p-6">
              <h3 className="text-lg font-bold text-gray-800 mb-4">
                Project Statistics
              </h3>
              <div className="space-y-4">
                <div className="bg-blue-50 p-4 rounded-lg">
                  <p className="text-2xl font-bold text-blue-600">
                    {documents.length}
                  </p>
                  <p className="text-sm text-gray-600">Documents Uploaded</p>
                </div>
                <div className="bg-green-50 p-4 rounded-lg">
                  <p className="text-2xl font-bold text-green-600">
                    {diagrams.length}
                  </p>
                  <p className="text-sm text-gray-600">Diagrams Generated</p>
                </div>
                <div className="bg-purple-50 p-4 rounded-lg">
                  <p className="text-2xl font-bold text-purple-600">
                    {diagrams.reduce((sum, d) => sum + (d.components?.length || 0), 0)}
                  </p>
                  <p className="text-sm text-gray-600">Total Components</p>
                </div>
              </div>
            </div>

            <div className="bg-white rounded-lg shadow-md p-6">
              <h3 className="text-lg font-bold text-gray-800 mb-4">
                Features
              </h3>
              <ul className="space-y-2 text-sm text-gray-600">
                <li>✓ Automated SRS Analysis</li>
                <li>✓ Component Extraction</li>
                <li>✓ Relationship Detection</li>
                <li>✓ PlantUML Generation</li>
                <li>✓ XML Export</li>
                <li>✓ Confidence Scoring</li>
                <li>✓ Human-in-Loop Corrections</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
