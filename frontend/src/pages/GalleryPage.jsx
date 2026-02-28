import React from 'react'
import { useStore } from '../store'
import DiagramViewer from '../components/DiagramViewer'
import { Trash2, Plus } from 'lucide-react'

export default function GalleryPage() {
  const diagrams = useStore((state) => state.diagrams)
  const currentDiagram = useStore((state) => state.currentDiagram)
  const setCurrentDiagram = useStore((state) => state.setCurrentDiagram)
  const updateDiagram = useStore((state) => state.updateDiagram)

  const handleDeleteDiagram = (id) => {
    updateDiagram(id, { deleted: true })
  }

  const activeDiagrams = diagrams.filter((d) => !d.deleted)

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 py-12">
        <h1 className="text-4xl font-bold text-gray-900 mb-8">Diagram Gallery</h1>

        {activeDiagrams.length === 0 ? (
          <div className="bg-white rounded-lg shadow-md p-12 text-center">
            <p className="text-gray-600 text-lg mb-4">
              No diagrams generated yet. Upload a document and generate diagrams to see them here.
            </p>
            <a
              href="/"
              className="inline-block bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-6 rounded-lg transition"
            >
              Go to Upload
            </a>
          </div>
        ) : (
          <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
            {/* Sidebar - Diagram List */}
            <div className="lg:col-span-1">
              <div className="bg-white rounded-lg shadow-md overflow-hidden">
                <div className="bg-blue-600 text-white px-4 py-3 font-bold">
                  Generated Diagrams ({activeDiagrams.length})
                </div>
                <div className="divide-y max-h-96 overflow-y-auto">
                  {activeDiagrams.map((diagram) => (
                    <div
                      key={diagram.id}
                      onClick={() => setCurrentDiagram(diagram)}
                      className={`p-3 cursor-pointer transition ${
                        currentDiagram?.id === diagram.id
                          ? 'bg-blue-50 border-l-4 border-blue-600'
                          : 'hover:bg-gray-50'
                      }`}
                    >
                      <p className="font-semibold text-gray-800 text-sm truncate">
                        {diagram.title}
                      </p>
                      <p className="text-xs text-gray-500 mt-1">
                        {diagram.diagram_type.replace(/_/g, ' ')}
                      </p>
                      <div className="mt-2 flex gap-1">
                        <span className="text-xs bg-blue-100 text-blue-800 px-2 py-1 rounded">
                          {diagram.components?.length || 0} components
                        </span>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>

            {/* Main Viewer */}
            <div className="lg:col-span-3">
              <DiagramViewer diagram={currentDiagram || activeDiagrams[0]} />
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
